#!/usr/bin/env python3
"""
Quick MySQL connection test script
"""
import pymysql
import getpass
import sys

def test_mysql_connection():
    """Test MySQL connection with different credentials"""
    print("\n" + "="*60)
    print("MySQL Connection Test")
    print("="*60)
    
    # Test 1: Test root connection
    print("\n📌 Test 1: Testing root connection")
    print("Enter your MySQL root password (press Enter if no password):")
    root_password = getpass.getpass("Root password: ")
    
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password=root_password,
            cursorclass=pymysql.cursors.DictCursor
        )
        print("✅ Root connection successful!")
        
        # Show databases
        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES")
            databases = [row['Database'] for row in cursor.fetchall()]
            print(f"📋 Available databases: {', '.join(databases)}")
        
        connection.close()
        
        # Test 2: Check if furnish_fusion database exists
        print("\n📌 Test 2: Checking for 'furnish_fusion' database")
        if 'furnish_fusion' in databases:
            print("✅ Database 'furnish_fusion' exists!")
            
            # Test furnish_user connection
            print("\n📌 Test 3: Testing furnish_user connection")
            try:
                user_connection = pymysql.connect(
                    host='localhost',
                    user='furnish_user',
                    password='FurnishPass@2026',
                    database='furnish_fusion',
                    cursorclass=pymysql.cursors.DictCursor
                )
                print("✅ User 'furnish_user' can connect to database!")
                
                # Show tables
                with user_connection.cursor() as cursor:
                    cursor.execute("SHOW TABLES")
                    tables = [list(row.values())[0] for row in cursor.fetchall()]
                    if tables:
                        print(f"📋 Existing tables: {', '.join(tables)}")
                    else:
                        print("⚠️  No tables found. Run 'python complete_setup.py' to create them.")
                
                user_connection.close()
                
                print("\n" + "="*60)
                print("✅ All tests passed! Your MySQL setup is working!")
                print("="*60)
                return True
                
            except pymysql.Error as e:
                print(f"❌ User connection failed: {e}")
                print("\n💡 Solution: Run 'python complete_setup.py' to create the user.")
                return False
        else:
            print("⚠️  Database 'furnish_fusion' not found!")
            print("\n💡 Solution: Run 'python complete_setup.py' to create everything.")
            return False
            
    except pymysql.Error as e:
        print(f"❌ Root connection failed: {e}")
        print("\n💡 Possible issues:")
        print("   - MySQL server is not running")
        print("   - Wrong root password")
        print("   - MySQL not installed")
        print("\n   Try:")
        print("   - Start MySQL: sudo systemctl start mysql")
        print("   - Check status: sudo systemctl status mysql")
        return False

if __name__ == '__main__':
    try:
        test_mysql_connection()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test cancelled by user.")
        sys.exit(0)
