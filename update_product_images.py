"""
Update existing products with S3 bucket image URLs
"""
from app import create_app
from models import db, Product

# Sample S3 image URLs - Add your actual S3 image URLs here
S3_IMAGES = {
    'Bed': 'https://furniture-image.s3.eu-north-1.amazonaws.com/bed.webp',
    'Sofa': 'https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp',
    'Chair': 'https://furniture-image.s3.eu-north-1.amazonaws.com/chair.webp',
    'Table': 'https://furniture-image.s3.eu-north-1.amazonaws.com/table.webp',
    'Wardrobe': 'https://furniture-image.s3.eu-north-1.amazonaws.com/wardrobe.webp',
    'Desk': 'https://furniture-image.s3.eu-north-1.amazonaws.com/desk.webp',
    'Cabinet': 'https://furniture-image.s3.eu-north-1.amazonaws.com/cabinet.webp',
    'Dining Table': 'https://furniture-image.s3.eu-north-1.amazonaws.com/dining-table.webp',
}

def update_products():
    """Update all products with S3 image URLs"""
    app = create_app('development')
    
    with app.app_context():
        products = Product.query.all()
        
        if not products:
            print("No products found in database!")
            return
        
        print(f"Found {len(products)} products. Updating images...")
        updated = 0
        
        for product in products:
            # Try to match category or use bed.webp as default
            if product.category in S3_IMAGES:
                product.image_url = S3_IMAGES[product.category]
                updated += 1
                print(f"✓ Updated {product.name} ({product.category}) -> {product.image_url}")
            else:
                # Use bed.webp as default
                product.image_url = 'https://furniture-image.s3.eu-north-1.amazonaws.com/bed.webp'
                updated += 1
                print(f"✓ Updated {product.name} ({product.category}) -> Default image")
        
        db.session.commit()
        print(f"\n✅ Successfully updated {updated} products with S3 image URLs!")

if __name__ == '__main__':
    update_products()
