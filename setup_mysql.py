"""
Setup MySQL database for Furnish Fusion
"""
import pymysql
import sys
import getpass

# MySQL connection details
MYSQL_HOST = 'localhost'
MYSQL_USER = 'furnish_user'
MYSQL_PASSWORD = 'FurnishPass@2026'  # Stronger password for MySQL policy
MYSQL_DB = 'furnish_fusion'

def create_database():
    """Create MySQL database and user"""
    connection = None
    try:
        # Ask for root password
        print("\n⚠️  Please enter your MySQL root password:")
        root_password = getpass.getpass("MySQL root password (press Enter if no password): ")
        
        # Connect to MySQL server
        connection = pymysql.connect(
            host=MYSQL_HOST,
            user='root',
            password=root_password,
            cursorclass=pymysql.cursors.DictCursor
        )
        
        with connection.cursor() as cursor:
            # Create database
            print(f"\n📦 Creating database '{MYSQL_DB}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            
            # Create user and grant privileges
            print(f"👤 Creating user '{MYSQL_USER}'...")
            cursor.execute(f"DROP USER IF EXISTS '{MYSQL_USER}'@'localhost'")
            cursor.execute(f"CREATE USER '{MYSQL_USER}'@'localhost' IDENTIFIED BY '{MYSQL_PASSWORD}'")
            cursor.execute(f"GRANT ALL PRIVILEGES ON {MYSQL_DB}.* TO '{MYSQL_USER}'@'localhost'")
            cursor.execute("FLUSH PRIVILEGES")
            
        connection.commit()
        print(f"\n✅ Database '{MYSQL_DB}' and user '{MYSQL_USER}' created successfully!")
        print(f"\n📝 Connection details:")
        print(f"   Host: {MYSQL_HOST}")
        print(f"   Database: {MYSQL_DB}")
        print(f"   User: {MYSQL_USER}")
        print(f"   Password: {MYSQL_PASSWORD}")
        
    except pymysql.Error as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
    finally:
        if connection:
            connection.close()

def test_connection():
    """Test connection to the created database"""
    try:
        connection = pymysql.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DB,
            cursorclass=pymysql.cursors.DictCursor
        )
        print(f"\n✅ Successfully connected to database '{MYSQL_DB}'!")
        connection.close()
        return True
    except pymysql.Error as e:
        print(f"\n❌ Connection test failed: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("MySQL Database Setup for Furnish Fusion")
    print("=" * 60)
    create_database()
    test_connection()
    print("\n✅ Setup completed! You can now run the application.")
    print("=" * 60)

