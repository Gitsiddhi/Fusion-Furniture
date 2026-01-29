"""
Temporarily update products with accessible placeholder images
This will make images show on the website while S3 is being configured
"""
from app import create_app
from models import db, Product

# Free CDN placeholder images for furniture
TEMP_IMAGES = {
    'Sofa': 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=400&h=300&fit=crop',
    'Bed': 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=400&h=300&fit=crop',
    'Chair': 'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=400&h=300&fit=crop',
    'Table': 'https://images.unsplash.com/photo-1530018607912-eff2daa1bac4?w=400&h=300&fit=crop',
    'Wardrobe': 'https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=400&h=300&fit=crop',
    'Cabinet': 'https://images.unsplash.com/photo-1594620302200-9a762244a156?w=400&h=300&fit=crop',
    'Dining Set': 'https://images.unsplash.com/photo-1617806118233-18e1de247200?w=400&h=300&fit=crop',
}

def use_temp_images():
    """Temporarily use accessible images"""
    app = create_app('development')
    
    with app.app_context():
        products = Product.query.all()
        updated = 0
        
        print(f"\nUpdating {len(products)} products with temporary accessible images...\n")
        
        for product in products:
            # Find matching category or use Sofa as default
            temp_url = TEMP_IMAGES.get(product.category, TEMP_IMAGES['Sofa'])
            product.image_url = temp_url
            updated += 1
            print(f"✓ {product.name} → Temporary image")
        
        db.session.commit()
        print(f"\n✅ Updated {updated} products with temporary images!")
        print("🌐 Images are now accessible and will display on the website")
        print("⚠️  Remember to switch back to S3 URLs once bucket permissions are fixed\n")

if __name__ == '__main__':
    use_temp_images()
