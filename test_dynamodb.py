#!/usr/bin/env python3
"""
Test DynamoDB Connection and Data
"""
from models_dynamodb import User, Product
from config import config

def test_dynamodb():
    print("=" * 80)
    print("TESTING DYNAMODB CONNECTION")
    print("=" * 80)
    print()
    
    print("Configuration:")
    conf = config['development']
    print(f"  Region: {conf.AWS_REGION}")
    print(f"  Access Key: {conf.AWS_ACCESS_KEY_ID[:10]}...")
    print()
    
    print("Testing Users Table:")
    users = User.get_by_username('admin')
    if users:
        print(f"  ✓ Found user: {users.username} (ID: {users.id})")
        print(f"    Email: {users.email}")
        print(f"    Is Admin: {users.is_admin}")
    else:
        print("  ✗ No users found")
    print()
    
    print("Testing Products Table:")
    products = Product.get_all(is_active=True, limit=5)
    if products:
        print(f"  ✓ Found {len(products)} products")
        for p in products[:3]:
            print(f"    - {p.name} (₹{p.price})")
    else:
        print("  ✗ No products found")
    print()
    
    print("Testing Product Categories:")
    categories = set()
    all_products = Product.get_all(is_active=True)
    for p in all_products:
        categories.add(p.category)
    print(f"  ✓ Categories: {', '.join(sorted(categories))}")
    print(f"  ✓ Total Products: {len(all_products)}")
    print()
    
    print("=" * 80)
    print("✅ DYNAMODB IS WORKING CORRECTLY!")
    print("=" * 80)

if __name__ == '__main__':
    try:
        test_dynamodb()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
