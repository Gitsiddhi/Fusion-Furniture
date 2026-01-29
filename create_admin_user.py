#!/usr/bin/env python3
"""
Create admin user for Furnish Fusion
"""

from models_dynamodb import User

def create_admin():
    """Create admin user"""
    print("=" * 80)
    print("👤 CREATING ADMIN USER")
    print("=" * 80)
    print()
    
    # Check if admin already exists
    existing_admin = User.get_by_username('admin')
    if existing_admin:
        print("⚠️  Admin user already exists!")
        print(f"   Username: {existing_admin.username}")
        print(f"   Email: {existing_admin.email}")
        print()
        return
    
    # Create new admin user
    admin = User(
        username='admin',
        email='admin@furnishfusion.com',
        full_name='Admin User',
        phone='1234567890',
        is_admin=True
    )
    
    admin.set_password('admin123')  # Change this password in production!
    
    try:
        admin.save()
        print("✅ Admin user created successfully!")
        print()
        print("📋 Login Credentials:")
        print("   Username: admin")
        print("   Password: admin123")
        print("   Email: admin@furnishfusion.com")
        print()
        print("🔗 Admin Panel: http://127.0.0.1:5001/admin")
        print()
        print("⚠️  IMPORTANT: Change the password after first login!")
        print()
        
    except Exception as e:
        print(f"❌ Error creating admin user: {str(e)}")
    
    print("=" * 80)


if __name__ == "__main__":
    create_admin()
