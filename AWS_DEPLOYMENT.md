# AWS Deployment Guide - Furnish Fusion

## Complete AWS Architecture Deployment

This guide covers deploying the entire Furnish Fusion application on AWS with production-grade configuration.

---

## Prerequisites

- AWS Account with billing enabled
- Domain name (optional but recommended)
- Basic knowledge of AWS services
- SSH key pair for EC2 access

---

## Phase 1: Network Infrastructure

### Step 1: Create VPC (Optional - for advanced setup)

```bash
# Using default VPC is fine for basic deployment
# For production, create custom VPC:
# - CIDR: 10.0.0.0/16
# - Public Subnets: 10.0.1.0/24, 10.0.2.0/24
# - Private Subnets: 10.0.3.0/24, 10.0.4.0/24
```

### Step 2: Security Groups

**EC2 Security Group: `furnish-fusion-web-sg`**
```
Inbound Rules:
- Type: HTTP, Port: 80, Source: 0.0.0.0/0
- Type: HTTPS, Port: 443, Source: 0.0.0.0/0
- Type: SSH, Port: 22, Source: Your IP

Outbound Rules:
- All traffic: 0.0.0.0/0
```

**RDS Security Group: `furnish-fusion-db-sg`**
```
Inbound Rules:
- Type: MySQL/Aurora, Port: 3306, Source: furnish-fusion-web-sg

Outbound Rules:
- All traffic: 0.0.0.0/0
```

---

## Phase 2: Database Setup (RDS)

### Create RDS MySQL Instance

**Console Steps:**
1. Go to RDS → Create database
2. Configuration:
   - Engine: MySQL 8.0
   - Template: Production (or Dev/Test for testing)
   - DB instance identifier: `furnish-fusion-db`
   - Master username: `admin`
   - Master password: `[Create strong password]`
   - Instance class: db.t3.micro (free tier) or db.t3.small
   - Storage: 20 GB GP2 SSD
   - Enable storage autoscaling: Yes
   - Multi-AZ: Yes (for production)
   - VPC: Default or custom VPC
   - Security group: `furnish-fusion-db-sg`
   - Initial database name: `furnish_fusion`
   - Backup retention: 7 days
   - Enable deletion protection: Yes

3. Wait for instance to become available (5-10 minutes)
4. Note the endpoint: `furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com`

**Connection String:**
```
mysql+pymysql://admin:[password]@furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com:3306/furnish_fusion
```

---

## Phase 3: S3 Bucket for Images

### Create S3 Bucket

```bash
# Via AWS CLI
aws s3 mb s3://furnish-fusion-products --region us-east-1

# Set bucket policy for public read
aws s3api put-bucket-policy --bucket furnish-fusion-products --policy file://bucket-policy.json
```

