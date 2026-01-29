"""Check products in database"""
from app import create_app
from models import db, Product

app = create_app('development')

with app.app_context():
    products = Product.query.all()
    print(f"\n{'='*80}")
    print(f"Total Products: {len(products)}")
    print(f"{'='*80}\n")
    
    for p in products:
        print(f"ID: {p.id}")
        print(f"Name: {p.name}")
        print(f"Category: {p.category}")
        print(f"Image URL: {p.image_url}")
        print("-" * 80)
