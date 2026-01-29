#!/usr/bin/env python3
"""
Complete setup script for Furnish Fusion with MySQL
This script will:
1. Create MySQL database and user
2. Initialize database tables
3. Create admin user
"""
import pymysql
import sys
import getpass
from app import create_app
from models import db, User

# MySQL connection details
MYSQL_HOST = 'localhost'
MYSQL_USER = 'furnish_user'
MYSQL_PASSWORD = 'FurnishPass@2026'  # Stronger password for MySQL policy
MYSQL_DB = 'furnish_fusion'

def step1_create_database():
    """Step 1: Create MySQL database and user"""
    print("\n" + "="*70)
    print("STEP 1: Setting up MySQL Database")
    print("="*70)
    
    connection = None
    try:
        # Ask for root password
        print("\n⚠️  Enter your MySQL root password")
        print("   (If you don't have a root password, just press Enter)")
        root_password = getpass.getpass("MySQL root password: ")
        
        # Connect to MySQL server
        print("\n🔄 Connecting to MySQL server...")
        connection = pymysql.connect(
            host=MYSQL_HOST,
            user='root',
            password=root_password,
            cursorclass=pymysql.cursors.DictCursor
        )
        
        with connection.cursor() as cursor:
            # Create database
            print(f"📦 Creating database '{MYSQL_DB}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            
            # Create user and grant privileges
            print(f"👤 Creating user '{MYSQL_USER}'...")
            cursor.execute(f"DROP USER IF EXISTS '{MYSQL_USER}'@'localhost'")
            cursor.execute(f"CREATE USER '{MYSQL_USER}'@'localhost' IDENTIFIED BY '{MYSQL_PASSWORD}'")
            cursor.execute(f"GRANT ALL PRIVILEGES ON {MYSQL_DB}.* TO '{MYSQL_USER}'@'localhost'")
            cursor.execute("FLUSH PRIVILEGES")
            
        connection.commit()
        print(f"\n✅ Database '{MYSQL_DB}' created successfully!")
        print(f"✅ User '{MYSQL_USER}' created with full privileges!")
        return True
        
    except pymysql.Error as e:
        print(f"\n❌ MySQL Error: {e}")
        print("\n💡 Troubleshooting tips:")
        print("   - Make sure MySQL server is running")
        print("   - Verify your root password is correct")
        print("   - On Linux, try: sudo systemctl start mysql")
        return False
    finally:
        if connection:
            connection.close()

def step2_test_connection():
    """Step 2: Test connection to the created database"""
    print("\n" + "="*70)
    print("STEP 2: Testing Database Connection")
    print("="*70)
    
    try:
        print(f"\n🔄 Connecting to database '{MYSQL_DB}'...")
        connection = pymysql.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DB,
            cursorclass=pymysql.cursors.DictCursor
        )
        print(f"✅ Successfully connected to database!")
        print(f"\n📝 Connection Details:")
        print(f"   Host: {MYSQL_HOST}")
        print(f"   Database: {MYSQL_DB}")
        print(f"   User: {MYSQL_USER}")
        connection.close()
        return True
    except pymysql.Error as e:
        print(f"❌ Connection test failed: {e}")
        return False

def step3_create_tables():
    """Step 3: Create database tables"""
    print("\n" + "="*70)
    print("STEP 3: Creating Database Tables")
    print("="*70)
    
    try:
        app = create_app('development')
        with app.app_context():
            print("\n🔄 Creating tables...")
            db.create_all()
            print("✅ All database tables created successfully!")
            
            # List created tables
            result = db.session.execute(db.text("SHOW TABLES"))
            tables = [row[0] for row in result]
            print(f"\n📋 Created tables: {', '.join(tables)}")
        return True
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False

def step4_create_admin():
    """Step 4: Create admin user"""
    print("\n" + "="*70)
    print("STEP 4: Creating Admin User")
    print("="*70)
    
    try:
        app = create_app('development')
        with app.app_context():
            # Check if admin already exists
            admin = User.query.filter_by(username='admin').first()
            
            if admin:
                print("\n⚠️  Admin user already exists!")
                print("   Username: admin")
                print("\n   Do you want to reset the admin password? (yes/no)")
                choice = input("   Choice: ").strip().lower()
                
                if choice in ['yes', 'y']:
                    new_password = getpass.getpass("   Enter new admin password: ")
                    admin.set_password(new_password)
                    db.session.commit()
                    print("✅ Admin password updated successfully!")
                return True
            
            # Create new admin user
            print("\n🔄 Creating admin user...")
            admin_user = User(
                username='admin',
                email='admin@furnishfusion.com',
                full_name='Administrator',
                phone='1234567890',
                is_admin=True
            )
            admin_user.set_password('admin123')
            
            db.session.add(admin_user)
            db.session.commit()
            
            print("✅ Admin user created successfully!")
            print("\n📝 Admin Credentials:")
            print("   Username: admin")
            print("   Password: admin123")
            print("   Email: admin@furnishfusion.com")
            print("\n⚠️  IMPORTANT: Change the password after first login!")
        return True
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        return False

def main():
    """Main setup function"""
    print("\n" + "="*70)
    print("🏠 FURNISH FUSION - Complete MySQL Setup")
    print("="*70)
    print("\nThis script will set up your MySQL database and create an admin user.")
    print("Make sure MySQL server is running before continuing.")
    print("\n" + "="*70)
    
    input("\nPress Enter to continue...")
    
    # Step 1: Create database
    if not step1_create_database():
        print("\n❌ Setup failed at Step 1. Please fix the errors and try again.")
        sys.exit(1)
    
    # Step 2: Test connection
    if not step2_test_connection():
        print("\n❌ Setup failed at Step 2. Please check your database credentials.")
        sys.exit(1)
    
    # Step 3: Create tables
    if not step3_create_tables():
        print("\n❌ Setup failed at Step 3. Please check the error messages.")
        sys.exit(1)
    
    # Step 4: Create admin
    if not step4_create_admin():
        print("\n❌ Setup failed at Step 4. Please check the error messages.")
        sys.exit(1)
    
    # Success!
    print("\n" + "="*70)
    print("🎉 SETUP COMPLETED SUCCESSFULLY!")
    print("="*70)
    print("\n📝 Next Steps:")
    print("   1. Start the application: python app.py")
    print("   2. Open browser: http://localhost:5001")
    print("   3. Login with admin credentials:")
    print("      - Username: admin")
    print("      - Password: admin123")
    print("   4. Access admin panel: http://localhost:5001/admin")
    print("\n⚠️  Remember to change the admin password after first login!")
    print("="*70 + "\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
