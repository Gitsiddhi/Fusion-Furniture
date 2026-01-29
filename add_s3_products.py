"""
Add more products with S3 image URLs from the furniture-image bucket
"""
from app import create_app
from models import db, Product

# S3 base URL
S3_BASE_URL = 'https://furniture-image.s3.eu-north-1.amazonaws.com'


def add_more_products():
    """Add additional products with S3 images"""
    app = create_app('development')
    
    with app.app_context():
        # Additional products with S3 images
        new_products = [
            {
                'name': 'Premium Leather Recliner',
                'description': 'Luxurious leather recliner with adjustable positions. Perfect for relaxation.',
                'category': 'Chair',
                'price': 35999,
                'discount_price': 29999,
                'stock': 10,
                'image_url': f'{S3_BASE_URL}/office_chair.jpg',
                'material': 'Genuine Leather',
                'color': 'Brown',
                'dimensions': '85x95x110 cm',
                'weight': 35.0,
                'is_featured': True
            },
            {
                'name': 'Modern Platform Bed',
                'description': 'Sleek modern platform bed with minimalist design. No box spring needed.',
                'category': 'Bed',
                'price': 28000,
                'discount_price': 24999,
                'stock': 12,
                'image_url': f'{S3_BASE_URL}/bed.webp',
                'material': 'Engineered Wood',
                'color': 'Dark Walnut',
                'dimensions': '200x150x95 cm',
                'weight': 65.0,
                'is_featured': False
            },
            {
                'name': 'Sectional L-Shape Sofa',
                'description': 'Spacious sectional sofa perfect for large living rooms. Seats 6-7 people comfortably.',
                'category': 'Sofa',
                'price': 65000,
                'discount_price': 57999,
                'stock': 8,
                'image_url': f'{S3_BASE_URL}/sofa.webp',
                'material': 'Velvet Fabric',
                'color': 'Navy Blue',
                'dimensions': '280x200x90 cm',
                'weight': 95.0,
                'is_featured': True
            },
            {
                'name': 'Glass Top Coffee Table',
                'description': 'Modern glass top coffee table with chrome legs. Adds elegance to any space.',
                'category': 'Table',
                'price': 12999,
                'discount_price': 9999,
                'stock': 20,
                'image_url': f'{S3_BASE_URL}/table.webp',
                'material': 'Tempered Glass & Steel',
                'color': 'Clear',
                'dimensions': '110x60x40 cm',
                'weight': 20.0,
                'is_featured': False
            },
            {
                'name': 'Sliding Door Wardrobe',
                'description': '4-door sliding wardrobe with internal organizers. Space-saving design.',
                'category': 'Wardrobe',
                'price': 45000,
                'discount_price': 39999,
                'stock': 6,
                'image_url': f'{S3_BASE_URL}/wardrobe.webp',
                'material': 'Laminated Wood',
                'color': 'White & Oak',
                'dimensions': '240x65x210 cm',
                'weight': 150.0,
                'is_featured': False
            },
            {
                'name': 'Round Dining Table Set',
                'description': '4-seater round dining table with cushioned chairs. Perfect for small families.',
                'category': 'Table',
                'price': 22000,
                'discount_price': 18999,
                'stock': 15,
                'image_url': f'{S3_BASE_URL}/table.webp',
                'material': 'Solid Wood',
                'color': 'Honey',
                'dimensions': '120x120x75 cm',
                'weight': 50.0,
                'is_featured': True
            },
            {
                'name': 'Gaming Chair Pro',
                'description': 'Ergonomic gaming chair with lumbar support and adjustable armrests.',
                'category': 'Chair',
                'price': 15999,
                'discount_price': 12999,
                'stock': 25,
                'image_url': f'{S3_BASE_URL}/chair.webp',
                'material': 'PU Leather & Metal',
                'color': 'Black & Red',
                'dimensions': '65x70x125 cm',
                'weight': 22.0,
                'is_featured': False
            },
            {
                'name': 'Storage Ottoman Bed',
                'description': 'King size bed with hydraulic storage. Maximize your bedroom space.',
                'category': 'Bed',
                'price': 42000,
                'discount_price': 36999,
                'stock': 10,
                'image_url': f'{S3_BASE_URL}/bed.webp',
                'material': 'Engineered Wood',
                'color': 'Espresso',
                'dimensions': '200x180x110 cm',
                'weight': 85.0,
                'is_featured': True
            }
        ]
        
        current_count = Product.query.count()
        print(f"Current products: {current_count}")
        
        added = 0
        for product_data in new_products:
            # Check if product already exists
            existing = Product.query.filter_by(name=product_data['name']).first()
            if not existing:
                product = Product(**product_data)
                db.session.add(product)
                added += 1
                print(f"✓ Added: {product_data['name']}")
            else:
                print(f"⊗ Skipped (exists): {product_data['name']}")
        
        try:
            db.session.commit()
            print(f"\n✅ Successfully added {added} new products!")
            print(f"📊 Total products: {Product.query.count()}")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    add_more_products()
