"""Quick check for product images"""
from app import create_app
from models import Product

app = create_app()
with app.app_context():
    products = Product.query.limit(5).all()
    print("\nFirst 5 Products:")
    print("=" * 80)
    for p in products:
        print(f"ID: {p.id} | {p.name}")
        print(f"Image: {p.image_url}")
        print("-" * 80)
