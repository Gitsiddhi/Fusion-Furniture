#!/usr/bin/env python3
"""
Add sample products with images from the furniture-fusion S3 bucket
"""

from models_dynamodb import Product

# Base S3 URL
S3_BASE_URL = "https://furniture-fusion.s3.eu-north-1.amazonaws.com/"

# Product data with S3 images
products_data = [
    {
        'name': 'L-Shaped Sofa',
        'description': 'Modern L-shaped sofa perfect for spacious living rooms. Features premium fabric upholstery and comfortable seating.',
        'category': 'Sofa',
        'price': 45999,
        'discount_price': 39999,
        'stock': 15,
        'image_url': S3_BASE_URL + 'Lshaped sofa.jpg',
        'material': 'Fabric',
        'color': 'Gray',
        'dimensions': '280x180x85 cm',
        'weight': 95.0,
        'is_featured': True
    },
    {
        'name': 'Modern L-Shaped Sofa',
        'description': 'Contemporary L-shaped sofa with elegant design and plush cushioning.',
        'category': 'Sofa',
        'price': 52999,
        'discount_price': 47999,
        'stock': 10,
        'image_url': S3_BASE_URL + 'ModerLshaped sofa.webp',
        'material': 'Premium Fabric',
        'color': 'Beige',
        'dimensions': '300x190x90 cm',
        'weight': 105.0,
        'is_featured': True
    },
    {
        'name': 'King Sized Bed with Storage',
        'description': 'Luxurious king-sized bed with built-in storage compartments. Perfect for modern bedrooms.',
        'category': 'Bed',
        'price': 38999,
        'discount_price': 34999,
        'stock': 12,
        'image_url': S3_BASE_URL + 'KingsizedBedwithstorage.webp',
        'material': 'Engineered Wood',
        'color': 'Walnut',
        'dimensions': '200x180x120 cm',
        'weight': 80.0,
        'is_featured': True
    },
    {
        'name': 'Modern Platform Bed',
        'description': 'Sleek platform bed with contemporary design and sturdy construction.',
        'category': 'Bed',
        'price': 29999,
        'discount_price': 26999,
        'stock': 18,
        'image_url': S3_BASE_URL + 'Mordernplatform-bed.webp',
        'material': 'Solid Wood',
        'color': 'Natural',
        'dimensions': '190x150x100 cm',
        'weight': 65.0,
        'is_featured': False
    },
    {
        'name': 'Classic Wooden Bed',
        'description': 'Traditional wooden bed with elegant headboard design.',
        'category': 'Bed',
        'price': 24999,
        'discount_price': 21999,
        'stock': 20,
        'image_url': S3_BASE_URL + 's-bed.jpg',
        'material': 'Solid Wood',
        'color': 'Brown',
        'dimensions': '190x120x100 cm',
        'weight': 55.0,
        'is_featured': False
    },
    {
        'name': '6 Seater Dining Table Set',
        'description': 'Complete dining table set with 6 comfortable chairs. Perfect for family dinners.',
        'category': 'Table',
        'price': 35999,
        'discount_price': 31999,
        'stock': 8,
        'image_url': S3_BASE_URL + '6seaterdiningtable set.webp',
        'material': 'Solid Wood',
        'color': 'Dark Brown',
        'dimensions': '180x90x75 cm',
        'weight': 85.0,
        'is_featured': True
    },
    {
        'name': 'Dining Table Set',
        'description': 'Elegant dining table with matching chairs for modern homes.',
        'category': 'Table',
        'price': 32999,
        'discount_price': 28999,
        'stock': 10,
        'image_url': S3_BASE_URL + 'dining tableset.jpg',
        'material': 'Engineered Wood',
        'color': 'Honey',
        'dimensions': '150x90x75 cm',
        'weight': 70.0,
        'is_featured': False
    },
    {
        'name': 'Coffee Table',
        'description': 'Stylish coffee table perfect for living room centerpiece.',
        'category': 'Table',
        'price': 8999,
        'discount_price': 7499,
        'stock': 25,
        'image_url': S3_BASE_URL + 'coffeetable.jpg',
        'material': 'Glass & Wood',
        'color': 'Black & Wood',
        'dimensions': '120x60x45 cm',
        'weight': 25.0,
        'is_featured': False
    },
    {
        'name': 'Executive Office Chair',
        'description': 'Premium ergonomic office chair with lumbar support and adjustable features.',
        'category': 'Chair',
        'price': 12999,
        'discount_price': 10999,
        'stock': 30,
        'image_url': S3_BASE_URL + 'executive office chair.webp',
        'material': 'Mesh & Leather',
        'color': 'Black',
        'dimensions': '65x65x120 cm',
        'weight': 18.0,
        'is_featured': True
    },
    {
        'name': 'Gaming Chair Pro',
        'description': 'Professional gaming chair with RGB lighting and maximum comfort for long gaming sessions.',
        'category': 'Chair',
        'price': 15999,
        'discount_price': 13999,
        'stock': 22,
        'image_url': S3_BASE_URL + 'gaming chair pro.jpg',
        'material': 'PU Leather',
        'color': 'Black & Red',
        'dimensions': '70x70x130 cm',
        'weight': 22.0,
        'is_featured': True
    },
    {
        'name': 'Premium Leather Recliner',
        'description': 'Luxurious leather recliner with premium comfort and style.',
        'category': 'Chair',
        'price': 28999,
        'discount_price': 24999,
        'stock': 12,
        'image_url': S3_BASE_URL + 'premium reather recliner.jpg',
        'material': 'Genuine Leather',
        'color': 'Brown',
        'dimensions': '90x90x110 cm',
        'weight': 35.0,
        'is_featured': False
    },
    {
        'name': 'Sliding Door Wardrobe',
        'description': 'Space-saving sliding door wardrobe with ample storage space.',
        'category': 'Wardrobe',
        'price': 42999,
        'discount_price': 38999,
        'stock': 8,
        'image_url': S3_BASE_URL + 'sliding door wardrobe.jpg',
        'material': 'Engineered Wood',
        'color': 'White',
        'dimensions': '200x60x220 cm',
        'weight': 120.0,
        'is_featured': False
    },
    {
        'name': 'Wooden 3 Door Wardrobe',
        'description': 'Classic 3-door wardrobe with mirror and multiple compartments.',
        'category': 'Wardrobe',
        'price': 38999,
        'discount_price': 34999,
        'stock': 10,
        'image_url': S3_BASE_URL + 'wooden wardrobe 3 door.webp',
        'material': 'Solid Wood',
        'color': 'Brown',
        'dimensions': '180x55x200 cm',
        'weight': 100.0,
        'is_featured': False
    }
]

