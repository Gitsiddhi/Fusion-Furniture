# Furnish Fusion: Complete E-Commerce Platform

## 📋 Table of Contents
1. [System Architecture](#system-architecture)
2. [Project Features](#project-features)
3. [Database Design](#database-design)
4. [Installation Guide](#installation-guide)
5. [AWS Deployment](#aws-deployment)
6. [Razorpay Integration](#razorpay-integration)
7. [API Documentation](#api-documentation)
8. [Security Best Practices](#security-best-practices)

---

## 🏗️ System Architecture

### AWS Cloud Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER/CLIENT                          │
│                    (Web Browser/Mobile)                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTPS
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                      AWS CLOUD                               │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │             Elastic Load Balancer (ELB)              │   │
│  │              - SSL/TLS Termination                   │   │
│  │              - Auto-scaling                          │   │
│  └────────────────────┬────────────────────────────────┘   │
│                       │                                      │
│        ┌──────────────┴──────────────┐                      │
│        │                              │                      │
│        ▼                              ▼                      │
│  ┌──────────┐                   ┌──────────┐               │
│  │   EC2    │                   │   EC2    │               │
│  │ Instance │                   │ Instance │               │
│  │  (App    │◄──────────────────│  (App    │               │
│  │  Server) │                   │  Server) │               │
│  └────┬─────┘                   └────┬─────┘               │
│       │                              │                      │
│       │          ┌───────────────────┘                      │
│       │          │                                          │
│       ▼          ▼                                          │
│  ┌────────────────────────────────┐                        │
│  │         RDS (MySQL)            │                        │
│  │   - Multi-AZ Deployment        │                        │
│  │   - Automated Backups          │                        │
│  │   - Read Replicas              │                        │
│  └────────────────────────────────┘                        │
│                                                              │
│  ┌────────────────────────────────┐                        │
│  │         S3 Bucket              │                        │
│  │   - Product Images             │                        │
│  │   - Static Assets              │                        │
│  │   - CloudFront CDN             │                        │
│  └────────────────────────────────┘                        │
│                                                              │
│  ┌────────────────────────────────┐                        │
│  │      IAM Roles & Policies      │                        │
│  │   - EC2 → S3 Access            │                        │
│  │   - EC2 → RDS Access           │                        │
│  │   - Least Privilege Principle  │                        │
│  └────────────────────────────────┘                        │
│                                                              │
│  ┌────────────────────────────────┐                        │
│  │      Security Groups           │                        │
│  │   - EC2: 80, 443               │                        │
│  │   - RDS: 3306 (from EC2 only)  │                        │
│  └────────────────────────────────┘                        │
│                                                              │
└──────────────────────────────────────────────────────────────┘
                       │
                       │ HTTPS API Call
                       ▼
          ┌────────────────────────┐
          │   Razorpay Gateway     │
          │   Payment Processing   │
          └────────────────────────┘
```

### Component Flow

1. **User Request Flow:**
   - User accesses website via browser
   - Request hits Load Balancer (HTTPS)
   - Load Balancer distributes to EC2 instances
   - Flask app processes request
   - Returns HTML/JSON response

2. **Payment Flow:**
   - User adds items to cart
   - Proceeds to checkout
   - Flask creates Razorpay order
   - User completes payment on Razorpay
   - Razorpay sends callback
   - Flask verifies signature
   - Order confirmed and saved

3. **Image Upload Flow:**
   - Admin uploads product image
   - Flask receives file
   - Uploads to S3 via boto3
   - S3 URL saved in database
   - CloudFront serves images globally

---

## ✨ Project Features

### User Features

#### 1. Authentication System
- **Registration:** Email and username validation
- **Login:** Session-based authentication with Flask-Login
- **Password Security:** Werkzeug password hashing
- **Remember Me:** Optional persistent login
- **Profile Management:** Update personal information

#### 2. Product Browsing
- **Home Page:** Featured and latest products
- **Product Listing:** Pagination, filtering, sorting
- **Category Filter:** Browse by furniture type
- **Search:** Full-text search capability
- **Product Details:** Complete specifications

#### 3. Shopping Cart
- **Add to Cart:** Quantity selection
- **Update Quantity:** Real-time cart updates
- **Remove Items:** Individual item removal
- **Cart Summary:** Subtotal and shipping calculation

#### 4. Checkout & Payment
- **Shipping Form:** Delivery address collection
- **Razorpay Integration:** Secure payment gateway
- **Order Creation:** Database transaction
- **Payment Verification:** Signature validation
- **Order Confirmation:** Success page with details

#### 5. Order Management
- **Order History:** View past orders
- **Order Details:** Item breakdown and status
- **Order Tracking:** Status updates

### Admin Features

#### 1. Dashboard
- **Statistics:** Products, orders, revenue
- **Recent Orders:** Quick overview
- **Pending Orders:** Action required list

#### 2. Product Management
- **Add Products:** Complete product form
- **Edit Products:** Update existing products
- **Delete Products:** Remove from catalog
- **Image Upload:** S3 integration
- **Stock Management:** Inventory tracking
- **Featured Products:** Homepage selection

#### 3. Order Management
- **View All Orders:** Filterable list
- **Order Details:** Complete information
- **Status Updates:** Pending → Processing → Shipped → Delivered
- **Order Notes:** Internal comments

---

## 💾 Database Design

### Entity Relationship Diagram

```
┌─────────────────┐         ┌─────────────────┐
│     USERS       │         │    PRODUCTS     │
├─────────────────┤         ├─────────────────┤
│ id (PK)         │         │ id (PK)         │
│ username        │         │ name            │
│ email           │         │ description     │
│ password_hash   │         │ category        │
│ full_name       │         │ price           │
│ phone           │         │ discount_price  │
│ address         │         │ stock           │
│ city            │         │ image_url       │
│ state           │         │ material        │
│ pincode         │         │ color           │
│ is_admin        │         │ dimensions      │
│ created_at      │         │ weight          │
└────────┬────────┘         │ is_featured     │
         │                  │ is_active       │
         │                  │ created_at      │
         │                  └────────┬────────┘
         │                           │
         │                           │
         │     ┌─────────────────┐  │
         │     │      CART       │  │
         │     ├─────────────────┤  │
         └────►│ id (PK)         │  │
               │ user_id (FK)    │  │
               │ product_id (FK) │◄─┘
               │ quantity        │
               │ added_at        │
               └─────────────────┘
         
         │
         │
         ▼
┌─────────────────┐         ┌─────────────────┐
│     ORDERS      │         │  ORDER_ITEMS    │
├─────────────────┤         ├─────────────────┤
│ id (PK)         │◄───────┤ id (PK)         │
│ order_number    │         │ order_id (FK)   │
│ user_id (FK)    │         │ product_id (FK) │
│ shipping_name   │         │ product_name    │
│ shipping_email  │         │ product_price   │
│ shipping_phone  │         │ quantity        │
│ shipping_address│         │ subtotal        │
│ shipping_city   │         └─────────────────┘
│ shipping_state  │
│ shipping_pincode│
│ total_amount    │
│ payment_method  │
│ payment_status  │
│ razorpay_order_id│
│ razorpay_payment_id│
│ razorpay_signature│
│ status          │
│ notes           │
│ created_at      │
│ updated_at      │
└─────────────────┘
```

### SQL Schema

```sql
-- Users Table
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    phone VARCHAR(15),
    address TEXT,
    city VARCHAR(50),
    state VARCHAR(50),
    pincode VARCHAR(10),
    is_admin BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products Table
CREATE TABLE products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    discount_price DECIMAL(10, 2),
    stock INT DEFAULT 0,
    image_url VARCHAR(500),
    material VARCHAR(100),
    color VARCHAR(50),
    dimensions VARCHAR(100),
    weight DECIMAL(8, 2),
    is_featured BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_featured (is_featured),
    INDEX idx_active (is_active)
);

-- Cart Table
CREATE TABLE cart (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_product (user_id, product_id)
);

-- Orders Table
CREATE TABLE orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_number VARCHAR(50) UNIQUE NOT NULL,
    user_id INT NOT NULL,
    shipping_name VARCHAR(100) NOT NULL,
    shipping_email VARCHAR(120) NOT NULL,
    shipping_phone VARCHAR(15) NOT NULL,
    shipping_address TEXT NOT NULL,
    shipping_city VARCHAR(50) NOT NULL,
    shipping_state VARCHAR(50) NOT NULL,
    shipping_pincode VARCHAR(10) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    payment_method VARCHAR(50) DEFAULT 'razorpay',
    payment_status VARCHAR(20) DEFAULT 'pending',
    razorpay_order_id VARCHAR(100),
    razorpay_payment_id VARCHAR(100),
    razorpay_signature VARCHAR(200),
    status VARCHAR(20) DEFAULT 'pending',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_user (user_id),
    INDEX idx_status (status),
    INDEX idx_payment_status (payment_status)
);

-- Order Items Table
CREATE TABLE order_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    product_name VARCHAR(200) NOT NULL,
    product_price DECIMAL(10, 2) NOT NULL,
    quantity INT NOT NULL,
    subtotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id)
);
```

### Sample Data Insertion

```sql
-- Create Admin User
INSERT INTO users (username, email, password_hash, full_name, is_admin) 
VALUES ('admin', 'admin@furnishfusion.com', 'hashed_password_here', 'Admin User', TRUE);

-- Insert Sample Products
INSERT INTO products (name, description, category, price, discount_price, stock, material, color, dimensions, is_featured) 
VALUES 
('Modern L-Shape Sofa', 'Comfortable 5-seater sofa with premium fabric', 'Sofa', 45000, 39999, 15, 'Fabric', 'Gray', '250x180x85 cm', TRUE),
('King Size Bed', 'Solid wood king size bed with storage', 'Bed', 35000, 29999, 10, 'Sheesham Wood', 'Brown', '200x180x120 cm', TRUE),
('Dining Table Set', '6-seater dining table with chairs', 'Dining Set', 28000, 24999, 8, 'Teak Wood', 'Natural', '180x90x75 cm', TRUE);
```

---

## 🚀 Installation Guide

### Prerequisites
- Python 3.8 or higher
- MySQL/SQLite
- Virtual environment (recommended)

### Local Development Setup

```bash
# 1. Clone or navigate to project directory
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# 6. Initialize database
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"

# 7. Create admin user (optional)
python create_admin.py

# 8. Run the application
python app.py
```

### Environment Configuration

Create `.env` file:

```env
SECRET_KEY=your-secret-key-here
FLASK_ENV=development

# Database (for production)
DATABASE_URL=mysql+pymysql://user:password@host:3306/database

# AWS Configuration
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_S3_BUCKET=furnish-fusion-products
AWS_REGION=us-east-1

# Razorpay Configuration
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_razorpay_secret
```

---

## ☁️ AWS Deployment

### Step 1: Set Up EC2 Instance

```bash
# Launch EC2 instance (Amazon Linux 2 or Ubuntu)
# Instance type: t2.micro (free tier) or t2.medium

# Connect via SSH
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y  # For Amazon Linux
# or
sudo apt update && sudo apt upgrade -y  # For Ubuntu

# Install Python and dependencies
sudo yum install python3 python3-pip git -y
# or
sudo apt install python3 python3-pip python3-venv git -y

# Install Nginx (web server)
sudo yum install nginx -y
# or
sudo apt install nginx -y

# Start and enable Nginx
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Step 2: Deploy Application

```bash
# Clone repository or upload files
git clone your-repo-url /home/ec2-user/furnish_fusion

# Navigate to project
cd /home/ec2-user/furnish_fusion

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn  # Production WSGI server

# Set up environment variables
nano .env
# Add production configuration
```

### Step 3: Configure Gunicorn

Create `/etc/systemd/system/furnish_fusion.service`:

```ini
[Unit]
Description=Furnish Fusion Flask App
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/furnish_fusion
Environment="PATH=/home/ec2-user/furnish_fusion/venv/bin"
ExecStart=/home/ec2-user/furnish_fusion/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
# Start Gunicorn service
sudo systemctl start furnish_fusion
sudo systemctl enable furnish_fusion
```

### Step 4: Configure Nginx

Edit `/etc/nginx/conf.d/furnish_fusion.conf`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /static {
        alias /home/ec2-user/furnish_fusion/static;
    }
}
```

```bash
# Test and restart Nginx
sudo nginx -t
sudo systemctl restart nginx
```

### Step 5: Set Up RDS MySQL

```bash
# Create RDS MySQL instance via AWS Console
# - Engine: MySQL 8.0
# - Instance class: db.t2.micro (free tier)
# - Multi-AZ: Yes (for production)
# - Storage: 20 GB
# - Automated backups: Enabled

# Update .env with RDS endpoint
DATABASE_URL=mysql+pymysql://admin:password@furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com:3306/furnish_fusion
```

### Step 6: Set Up S3 Bucket

```bash
# Create S3 bucket via AWS Console
# - Bucket name: furnish-fusion-products
# - Region: us-east-1
# - Block public access: OFF (for product images)
# - Bucket policy: Allow public read

# Bucket Policy (JSON):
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

### Step 7: IAM Roles

```json
// EC2 Role Policy for S3 Access
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:GetObject",
                "s3:DeleteObject"
            ],
            "Resource": "arn:aws:s3:::furnish-fusion-products/*"
        }
    ]
}
```

### Step 8: Security Groups

**EC2 Security Group:**
- Inbound: HTTP (80), HTTPS (443), SSH (22)
- Outbound: All traffic

**RDS Security Group:**
- Inbound: MySQL (3306) from EC2 security group only
- Outbound: All traffic

---

## 💳 Razorpay Integration

### Setup Steps

1. **Create Razorpay Account**
   - Sign up at https://razorpay.com
   - Complete KYC verification
   - Get API keys from Dashboard

2. **Test Mode vs Live Mode**
   - Test Mode: Use test API keys (rzp_test_xxx)
   - Live Mode: Use live API keys after activation

### Integration Flow

```python
# 1. Create Razorpay Order
client = razorpay.Client(auth=(KEY_ID, KEY_SECRET))
order = client.order.create({
    'amount': 50000,  # in paise (₹500)
    'currency': 'INR',
    'receipt': 'order_FF12345'
})

# 2. Display Razorpay Checkout (Frontend)
options = {
    'key': RAZORPAY_KEY_ID,
    'amount': order['amount'],
    'currency': 'INR',
    'order_id': order['id'],
    'handler': function(response) {
        // Send to server for verification
    }
}
var rzp = new Razorpay(options);
rzp.open();

# 3. Verify Payment Signature (Backend)
generated_signature = hmac.new(
    KEY_SECRET.encode(),
    f"{order_id}|{payment_id}".encode(),
    hashlib.sha256
).hexdigest()

if generated_signature == razorpay_signature:
    # Payment verified
    update_order_status('completed')
```

### Webhook Configuration

```python
# Configure webhook URL in Razorpay Dashboard
# https://your-domain.com/api/razorpay/webhook

@app.route('/api/razorpay/webhook', methods=['POST'])
def razorpay_webhook():
    webhook_secret = 'your_webhook_secret'
    webhook_signature = request.headers.get('X-Razorpay-Signature')
    
    # Verify webhook signature
    # Process payment events
    return jsonify({'status': 'success'})
```

---

## 🔐 Security Best Practices

1. **Password Security**
   - Use Werkzeug password hashing
   - Minimum 6 characters
   - Never store plain text passwords

2. **Session Management**
   - Use secure session cookies
   - Enable HTTPONLY flag
   - Set appropriate session timeout

3. **Input Validation**
   - Validate all user inputs
   - Use Flask-WTF for forms
   - Prevent SQL injection with ORM

4. **HTTPS**
   - Use SSL/TLS certificates
   - Force HTTPS in production
   - Secure cookie transmission

5. **AWS Security**
   - Use IAM roles instead of access keys
   - Implement least privilege principle
   - Enable CloudWatch logging

6. **Database Security**
   - Use parameterized queries
   - Regular backups
   - Encrypt sensitive data

---

## 📞 Support

For issues or questions, contact: support@furnishfusion.com

---

**Furnish Fusion** - Your Online Destination for Stylish Living 🛋️
