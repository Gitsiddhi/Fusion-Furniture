"""
Add more placeholder products to the database
"""
from app import create_app
from models import db, Product

app = create_app('development')
with app.app_context():
    # Additional products
    new_products = [
        Product(
            name='Luxury Sectional Sofa',
            description='Premium U-shaped sectional sofa with plush cushioning. Perfect for large living spaces.',
            category='Sofa',
            price=65000,
            discount_price=57999,
            stock=8,
            material='Premium Leather',
            color='Cream',
            dimensions='300x200x90 cm',
            weight=110.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Sectional+Sofa'
        ),
        Product(
            name='Single Seater Recliner',
            description='Comfortable single seater recliner with footrest. Perfect for relaxation.',
            category='Chair',
            price=18999,
            discount_price=15999,
            stock=20,
            material='Faux Leather',
            color='Burgundy',
            dimensions='85x90x105 cm',
            weight=35.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Single+Recliner'
        ),
        Product(
            name='Bunk Bed',
            description='Space-saving bunk bed for kids. Strong metal frame with safety rails.',
            category='Bed',
            price=22000,
            discount_price=18999,
            stock=12,
            material='Metal & Wood',
            color='White & Blue',
            dimensions='200x90x165 cm',
            weight=55.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Bunk+Bed'
        ),
        Product(
            name='Bar Stool Set of 2',
            description='Modern bar stools with adjustable height. Perfect for kitchen island.',
            category='Chair',
            price=7999,
            discount_price=6499,
            stock=30,
            material='Metal & PU Leather',
            color='Black',
            dimensions='45x45x95 cm',
            weight=12.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Bar+Stools'
        ),
        Product(
            name='Console Table',
            description='Elegant console table with marble top. Great for entryway.',
            category='Table',
            price=9999,
            discount_price=8499,
            stock=15,
            material='Marble & Metal',
            color='White & Gold',
            dimensions='120x35x85 cm',
            weight=28.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Console+Table'
        ),
        Product(
            name='Computer Desk with Hutch',
            description='L-shaped computer desk with overhead hutch for storage.',
            category='Table',
            price=14999,
            discount_price=12499,
            stock=10,
            material='Engineered Wood',
            color='Espresso',
            dimensions='150x120x140 cm',
            weight=45.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Computer+Desk'
        ),
        Product(
            name='Shoe Rack Cabinet',
            description='Multi-tier shoe rack with cabinet. Holds up to 12 pairs.',
            category='Cabinet',
            price=5999,
            discount_price=4799,
            stock=25,
            material='Engineered Wood',
            color='Walnut',
            dimensions='90x30x110 cm',
            weight=22.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Shoe+Rack'
        ),
        Product(
            name='Dressing Table with Mirror',
            description='Elegant dressing table with large mirror and drawers.',
            category='Table',
            price=16999,
            discount_price=13999,
            stock=14,
            material='Sheesham Wood',
            color='Honey',
            dimensions='110x50x160 cm',
            weight=40.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Dressing+Table'
        ),
        Product(
            name='Kids Study Table and Chair',
            description='Colorful study table and chair set for children.',
            category='Table',
            price=8999,
            discount_price=7499,
            stock=18,
            material='Plastic & Metal',
            color='Multi-color',
            dimensions='90x60x75 cm',
            weight=18.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Kids+Study+Set'
        ),
        Product(
            name='Loveseat Sofa',
            description='Compact 2-seater loveseat perfect for small apartments.',
            category='Sofa',
            price=24999,
            discount_price=21999,
            stock=16,
            material='Fabric',
            color='Teal',
            dimensions='140x85x90 cm',
            weight=45.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Loveseat'
        ),
        Product(
            name='Ottoman Storage Box',
            description='Multi-purpose ottoman with hidden storage. Faux leather finish.',
            category='Chair',
            price=4999,
            discount_price=3999,
            stock=35,
            material='Faux Leather',
            color='Brown',
            dimensions='60x40x45 cm',
            weight=8.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Ottoman'
        ),
        Product(
            name='Sideboard Cabinet',
            description='Contemporary sideboard with glass doors. Perfect for dining room.',
            category='Cabinet',
            price=19999,
            discount_price=16999,
            stock=9,
            material='Wood & Glass',
            color='White',
            dimensions='140x40x85 cm',
            weight=50.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Sideboard'
        ),
        Product(
            name='Outdoor Patio Set',
            description='Weather-resistant patio furniture set. Includes table and 4 chairs.',
            category='Dining Set',
            price=32000,
            discount_price=27999,
            stock=7,
            material='Rattan & Metal',
            color='Brown',
            dimensions='120x120x75 cm',
            weight=55.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Patio+Set'
        ),
        Product(
            name='Folding Bed',
            description='Space-saving folding bed with mattress. Easy storage.',
            category='Bed',
            price=12999,
            discount_price=10999,
            stock=22,
            material='Metal & Foam',
            color='Gray',
            dimensions='190x90x40 cm',
            weight=25.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Folding+Bed'
        ),
        Product(
            name='Rocking Chair',
            description='Classic wooden rocking chair. Perfect for nursery or porch.',
            category='Chair',
            price=11999,
            discount_price=9999,
            stock=13,
            material='Solid Wood',
            color='Natural',
            dimensions='70x90x110 cm',
            weight=20.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Rocking+Chair'
        ),
        Product(
            name='Gaming Chair',
            description='Ergonomic gaming chair with RGB lighting. Adjustable armrests.',
            category='Chair',
            price=15999,
            discount_price=12999,
            stock=18,
            material='PU Leather & Metal',
            color='Black & Red',
            dimensions='70x70x130 cm',
            weight=22.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Gaming+Chair'
        ),
        Product(
            name='Wall Mounted Shelf',
            description='Floating wall shelf set of 3. Modern minimalist design.',
            category='Cabinet',
            price=2999,
            discount_price=2499,
            stock=40,
            material='MDF',
            color='White',
            dimensions='80x20x15 cm',
            weight=5.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Wall+Shelf'
        ),
        Product(
            name='Nightstand Set of 2',
            description='Matching nightstands with drawer and shelf. Perfect bedside tables.',
            category='Cabinet',
            price=8999,
            discount_price=7499,
            stock=20,
            material='Engineered Wood',
            color='Gray',
            dimensions='45x40x55 cm',
            weight=15.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Nightstands'
        ),
        Product(
            name='Corner Desk',
            description='Space-efficient corner desk. Ideal for home office.',
            category='Table',
            price=10999,
            discount_price=8999,
            stock=11,
            material='Wood',
            color='Oak',
            dimensions='120x120x75 cm',
            weight=32.0,
            is_featured=False,
            image_url='https://via.placeholder.com/400x300?text=Corner+Desk'
        ),
        Product(
            name='Chaise Lounge',
            description='Luxury chaise lounge with tufted upholstery. Ultimate comfort.',
            category='Sofa',
            price=38000,
            discount_price=32999,
            stock=6,
            material='Velvet',
            color='Navy Blue',
            dimensions='160x70x85 cm',
            weight=42.0,
            is_featured=True,
            image_url='https://via.placeholder.com/400x300?text=Chaise+Lounge'
        )
    ]
    
    current_count = Product.query.count()
    print(f"Current products in database: {current_count}")
    
    for product in new_products:
        db.session.add(product)
    
    try:
        db.session.commit()
        print(f"✅ Successfully added {len(new_products)} more products!")
        print(f"📊 Total products in database: {Product.query.count()}")
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error: {str(e)}")
