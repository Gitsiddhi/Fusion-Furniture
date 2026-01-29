from flask import Blueprint, render_template, request
from models import Product, db

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Home page with featured products"""
    featured_products = Product.query.filter_by(is_featured=True, is_active=True).limit(8).all()
    latest_products = Product.query.filter_by(is_active=True).order_by(Product.created_at.desc()).limit(8).all()
    
    return render_template('index.html', 
                         featured_products=featured_products,
                         latest_products=latest_products)


@main_bp.route('/products')
def products():
    """Product listing page with filters"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category')
    search = request.args.get('search')
    sort_by = request.args.get('sort', 'newest')
    per_page = 12
    
    # Build query with filters
    query = Product.query.filter_by(is_active=True)
    
    if search:
        query = query.filter(
            db.or_(
                Product.name.ilike(f'%{search}%'),
                Product.description.ilike(f'%{search}%')
            )
        )
    
    if category:
        query = query.filter_by(category=category)
    
    # Apply sorting
    if sort_by == 'price_low':
        query = query.order_by(Product.price.asc())
    elif sort_by == 'price_high':
        query = query.order_by(Product.price.desc())
    elif sort_by == 'name':
        query = query.order_by(Product.name.asc())
    else:  # newest
        query = query.order_by(Product.created_at.desc())
    
    # Paginate results
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    products = pagination.items
    
    # Get all categories for filter
    categories = db.session.query(Product.category).filter_by(is_active=True).distinct().order_by(Product.category).all()
    categories = [c[0] for c in categories]
    

    
    return render_template('products.html',
                         products=products,
                         pagination=pagination,
                         categories=categories,
                         current_category=category,
                         search_query=search,
                         sort_by=sort_by)


@main_bp.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    product = Product.query.get_or_404(product_id)
    
    # Get related products (same category)
    related_products = Product.query.filter(
        Product.category == product.category,
        Product.is_active == True,
        Product.id != product.id
    ).limit(4).all()
    
    return render_template('product_detail.html',
                         product=product,
                         related_products=related_products)


@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@main_bp.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')
