# 🏠 Furnish Fusion - Complete Setup Guide

## 📋 What I've Done

I've created a complete setup system for connecting your Furnish Fusion application with MySQL database and creating the admin user. Here's everything that's been set up:

### ✅ New Files Created

1. **`complete_setup.py`** - All-in-one automated setup script
   - Creates MySQL database and user
   - Initializes all database tables
   - Creates admin user
   - Tests everything automatically

2. **`test_mysql_connection.py`** - Connection diagnostic tool
   - Tests MySQL root connection
   - Verifies database and user exist
   - Shows tables and status
   - Provides troubleshooting tips

3. **`setup.sh`** - Interactive bash script
   - User-friendly menu system
   - Checks MySQL status
   - Installs dependencies
   - Runs appropriate Python scripts

4. **`MYSQL_SETUP.md`** - Complete documentation
   - Step-by-step instructions
   - Troubleshooting guide
   - Common MySQL commands
   - Security notes

### 🔧 Existing Files (Already Working)

- `config.py` - Database configuration ✅
- `models.py` - Database models ✅
- `app.py` - Flask application ✅
- `setup_mysql.py` - Database creation script ✅
- `create_admin.py` - Admin user creation script ✅

---

## 🚀 Quick Start - Choose Your Method

### Method 1: Automated Setup (Easiest - Recommended)

```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
python3 complete_setup.py
```

**What it does:**
- Asks for your MySQL root password
- Creates database `furnish_fusion`
- Creates user `furnish_user` with password `furnish_pass`
- Creates all tables (users, products, orders, cart, etc.)
- Creates admin user (username: `admin`, password: `admin123`)
- Tests everything

**You'll be prompted for:**
- MySQL root password (the one you mentioned but didn't complete)

---

### Method 2: Interactive Bash Script

```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
./setup.sh
```

**Features:**
- Menu-driven interface
- Checks if MySQL is running
- Options for complete or partial setup
- User-friendly prompts

---

### Method 3: Test First, Then Setup

If you want to check your MySQL connection first:

```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
python3 test_mysql_connection.py
```

Then run the complete setup:
```bash
python3 complete_setup.py
```

---

## 📝 What You Need to Know

### MySQL Root Password
You mentioned your MySQL root password but didn't complete the sentence. You'll need it for setup. If you:
- **Know the password** → Enter it when prompted
- **Have no password** → Just press Enter when prompted
- **Forgot password** → See "Reset MySQL Root Password" below

### Admin Credentials (After Setup)
- **Username:** `admin`
- **Password:** `admin123`
- **Email:** `admin@furnishfusion.com`

⚠️ **IMPORTANT:** Change this password after first login!

### Database Credentials
- **Host:** `localhost`
- **Database:** `furnish_fusion`
- **User:** `furnish_user`
- **Password:** `FurnishPass@2026`

---

## 🔍 Troubleshooting

### Issue: MySQL is not running

```bash
# Start MySQL
sudo systemctl start mysql

# Check status
sudo systemctl status mysql

# Enable on boot
sudo systemctl enable mysql
```

### Issue: Don't remember MySQL root password

**Reset root password:**
```bash
# Stop MySQL
sudo systemctl stop mysql

# Start MySQL in safe mode
sudo mysqld_safe --skip-grant-tables &

# Login without password
mysql -u root

# In MySQL console:
USE mysql;
UPDATE user SET authentication_string=PASSWORD('your_new_password') WHERE User='root';
FLUSH PRIVILEGES;
exit;

# Restart MySQL
sudo systemctl restart mysql
```

### Issue: PyMySQL not installed

```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
pip install -r requirements.txt
```

### Issue: "Database already exists" error

If you need to start fresh:
```bash
mysql -u root -p
DROP DATABASE furnish_fusion;
DROP USER 'furnish_user'@'localhost';
exit;

# Then run setup again
python3 complete_setup.py
```

---

## ✨ After Setup - Running the Application

Once setup is complete:

```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
python3 app.py
```

**Access your application:**
- **Website:** http://localhost:5001
- **Admin Panel:** http://localhost:5001/admin
- **Login:** Use `admin` / `admin123`

---

## 🎯 Step-by-Step Verification

Run these commands to verify everything:

```bash
# 1. Check MySQL is running
sudo systemctl status mysql

# 2. Test connection
python3 test_mysql_connection.py

# 3. Verify admin user exists
mysql -u furnish_user -pfurnish_pass furnish_fusion -e "SELECT username, email, is_admin FROM users WHERE is_admin=1;"

# 4. Show all tables
mysql -u furnish_user -pfurnish_pass furnish_fusion -e "SHOW TABLES;"
```

---

## 📊 Database Tables Created

After setup, these tables will be created:
- `users` - Customer and admin accounts
- `products` - Furniture items
- `cart` - Shopping cart items
- `orders` - Customer orders
- `order_items` - Individual items in orders

---

## 🔐 Security Checklist

- [ ] Change admin password after first login
- [ ] Change default database password in production
- [ ] Don't commit passwords to git
- [ ] Use environment variables for secrets
- [ ] Enable MySQL SSL in production
- [ ] Regularly backup database

---

## 💡 Common Commands

### MySQL Commands
```bash
# Login to MySQL
mysql -u root -p

# Login as furnish_user
mysql -u furnish_user -pfurnish_pass furnish_fusion

# Show all databases
SHOW DATABASES;

# Use furnish_fusion database
USE furnish_fusion;

# Show all tables
SHOW TABLES;

# Show users
SELECT User, Host FROM mysql.user;

# Check user permissions
SHOW GRANTS FOR 'furnish_user'@'localhost';
```

### Application Commands
```bash
# Run application
python3 app.py

# Create admin (if needed again)
python3 create_admin.py

# Test database connection
python3 test_mysql_connection.py

# Complete setup (can run multiple times)
python3 complete_setup.py
```

---

## 📞 Need Help?

If you encounter any issues:

1. ✅ Make sure MySQL is running: `sudo systemctl status mysql`
2. ✅ Verify root password: `mysql -u root -p`
3. ✅ Run test script: `python3 test_mysql_connection.py`
4. ✅ Check Python dependencies: `pip list | grep -i pymysql`
5. ✅ Review error messages carefully

---

## 🎉 Success Indicators

You'll know everything is working when:
- ✅ `test_mysql_connection.py` shows all tests passed
- ✅ You can login to MySQL with furnish_user
- ✅ `python3 app.py` starts without errors
- ✅ You can access http://localhost:5001
- ✅ You can login as admin at http://localhost:5001/admin

---

**Ready to start?**

Run this command now:
```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion" && python3 complete_setup.py
```

When prompted, enter your MySQL root password (the one you were about to tell me). If you don't have one, just press Enter.

Good luck! 🚀
