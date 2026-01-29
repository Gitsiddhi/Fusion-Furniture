#!/usr/bin/env python3
"""
Initialize DynamoDB Tables and Migrate Data from MySQL
"""
import sys
from models_dynamodb import init_dynamodb_tables, User, Product, Cart, Order, OrderItem
from models import db, User as MySQLUser, Product as MySQLProduct
from app import create_app

def migrate_data_to_dynamodb():
    """Migrate data from MySQL to DynamoDB"""
    # Create MySQL app - temporarily import old models
    import importlib.util
    import sys
    
    # Load models.py module dynamically
    spec = importlib.util.spec_from_file_location("models_mysql", "models.py")
    models_mysql = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(models_mysql)
    
    MySQLUser = models_mysql.User
    MySQLProduct = models_mysql.Product
    mysql_db = models_mysql.db
    
    # Create Flask app with MySQL
    from flask import Flask
    from config import config
    
    mysql_app = Flask(__name__)
    mysql_app.config.from_object(config['development'])
    mysql_db.init_app(mysql_app)
    
    with mysql_app.app_context():
        print("=" * 80)
        print("MIGRATING DATA FROM MYSQL TO DYNAMODB")
        print("=" * 80)
        print()
        
        # Initialize DynamoDB tables
        print("Step 1: Initializing DynamoDB tables...")
        try:
            init_dynamodb_tables()
            print("✓ DynamoDB tables created/verified")
        except Exception as e:
            print(f"✗ Error: {e}")
            return
        
        print()
        print("Step 2: Migrating users...")
        mysql_users = MySQLUser.query.all()
        for mysql_user in mysql_users:
            dynamo_user = User(
                id=str(mysql_user.id),
                username=mysql_user.username,
                email=mysql_user.email,
                password_hash=mysql_user.password_hash,
                full_name=mysql_user.full_name,
                phone=mysql_user.phone,
                address=mysql_user.address,
                city=mysql_user.city,
                state=mysql_user.state,
                pincode=mysql_user.pincode,
                is_admin=mysql_user.is_admin,
                created_at=mysql_user.created_at.isoformat()
            )
            dynamo_user.save()
            print(f"  ✓ Migrated user: {mysql_user.username}")
        
        print()
        print("Step 3: Migrating products...")
        mysql_products = MySQLProduct.query.all()
        for mysql_product in mysql_products:
            dynamo_product = Product(
                id=str(mysql_product.id),
                name=mysql_product.name,
                description=mysql_product.description,
                category=mysql_product.category,
                price=mysql_product.price,
                discount_price=mysql_product.discount_price,
                stock=mysql_product.stock,
                image_url=mysql_product.image_url,
                material=mysql_product.material,
                color=mysql_product.color,
                dimensions=mysql_product.dimensions,
                weight=mysql_product.weight,
                is_featured=mysql_product.is_featured,
                is_active=mysql_product.is_active,
                created_at=mysql_product.created_at.isoformat(),
                updated_at=mysql_product.updated_at.isoformat()
            )
            dynamo_product.save()
            print(f"  ✓ Migrated product: {mysql_product.name}")
        
        print()
        print("=" * 80)
        print("MIGRATION COMPLETED!")
        print("=" * 80)
        print()
        print(f"✓ Users migrated: {len(mysql_users)}")
        print(f"✓ Products migrated: {len(mysql_products)}")
        print()
        print("Next steps:")
        print("  1. Config is already set: USE_DYNAMODB = True")
        print("  2. Restart the application with: python3 app.py")
        print()

if __name__ == '__main__':
    try:
        migrate_data_to_dynamodb()
    except Exception as e:
        print(f"❌ Migration Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
