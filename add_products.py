"""
Quick script to add placeholder products
"""
from app import create_app
from models import db, Product

app = create_app('development')
with app.app_context():
    # Check existing products
    existing = Product.query.count()
    print(f"Current products in database: {existing}")
    
    if existing > 0:
        print("Products already exist. Skipping...")
    else:
        # Sample products
        products = [
            Product(
                name='Modern L-Shape Sofa',
                description='Luxurious 5-seater L-shape sofa with premium fabric upholstery.',
                category='Sofa',
                price=45000,
                discount_price=39999,
                stock=15,
                material='Premium Fabric',
                color='Gray',
                dimensions='250x180x85 cm',
                weight=75.5,
                is_featured=True,
                image_url='https://via.placeholder.com/400x300?text=L-Shape+Sofa'
            ),
            Product(
                name='Solid Wood King Bed',
                description='Elegant king size bed made from premium sheesham wood.',
                category='Bed',
                price=35000,
                discount_price=29999,
                stock=10,
                material='Sheesham Wood',
                color='Honey Brown',
                dimensions='200x180x120 cm',
                weight=95.0,
                is_featured=True,
                image_url='https://via.placeholder.com/400x300?text=King+Bed'
            ),
            Product(
                name='6-Seater Dining Table Set',
                description='Beautiful teak wood dining table with 6 comfortable chairs.',
                category='Dining Set',
                price=28000,
                discount_price=24999,
                stock=8,
                material='Teak Wood',
                color='Natural',
                dimensions='180x90x75 cm',
                weight=65.0,
                is_featured=True,
                image_url='https://via.placeholder.com/400x300?text=Dining+Set'
            ),
            Product(
                name='Ergonomic Office Chair',
                description='Comfortable ergonomic chair with lumbar support.',
                category='Chair',
                price=8999,
                discount_price=6999,
                stock=25,
                material='Mesh & Steel',
                color='Black',
                dimensions='60x60x120 cm',
                weight=15.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Office+Chair'
            ),
            Product(
                name='Coffee Table',
                description='Stylish glass-top coffee table with wooden base.',
                category='Table',
                price=5999,
                discount_price=4999,
                stock=20,
                material='Glass & Wood',
                color='Walnut',
                dimensions='120x60x45 cm',
                weight=25.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Coffee+Table'
            ),
            Product(
                name='3-Seater Recliner Sofa',
                description='Luxurious recliner sofa with leather upholstery.',
                category='Sofa',
                price=55000,
                discount_price=49999,
                stock=12,
                material='Genuine Leather',
                color='Brown',
                dimensions='220x95x100 cm',
                weight=85.0,
                is_featured=True,
                image_url='https://via.placeholder.com/400x300?text=Recliner+Sofa'
            ),
            Product(
                name='Queen Size Bed',
                description='Compact queen size bed perfect for smaller bedrooms.',
                category='Bed',
                price=25000,
                discount_price=21999,
                stock=15,
                material='Engineered Wood',
                color='Wenge',
                dimensions='180x150x110 cm',
                weight=70.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Queen+Bed'
            ),
            Product(
                name='Study Table with Drawer',
                description='Compact study table with storage drawer.',
                category='Table',
                price=6999,
                discount_price=5499,
                stock=18,
                material='Engineered Wood',
                color='White',
                dimensions='120x60x75 cm',
                weight=30.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Study+Table'
            ),
            Product(
                name='Wooden Wardrobe',
                description='Spacious 3-door wardrobe with mirror.',
                category='Wardrobe',
                price=32000,
                discount_price=27999,
                stock=10,
                material='Sheesham Wood',
                color='Natural',
                dimensions='180x120x200 cm',
                weight=120.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Wardrobe'
            ),
            Product(
                name='Accent Chair',
                description='Stylish accent chair with velvet upholstery.',
                category='Chair',
                price=12999,
                discount_price=9999,
                stock=22,
                material='Velvet & Wood',
                color='Blue',
                dimensions='70x75x85 cm',
                weight=18.0,
                is_featured=True,
                image_url='https://via.placeholder.com/400x300?text=Accent+Chair'
            ),
            Product(
                name='TV Unit',
                description='Modern TV unit with storage compartments.',
                category='Cabinet',
                price=14999,
                discount_price=12999,
                stock=14,
                material='Engineered Wood',
                color='Black',
                dimensions='150x40x50 cm',
                weight=45.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=TV+Unit'
            ),
            Product(
                name='Bookshelf',
                description='5-tier open bookshelf. Perfect for displaying books.',
                category='Cabinet',
                price=7999,
                discount_price=6499,
                stock=16,
                material='Wood',
                color='Oak',
                dimensions='80x30x180 cm',
                weight=35.0,
                is_featured=False,
                image_url='https://via.placeholder.com/400x300?text=Bookshelf'
            )
        ]
        
        for product in products:
            db.session.add(product)
        
        db.session.commit()
        print(f"✅ Successfully added {len(products)} products!")
        print(f"Total products: {Product.query.count()}")