**bucket-policy.json:**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::furnish-fusion-products/*"
        }
    ]
}
```

**Enable CORS:**
```json
[
    {
        "AllowedHeaders": ["*"],
        "AllowedMethods": ["GET", "PUT", "POST", "DELETE"],
        "AllowedOrigins": ["*"],
        "ExposeHeaders": []
    }
]
```

---

## Phase 4: IAM Roles and Policies

### Create IAM Role for EC2

**Role Name:** `furnish-fusion-ec2-role`

**Trust Relationship:**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "ec2.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
    ]
}
```

**Attach Policy: S3 Access**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:GetObject",
                "s3:DeleteObject",
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::furnish-fusion-products",
                "arn:aws:s3:::furnish-fusion-products/*"
            ]
        }
    ]
}
```

---

## Phase 5: EC2 Instance Setup

### Launch EC2 Instance

**Configuration:**
- AMI: Ubuntu Server 22.04 LTS
- Instance type: t2.medium (recommended) or t2.micro (testing)
- Key pair: Create or select existing
- Network: Default VPC or custom
- Security group: `furnish-fusion-web-sg`
- IAM role: `furnish-fusion-ec2-role`
- Storage: 20 GB GP2

### Connect to EC2

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

### Install Required Software

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.10+
sudo apt install python3 python3-pip python3-venv -y

# Install Nginx
sudo apt install nginx -y

# Install Git
sudo apt install git -y

# Install MySQL client (for testing DB connection)
sudo apt install mysql-client -y

# Install system dependencies
sudo apt install build-essential libssl-dev libffi-dev python3-dev -y
```

### Clone Application

```bash
# Create application directory
sudo mkdir -p /var/www
cd /var/www

# Clone repository (or upload files)
sudo git clone https://github.com/your-repo/furnish-fusion.git

# Or upload via SCP:
# scp -i your-key.pem -r furnish_fusion ubuntu@ec2-ip:/tmp/
# sudo mv /tmp/furnish_fusion /var/www/

# Set ownership
sudo chown -R ubuntu:ubuntu /var/www/furnish-fusion
cd /var/www/furnish-fusion
```

### Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Install production server
pip install gunicorn
```

### Configure Environment Variables

```bash
nano .env
```

**Production .env:**
```env
SECRET_KEY=your-very-secure-random-secret-key-change-this
FLASK_ENV=production

# Database (RDS)
DATABASE_URL=mysql+pymysql://admin:your-password@furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com:3306/furnish_fusion

# AWS S3
AWS_ACCESS_KEY_ID=not-needed-using-iam-role
AWS_SECRET_ACCESS_KEY=not-needed-using-iam-role
AWS_S3_BUCKET=furnish-fusion-products
AWS_REGION=us-east-1

# Razorpay (Production keys)
RAZORPAY_KEY_ID=rzp_live_xxxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_live_razorpay_secret
```

### Initialize Database

```bash
# Test database connection
mysql -h furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com -u admin -p furnish_fusion

# Initialize tables
python3 -c "from app import create_app; from models import db; app = create_app('production'); app.app_context().push(); db.create_all(); print('Database initialized!')"

# Create admin user
python3 create_admin.py

# Add sample products (optional)
python3 seed_data.py
```

### Test Application

```bash
# Test run
python3 app.py

# Should start on port 5001
# Test: curl http://localhost:5001
```

---

## Phase 6: Gunicorn Configuration

### Create Gunicorn Service

```bash
sudo nano /etc/systemd/system/furnish-fusion.service
```

**Service File:**
```ini
[Unit]
Description=Furnish Fusion Gunicorn Service
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/var/www/furnish-fusion
Environment="PATH=/var/www/furnish-fusion/venv/bin"
EnvironmentFile=/var/www/furnish-fusion/.env
ExecStart=/var/www/furnish-fusion/venv/bin/gunicorn \
    --workers 4 \
    --bind 127.0.0.1:8000 \
    --timeout 120 \
    --access-logfile /var/log/furnish-fusion/access.log \
    --error-logfile /var/log/furnish-fusion/error.log \
    app:app

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Create Log Directory

```bash
sudo mkdir -p /var/log/furnish-fusion
sudo chown ubuntu:www-data /var/log/furnish-fusion
```

### Start Gunicorn Service

```bash
# Reload systemd
sudo systemctl daemon-reload

# Start service
sudo systemctl start furnish-fusion

# Enable on boot
sudo systemctl enable furnish-fusion

# Check status
sudo systemctl status furnish-fusion

# View logs
sudo journalctl -u furnish-fusion -f
```

---

## Phase 7: Nginx Configuration

### Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/furnish-fusion
```

**Nginx Configuration:**
```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    # Redirect to HTTPS (after SSL is configured)
    # return 301 https://$server_name$request_uri;

    client_max_body_size 20M;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }

    location /static {
        alias /var/www/furnish-fusion/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location = /favicon.ico {
        log_not_found off;
        access_log off;
    }

    location = /robots.txt {
        log_not_found off;
        access_log off;
    }
}
```

### Enable Site

```bash
# Create symbolic link
sudo ln -s /etc/nginx/sites-available/furnish-fusion /etc/nginx/sites-enabled/

# Remove default site
sudo rm /etc/nginx/sites-enabled/default

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

---

## Phase 8: SSL Certificate (HTTPS)

### Install Certbot

```bash
sudo apt install certbot python3-certbot-nginx -y
```

### Obtain SSL Certificate

```bash
# Make sure DNS is pointing to EC2 public IP
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

Follow prompts:
- Enter email
- Agree to terms
- Choose to redirect HTTP to HTTPS

### Auto-renewal

```bash
# Test renewal
sudo certbot renew --dry-run

# Certbot automatically sets up cron job for renewal
```

---

## Phase 9: CloudFront CDN (Optional)

### Create CloudFront Distribution

1. Go to CloudFront → Create Distribution
2. Origin Settings:
   - Origin Domain: your-ec2-public-ip or your-domain.com
   - Protocol: HTTPS only
3. Default Cache Behavior:
   - Viewer Protocol Policy: Redirect HTTP to HTTPS
   - Allowed HTTP Methods: GET, HEAD, OPTIONS, PUT, POST, PATCH, DELETE
4. Distribution Settings:
   - Alternate Domain Names: your-domain.com
   - SSL Certificate: Custom SSL (from ACM)
5. Create Distribution

### Update DNS

Point domain to CloudFront distribution domain name.

---

## Phase 10: Monitoring & Logging

### CloudWatch Logs

```bash
# Install CloudWatch agent
wget https://s3.amazonaws.com/amazoncloudwatch-agent/ubuntu/amd64/latest/amazon-cloudwatch-agent.deb
sudo dpkg -i amazon-cloudwatch-agent.deb

# Configure agent
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-config-wizard
```

### Application Monitoring

```bash
# Check application status
sudo systemctl status furnish-fusion

# View real-time logs
sudo tail -f /var/log/furnish-fusion/access.log
sudo tail -f /var/log/furnish-fusion/error.log

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

---

## Phase 11: Backup Strategy

### Database Backups (RDS)

RDS automated backups are enabled by default:
- Retention: 7 days
- Backup window: Configure in RDS settings

### Manual Snapshot

```bash
# Via AWS CLI
aws rds create-db-snapshot \
    --db-instance-identifier furnish-fusion-db \
    --db-snapshot-identifier furnish-fusion-backup-$(date +%Y%m%d)
```

### Application Backups

```bash
# Create backup script
cat > /home/ubuntu/backup.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/home/ubuntu/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup application files
tar -czf $BACKUP_DIR/app_$DATE.tar.gz /var/www/furnish-fusion

# Backup database (via RDS snapshot is recommended instead)
# mysqldump -h [rds-endpoint] -u admin -p furnish_fusion > $BACKUP_DIR/db_$DATE.sql

# Delete backups older than 7 days
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed: $DATE"
EOF

chmod +x /home/ubuntu/backup.sh

# Add to crontab (daily at 2 AM)
crontab -e
# Add: 0 2 * * * /home/ubuntu/backup.sh >> /var/log/backup.log 2>&1
```

---

## Phase 12: Performance Optimization

### Enable Gzip Compression

Edit Nginx config:
```nginx
gzip on;
gzip_vary on;
gzip_proxied any;
gzip_comp_level 6;
gzip_types text/plain text/css text/xml text/javascript 
           application/json application/javascript application/xml+rss;
```

### Database Optimization

```sql
-- Add indexes for frequently queried columns
-- Already included in schema:
-- INDEX idx_category ON products(category)
-- INDEX idx_featured ON products(is_featured)
-- INDEX idx_active ON products(is_active)
```

### Caching (Optional)

Install Redis for session storage and caching:
```bash
sudo apt install redis-server -y
pip install flask-caching redis
```

---

## Phase 13: Scaling (Optional)

### Auto Scaling Group

1. Create AMI from EC2 instance
2. Create Launch Template
3. Create Auto Scaling Group
4. Attach to Load Balancer

### Application Load Balancer

1. Create Target Group
2. Create ALB
3. Configure listeners (HTTP/HTTPS)
4. Update Security Groups

---

## Maintenance Commands

```bash
# Restart application
sudo systemctl restart furnish-fusion

# View logs
sudo journalctl -u furnish-fusion -n 100

# Update application
cd /var/www/furnish-fusion
git pull
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart furnish-fusion

# Database migration (if needed)
# python3 manage.py db migrate
# python3 manage.py db upgrade
```

---

## Troubleshooting

### Application Won't Start

```bash
# Check service status
sudo systemctl status furnish-fusion

# Check logs
sudo journalctl -u furnish-fusion --no-pager

# Check if port is in use
sudo netstat -tulpn | grep 8000

# Test Python environment
source venv/bin/activate
python3 -c "import flask; print(flask.__version__)"
```

### Database Connection Fails

```bash
# Test connection
mysql -h [rds-endpoint] -u admin -p

# Check security group rules
# Verify RDS is in same VPC/subnet
# Check DATABASE_URL in .env
```

### S3 Upload Fails

```bash
# Verify IAM role is attached to EC2
aws sts get-caller-identity

# Test S3 access
aws s3 ls s3://furnish-fusion-products/

# Check bucket policy
```

---

## Cost Optimization

- Use t2.micro EC2 for testing (free tier eligible)
- Enable RDS storage autoscaling
- Use S3 Intelligent-Tiering for images
- Set up CloudWatch alarms for cost monitoring
- Consider Reserved Instances for production

---

## Security Checklist

- ✅ Enable HTTPS with valid SSL certificate
- ✅ Use IAM roles instead of access keys
- ✅ Restrict SSH access to your IP
- ✅ Enable RDS encryption at rest
- ✅ Use Security Groups as firewalls
- ✅ Keep all software updated
- ✅ Enable CloudWatch logging
- ✅ Use strong passwords everywhere
- ✅ Enable MFA on AWS account
- ✅ Regular security audits

---

**Deployment Complete! 🎉**

Your Furnish Fusion e-commerce platform is now live on AWS with enterprise-grade infrastructure!
