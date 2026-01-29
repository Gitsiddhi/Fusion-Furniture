from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import Product, Order, OrderItem, db
from werkzeug.utils import secure_filename
import boto3
import os
from functools import wraps

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Access denied. Admin privileges required.', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    """Admin dashboard"""
    all_products = Product.get_all()
    total_products = len(all_products)
    
    all_orders = Order.get_all()
    total_orders = len(all_orders)
    
    pending_orders = sum(1 for order in all_orders if order.status == 'pending')
    
    total_revenue = sum(order.total_amount for order in all_orders if order.payment_status == 'completed')
    
    # Get 10 most recent orders
    recent_orders = sorted(all_orders, key=lambda x: x.created_at, reverse=True)[:10]
    
    return render_template('admin/dashboard.html',
                         total_products=total_products,
                         total_orders=total_orders,
                         pending_orders=pending_orders,
                         total_revenue=total_revenue,
                         recent_orders=recent_orders)


@admin_bp.route('/products')
@login_required
@admin_required
def products():
    """List all products"""
    page = request.args.get('page', 1, type=int)
    all_products = Product.get_all()
    
    # Sort by created_at descending
    all_products = sorted(all_products, key=lambda x: x.created_at, reverse=True)
    
    # Manual pagination
    per_page = 20
    total = len(all_products)
    start = (page - 1) * per_page
    end = start + per_page
    product_items = all_products[start:end]
    
    class Pagination:
        def __init__(self, page, per_page, total, items):
            self.page = page
            self.per_page = per_page
            self.total = total
            self.items = items
            self.pages = (total + per_page - 1) // per_page
            self.has_prev = page > 1
            self.has_next = page < self.pages
    
    pagination = Pagination(page, per_page, total, product_items)
    return render_template('admin/products.html', products=pagination)


@admin_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_product():
    """Add new product"""
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        category = request.form.get('category')
        price = float(request.form.get('price'))
        discount_price = request.form.get('discount_price')
        stock = int(request.form.get('stock'))
        material = request.form.get('material')
        color = request.form.get('color')
        dimensions = request.form.get('dimensions')
        weight = request.form.get('weight')
        is_featured = request.form.get('is_featured') == 'on'
        
        # Handle image upload to S3
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                image_url = upload_to_s3(file)
        
        new_product = Product(
            name=name,
            description=description,
            category=category,
            price=price,
            discount_price=float(discount_price) if discount_price else None,
            stock=stock,
            image_url=image_url,
            material=material,
            color=color,
            dimensions=dimensions,
            weight=float(weight) if weight else None,
            is_featured=is_featured
        )
        
        try:
            new_product.save()
            flash('Product added successfully!', 'success')
            return redirect(url_for('admin.products'))
        except Exception as e:
            flash(f'Error adding product: {str(e)}', 'danger')
    
    return render_template('admin/add_product.html')


@admin_bp.route('/products/edit/<product_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    """Edit existing product"""
    product = Product.get_by_id(product_id)
    
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('admin.products'))
    
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.description = request.form.get('description')
        product.category = request.form.get('category')
        product.price = float(request.form.get('price'))
        discount_price = request.form.get('discount_price')
        product.discount_price = float(discount_price) if discount_price else None
        product.stock = int(request.form.get('stock'))
        product.material = request.form.get('material')
        product.color = request.form.get('color')
        product.dimensions = request.form.get('dimensions')
        weight = request.form.get('weight')
        product.weight = float(weight) if weight else None
        product.is_featured = request.form.get('is_featured') == 'on'
        product.is_active = request.form.get('is_active') == 'on'
        
        # Handle new image upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                image_url = upload_to_s3(file)
                if image_url:
                    product.image_url = image_url
        
        try:
            product.save()
            flash('Product updated successfully!', 'success')
            return redirect(url_for('admin.products'))
        except Exception as e:
            flash(f'Error updating product: {str(e)}', 'danger')
    
    return render_template('admin/edit_product.html', product=product)


@admin_bp.route('/products/delete/<product_id>', methods=['POST'])
@login_required
@admin_required
def delete_product(product_id):
    """Delete product"""
    product = Product.get_by_id(product_id)
    
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('admin.products'))
    
    try:
        product.delete()
        flash('Product deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting product: {str(e)}', 'danger')
    
    return redirect(url_for('admin.products'))


@admin_bp.route('/orders')
@login_required
@admin_required
def orders():
    """List all orders"""
    page = request.args.get('page', 1, type=int)
    status = request.args.get('status')
    
    all_orders = Order.get_all()
    
    # Filter by status if provided
    if status:
        all_orders = [order for order in all_orders if order.status == status]
    
    # Sort by created_at descending
    all_orders = sorted(all_orders, key=lambda x: x.created_at, reverse=True)
    
    # Manual pagination
    per_page = 20
    total = len(all_orders)
    start = (page - 1) * per_page
    end = start + per_page
    order_items = all_orders[start:end]
    
    class Pagination:
        def __init__(self, page, per_page, total, items):
            self.page = page
            self.per_page = per_page
            self.total = total
            self.items = items
            self.pages = (total + per_page - 1) // per_page
            self.has_prev = page > 1
            self.has_next = page < self.pages
    
    pagination = Pagination(page, per_page, total, order_items)
    return render_template('admin/orders.html', orders=pagination, current_status=status)


@admin_bp.route('/orders/<order_id>')
@login_required
@admin_required
def order_detail(order_id):
    """View order details"""
    order = Order.get_by_id(order_id)
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('admin.orders'))
    
    return render_template('admin/order_detail.html', order=order)


@admin_bp.route('/orders/<order_id>/update-status', methods=['POST'])
@login_required
@admin_required
def update_order_status(order_id):
    """Update order status"""
    order = Order.get_by_id(order_id)
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('admin.orders'))
    
    new_status = request.form.get('status')
    notes = request.form.get('notes')
    
    order.status = new_status
    if notes:
        order.notes = notes
    
    try:
        order.save()
        flash('Order status updated successfully!', 'success')
    except Exception as e:
        flash(f'Error updating order: {str(e)}', 'danger')
    
    return redirect(url_for('admin.order_detail', order_id=order_id))


def upload_to_s3(file):
    """Upload file to AWS S3 and return URL"""
    try:
        from flask import current_app
        
        # Get AWS credentials from config
        s3_client = boto3.client(
            's3',
            aws_access_key_id=current_app.config['AWS_ACCESS_KEY_ID'],
            aws_secret_access_key=current_app.config['AWS_SECRET_ACCESS_KEY'],
            region_name=current_app.config['AWS_REGION']
        )
        
        bucket_name = current_app.config['AWS_S3_BUCKET']
        filename = secure_filename(file.filename)
        
        # Generate unique filename
        import uuid
        unique_filename = f"{uuid.uuid4()}_{filename}"
        
        # Upload to S3
        s3_client.upload_fileobj(
            file,
            bucket_name,
            unique_filename,
            ExtraArgs={'ContentType': file.content_type, 'ACL': 'public-read'}
        )
        
        # Return S3 URL
        return f"https://{bucket_name}.s3.{current_app.config['AWS_REGION']}.amazonaws.com/{unique_filename}"
    except Exception as e:
        print(f"Error uploading to S3: {str(e)}")
        return None
