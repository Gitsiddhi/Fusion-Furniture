"""
Create admin user for Furnish Fusion
"""
from app import create_app, db
from models import User

def create_admin():
    app = create_app('development')
    with app.app_context():
        # Check if admin already exists
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print("❌ Admin user already exists!")
            return
        
        # Create admin user
        admin_user = User(
            username='admin',
            email='admin@furnishfusion.com',
            full_name='Administrator',
            is_admin=True
        )
        admin_user.set_password('admin123')  # Change this password!
        
        try:
            db.session.add(admin_user)
            db.session.commit()
            print("✅ Admin user created successfully!")
            print("Username: admin")
            print("Password: admin123")
            print("⚠️  Please change the password after first login!")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error creating admin user: {str(e)}")

if __name__ == '__main__':
    create_admin()