def add_products():
    """Add products to DynamoDB"""
    print("=" * 80)
    print("🛋️  ADDING PRODUCTS TO DATABASE")
    print("=" * 80)
    print()
    
    added_count = 0
    
    for product_data in products_data:
        try:
            product = Product(
                name=product_data['name'],
                description=product_data['description'],
                category=product_data['category'],
                price=product_data['price'],
                discount_price=product_data.get('discount_price'),
                stock=product_data['stock'],
                image_url=product_data['image_url'],
                material=product_data.get('material'),
                color=product_data.get('color'),
                dimensions=product_data.get('dimensions'),
                weight=product_data.get('weight'),
                is_featured=product_data.get('is_featured', False),
                is_active=True
            )
            
            product.save()
            added_count += 1
            
            status = "⭐ Featured" if product.is_featured else "✅ Active"
            print(f"{status} | {product.name}")
            print(f"   Category: {product.category} | Price: ₹{product.price}")
            print(f"   Image: {product.image_url}")
            print("-" * 80)
            
        except Exception as e:
            print(f"❌ Error adding {product_data['name']}: {str(e)}")
    
    print()
    print("=" * 80)
    print(f"✅ Successfully added {added_count} products!")
    print("=" * 80)


if __name__ == "__main__":
    add_products()
