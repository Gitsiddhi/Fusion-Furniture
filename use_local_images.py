#!/usr/bin/env python3
"""
Use Local Images Instead of S3
This script updates all products to use local image paths
"""
import os
from app import create_app
from models import db, Product

def use_local_images():
    """Update all products to use local image URLs"""
    app = create_app('development')
    
    with app.app_context():
        print("=" * 80)
        print("SWITCHING TO LOCAL IMAGES")
        print("=" * 80)
        print()
        
        # Create images directory if it doesn't exist
        images_dir = os.path.join('static', 'images', 'products')
        os.makedirs(images_dir, exist_ok=True)
        print(f"✓ Images directory created: {images_dir}")
        print()
        
        # Define category to image mapping (using placeholder URLs)
        category_images = {
            'Sofa': '/static/images/products/sofa.jpg',
            'Bed': '/static/images/products/bed.jpg',
            'Table': '/static/images/products/table.jpg',
            'Chair': '/static/images/products/chair.jpg',
            'Wardrobe': '/static/images/products/wardrobe.jpg',
        }
        
        # For now, use Unsplash placeholder images
        unsplash_images = {
            'Sofa': 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800&h=600&fit=crop',
            'Bed': 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=800&h=600&fit=crop',
            'Table': 'https://images.unsplash.com/photo-1617806118233-18e1de247200?w=800&h=600&fit=crop',
            'Chair': 'https://images.unsplash.com/photo-1503602642458-232111445657?w=800&h=600&fit=crop',
            'Wardrobe': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&h=600&fit=crop',
        }
        
        # Update all products
        products = Product.query.all()
        updated_count = 0
        
        for product in products:
            old_url = product.image_url
            category = product.category
            
            # Use Unsplash images as placeholders
            if category in unsplash_images:
                product.image_url = unsplash_images[category]
            else:
                # Default fallback image
                product.image_url = 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800&h=600&fit=crop'
            
            print(f"✓ {product.name}")
            print(f"  Old: {old_url}")
            print(f"  New: {product.image_url}")
            print()
            
            updated_count += 1
        
        # Commit changes
        db.session.commit()
        
        print("=" * 80)
        print(f"✅ SUCCESS! Updated {updated_count} products")
        print("=" * 80)
        print()
        print("📝 Note: Currently using Unsplash placeholder images")
        print("   These are free and will work immediately!")
        print()
        print("Next steps:")
        print("  1. Refresh your website at http://localhost:5001")
        print("  2. Images should now display correctly")
        print("  3. Later, you can replace with your own images in static/images/products/")
        print()

if __name__ == '__main__':
    try:
        use_local_images()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
