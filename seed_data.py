"""
Populate database with sample products for Furnish Fusion
"""
from app import create_app, db
from models import Product

def populate_products():
    app = create_app('development')
    with app.app_context():
        # Sample products data
        products = [
            {
                'name': 'Modern L-Shape Sofa',
                'description': 'Luxurious 5-seater L-shape sofa with premium fabric upholstery. Perfect for modern living rooms with ample seating space.',
                'category': 'Sofa',
                'price': 45000,
                'discount_price': 39999,
                'stock': 15,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp',
                'material': 'Premium Fabric',
                'color': 'Gray',
                'dimensions': '250x180x85 cm',
                'weight': 75.5,
                'is_featured': True
            },
            {
                'name': 'Solid Wood King Bed',
                'description': 'Elegant king size bed made from premium sheesham wood with built-in storage drawers.',
                'category': 'Bed',
                'price': 35000,
                'discount_price': 29999,
                'stock': 10,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/bed.webp',
                'material': 'Sheesham Wood',
                'color': 'Honey Brown',
                'dimensions': '200x180x120 cm',
                'weight': 95.0,
                'is_featured': True
            },
            {
                'name': '6-Seater Dining Table Set',
                'description': 'Beautiful teak wood dining table with 6 comfortable chairs. Perfect for family dinners.',
                'category': 'Dining Set',
                'price': 28000,
                'discount_price': 24999,
                'stock': 8,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/dining-table.webp',
                'material': 'Teak Wood',
                'color': 'Natural',
                'dimensions': '180x90x75 cm',
                'weight': 65.0,
                'is_featured': True
            },
            {
                'name': 'Ergonomic Office Chair',
                'description': 'Comfortable ergonomic chair with lumbar support. Ideal for long working hours.',
                'category': 'Chair',
                'price': 8999,
                'discount_price': 6999,
                'stock': 25,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/chair.webp',
                'material': 'Mesh & Steel',
                'color': 'Black',
                'dimensions': '60x60x120 cm',
                'weight': 15.0,
                'is_featured': False
            },
            {
                'name': 'Coffee Table',
                'description': 'Stylish glass-top coffee table with wooden base. Perfect for your living room.',
                'category': 'Table',
                'price': 5999,
                'discount_price': 4999,
                'stock': 20,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/table.webp',
                'material': 'Glass & Wood',
                'color': 'Walnut',
                'dimensions': '120x60x45 cm',
                'weight': 25.0,
                'is_featured': False
            },
            {
                'name': '3-Seater Recliner Sofa',
                'description': 'Luxurious recliner sofa with leather upholstery. Ultimate comfort guaranteed.',
                'category': 'Sofa',
                'price': 55000,
                'discount_price': 49999,
                'stock': 12,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp',
                'material': 'Genuine Leather',
                'color': 'Brown',
                'dimensions': '220x95x100 cm',
                'weight': 85.0,
                'is_featured': True
            },
            {
                'name': 'Queen Size Bed',
                'description': 'Compact queen size bed perfect for smaller bedrooms. Solid construction.',
                'category': 'Bed',
                'price': 25000,
                'discount_price': 21999,
                'stock': 15,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/bed.webp',
                'material': 'Engineered Wood',
                'color': 'Wenge',
                'dimensions': '180x150x110 cm',
                'weight': 70.0,
                'is_featured': False
            },
            {
                'name': 'Study Table with Drawer',
                'description': 'Compact study table with storage drawer. Perfect for students.',
                'category': 'Table',
                'price': 6999,
                'discount_price': 5499,
                'stock': 18,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/table.webp',
                'material': 'Engineered Wood',
                'color': 'White',
                'dimensions': '120x60x75 cm',
                'weight': 30.0,
                'is_featured': False
            },
            {
                'name': 'Wooden Wardrobe',
                'description': 'Spacious 3-door wardrobe with mirror. Ample storage for clothes.',
                'category': 'Wardrobe',
                'price': 32000,
                'discount_price': 27999,
                'stock': 10,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/wardrobe.webp',
                'material': 'Sheesham Wood',
                'color': 'Natural',
                'dimensions': '180x120x200 cm',
                'weight': 120.0,
                'is_featured': False
            },
            {
                'name': 'Accent Chair',
                'description': 'Stylish accent chair with velvet upholstery. Add elegance to any room.',
                'category': 'Chair',
                'price': 12999,
                'discount_price': 9999,
                'stock': 22,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/chair.webp',
                'material': 'Velvet & Wood',
                'color': 'Blue',
                'dimensions': '70x75x85 cm',
                'weight': 18.0,
                'is_featured': True
            },
            {
                'name': 'TV Unit',
                'description': 'Modern TV unit with storage compartments. Fits TVs up to 55 inches.',
                'category': 'Cabinet',
                'price': 14999,
                'discount_price': 12999,
                'stock': 14,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/cabinet.webp',
                'material': 'Engineered Wood',
                'color': 'Black',
                'dimensions': '150x40x50 cm',
                'weight': 45.0,
                'is_featured': False
            },
            {
                'name': 'Bookshelf',
                'description': '5-tier open bookshelf. Perfect for displaying books and decor items.',
                'category': 'Cabinet',
                'price': 7999,
                'discount_price': 6499,
                'stock': 16,
                'image_url': 'https://furniture-image.s3.eu-north-1.amazonaws.com/cabinet.webp',
                'material': 'Wood',
                'color': 'Oak',
                'dimensions': '80x30x180 cm',
                'weight': 35.0,
                'is_featured': False
            }
        ]
        
        # Check if products already exist
        existing_count = Product.query.count()
        if existing_count > 0:
            print(f"⚠️  Database already has {existing_count} products!")
            response = input("Do you want to add more products? (yes/no): ")
            if response.lower() != 'yes':
                return
        
        # Add products
        added_count = 0
        for product_data in products:
            product = Product(**product_data)
            db.session.add(product)
            added_count += 1
        
        try:
            db.session.commit()
            print(f"✅ Successfully added {added_count} products!")
            print(f"📊 Total products in database: {Product.query.count()}")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error adding products: {str(e)}")

if __name__ == '__main__':
    populate_products()
