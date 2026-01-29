# MySQL Setup Guide for Furnish Fusion

## Quick Start

You have **3 options** to set up your MySQL database:

### Option 1: Complete Automated Setup (Recommended)
```bash
python3 complete_setup.py
```
This script will:
- Create the MySQL database
- Create database user with permissions
- Initialize all tables
- Create admin user
- Test everything

### Option 2: Test Connection First
```bash
python3 test_mysql_connection.py
```
Use this to diagnose connection issues before running setup.

### Option 3: Step-by-Step Manual Setup
Follow the steps below if you prefer manual control.

---

## Prerequisites

1. **MySQL Server must be installed and running**

   Check if MySQL is running:
   ```bash
   sudo systemctl status mysql
   ```

   Start MySQL if not running:
   ```bash
   sudo systemctl start mysql
   ```

2. **Know your MySQL root password**
   - If you don't remember it, you may need to reset it
   - If there's no password, just press Enter when prompted

---

## Step-by-Step Manual Setup

### Step 1: Create Database and User

Run the setup script:
```bash
python3 setup_mysql.py
```

This will:
- Ask for your MySQL root password
- Create database `furnish_fusion`
- Create user `furnish_user` with password `furnish_pass`
- Grant necessary privileges

### Step 2: Initialize Database Tables

Run the app once to create tables:
```bash
python3 app.py
```

The app will automatically create all necessary tables when it starts.

### Step 3: Create Admin User

```bash
python3 create_admin.py
```

This creates an admin user with:
- **Username:** admin
- **Password:** admin123
- **Email:** admin@furnishfusion.com

⚠️ **Change the password after first login!**

---

## Troubleshooting

### Issue: "Access denied for user 'root'"
**Solution:** Your root password is incorrect
```bash
# Reset MySQL root password (Ubuntu/Debian)
sudo mysql
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'your_new_password';
FLUSH PRIVILEGES;
exit;
```

### Issue: "Can't connect to MySQL server"
**Solution:** MySQL is not running
```bash
# Start MySQL
sudo systemctl start mysql

# Enable MySQL to start on boot
sudo systemctl enable mysql
```

### Issue: "Database furnish_fusion already exists"
**Solution:** Drop and recreate (⚠️ This deletes all data!)
```bash
mysql -u root -p
DROP DATABASE furnish_fusion;
exit;
python3 setup_mysql.py
```

### Issue: PyMySQL not installed
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

---

## Verify Setup

After completing setup, verify everything works:

```bash
python3 test_mysql_connection.py
```

This will test:
- Root connection
- Database existence
- User permissions
- Table creation

---

## Database Configuration

The application uses these MySQL credentials (defined in `config.py`):

```python
MYSQL_HOST = 'localhost'
MYSQL_USER = 'furnish_user'
MYSQL_PASSWORD = 'FurnishPass@2026'
MYSQL_DB = 'furnish_fusion'
```

You can override these with environment variables:
```bash
export MYSQL_HOST=localhost
export MYSQL_USER=furnish_user
export MYSQL_PASSWORD=FurnishPass@2026
export MYSQL_DB=furnish_fusion
```

---

## Running the Application

Once setup is complete:

```bash
python3 app.py
```

Then open your browser to:
- **Website:** http://localhost:5001
- **Admin Panel:** http://localhost:5001/admin (login with admin/admin123)

---

## Admin Credentials

Default admin login:
- **Username:** admin
- **Password:** admin123

⚠️ **IMPORTANT:** Change this password immediately after first login!

---

## Common MySQL Commands

```bash
# Login to MySQL
mysql -u root -p

# Show databases
SHOW DATABASES;

# Use furnish_fusion database
USE furnish_fusion;

# Show tables
SHOW TABLES;

# Show users
SELECT user, host FROM mysql.user;

# Check user privileges
SHOW GRANTS FOR 'furnish_user'@'localhost';
```

---

## Need Help?

If you're still having issues:

1. Check MySQL is running: `sudo systemctl status mysql`
2. Verify root password works: `mysql -u root -p`
3. Run the test script: `python3 test_mysql_connection.py`
4. Check application logs for detailed error messages
5. Make sure all Python dependencies are installed: `pip install -r requirements.txt`

---

## Security Notes

🔒 **For Production:**
- Change default passwords
- Use strong passwords for database and admin
- Don't commit passwords to git
- Use environment variables for sensitive data
- Enable SSL for MySQL connections
- Restrict database user permissions
