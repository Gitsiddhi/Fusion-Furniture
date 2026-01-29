from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import Cart, Order, OrderItem, Product, db
import razorpay
from datetime import datetime
import hmac
import hashlib

payment_bp = Blueprint('payment', __name__)


@payment_bp.route('/checkout')
@login_required
def checkout():
    """Checkout page"""
    cart_items = Cart.get_by_user(current_user.id)
    
    if not cart_items:
        flash('Your cart is empty', 'info')
        return redirect(url_for('cart.view_cart'))
    
    # Calculate totals
    subtotal = sum(item.subtotal for item in cart_items)
    shipping = 500  # Flat shipping rate
    total = subtotal + shipping
    
    return render_template('checkout.html',
                         cart_items=cart_items,
                         subtotal=subtotal,
                         shipping=shipping,
                         total=total,
                         user=current_user)


@payment_bp.route('/create-order', methods=['POST'])
@login_required
def create_order():
    """Create Razorpay order and database order record"""
    cart_items = Cart.get_by_user(current_user.id)
    
    if not cart_items:
        return jsonify({'error': 'Cart is empty'}), 400
    
    # Get shipping information
    shipping_name = request.form.get('shipping_name')
    shipping_email = request.form.get('shipping_email')
    shipping_phone = request.form.get('shipping_phone')
    shipping_address = request.form.get('shipping_address')
    shipping_city = request.form.get('shipping_city')
    shipping_state = request.form.get('shipping_state')
    shipping_pincode = request.form.get('shipping_pincode')
    
    # Validate shipping info
    if not all([shipping_name, shipping_email, shipping_phone, shipping_address, 
                shipping_city, shipping_state, shipping_pincode]):
        return jsonify({'error': 'All shipping fields are required'}), 400
    
    # Calculate total
    subtotal = sum(item.subtotal for item in cart_items)
    shipping_cost = 500
    total_amount = subtotal + shipping_cost
    
    # Generate unique order number
    order_number = f"FF{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    try:
        # Initialize Razorpay client
        from flask import current_app
        client = razorpay.Client(
            auth=(current_app.config['RAZORPAY_KEY_ID'], 
                  current_app.config['RAZORPAY_KEY_SECRET'])
        )
        
        # Create Razorpay order
        razorpay_order = client.order.create({
            'amount': int(total_amount * 100),  # Amount in paise
            'currency': 'INR',
            'receipt': order_number,
            'notes': {
                'order_number': order_number,
                'user_id': current_user.id
            }
        })
        
        # Create order in database
        new_order = Order(
            order_number=order_number,
            user_id=current_user.id,
            shipping_name=shipping_name,
            shipping_email=shipping_email,
            shipping_phone=shipping_phone,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_pincode=shipping_pincode,
            total_amount=total_amount,
            razorpay_order_id=razorpay_order['id'],
            payment_status='pending',
            status='pending'
        )
        
        new_order.save()  # Save to DynamoDB
        
        # Create order items
        for cart_item in cart_items:
            order_item = OrderItem(
                order_id=new_order.id,
                product_id=cart_item.product_id,
                product_name=cart_item.product.name,
                product_price=cart_item.product.final_price,
                quantity=cart_item.quantity,
                subtotal=cart_item.subtotal
            )
            order_item.save()  # Save to DynamoDB
        
        # Return order details for Razorpay
        return jsonify({
            'order_id': razorpay_order['id'],
            'amount': razorpay_order['amount'],
            'currency': razorpay_order['currency'],
            'key_id': current_app.config['RAZORPAY_KEY_ID'],
            'name': 'Furnish Fusion',
            'description': f'Order #{order_number}',
            'prefill': {
                'name': shipping_name,
                'email': shipping_email,
                'contact': shipping_phone
            },
            'db_order_id': new_order.id
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@payment_bp.route('/create-cod-order', methods=['POST'])
@login_required
def create_cod_order():
    """Create Cash on Delivery order"""
    cart_items = Cart.get_by_user(current_user.id)
    
    if not cart_items:
        return jsonify({'error': 'Cart is empty'}), 400
    
    # Get shipping information
    shipping_name = request.form.get('shipping_name')
    shipping_email = request.form.get('shipping_email')
    shipping_phone = request.form.get('shipping_phone')
    shipping_address = request.form.get('shipping_address')
    shipping_city = request.form.get('shipping_city')
    shipping_state = request.form.get('shipping_state')
    shipping_pincode = request.form.get('shipping_pincode')
    
    # Validate shipping info
    if not all([shipping_name, shipping_email, shipping_phone, shipping_address, 
                shipping_city, shipping_state, shipping_pincode]):
        return jsonify({'error': 'All shipping fields are required'}), 400
    
    # Calculate total
    subtotal = sum(item.subtotal for item in cart_items)
    shipping_cost = 500
    total_amount = subtotal + shipping_cost
    
    # Generate unique order number
    order_number = f"FF{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    try:
        # Create order in database with COD payment method
        new_order = Order(
            order_number=order_number,
            user_id=current_user.id,
            shipping_name=shipping_name,
            shipping_email=shipping_email,
            shipping_phone=shipping_phone,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_pincode=shipping_pincode,
            total_amount=total_amount,
            payment_method='cod',
            payment_status='pending',
            status='confirmed'
        )
        
        new_order.save()
        
        # Create order items
        for cart_item in cart_items:
            order_item = OrderItem(
                order_id=new_order.id,
                product_id=cart_item.product_id,
                product_name=cart_item.product.name,
                product_price=cart_item.product.final_price,
                quantity=cart_item.quantity,
                subtotal=cart_item.subtotal
            )
            order_item.save()
        
        # Update product stock
        for cart_item in cart_items:
            product = Product.get_by_id(cart_item.product_id)
            if product:
                product.stock -= cart_item.quantity
                product.save()
        
        # Clear user's cart
        Cart.clear_user_cart(current_user.id)
        
        return jsonify({
            'success': True,
            'order_id': new_order.id,
            'order_number': new_order.order_number
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@payment_bp.route('/verify-payment', methods=['POST'])
@login_required
def verify_payment():
    """Verify Razorpay payment signature"""
    data = request.get_json()
    
    razorpay_order_id = data.get('razorpay_order_id')
    razorpay_payment_id = data.get('razorpay_payment_id')
    razorpay_signature = data.get('razorpay_signature')
    
    try:
        from flask import current_app
        
        # Verify signature
        generated_signature = hmac.new(
            current_app.config['RAZORPAY_KEY_SECRET'].encode(),
            f"{razorpay_order_id}|{razorpay_payment_id}".encode(),
            hashlib.sha256
        ).hexdigest()
        
        if generated_signature == razorpay_signature:
            # Payment successful - update order
            order = Order.get_by_razorpay_order_id(razorpay_order_id)
            
            if order:
                order.payment_status = 'completed'
                order.razorpay_payment_id = razorpay_payment_id
                order.razorpay_signature = razorpay_signature
                order.status = 'processing'
                order.save()
                
                # Update product stock
                for order_item in order.order_items:
                    product = Product.get_by_id(order_item.product_id)
                    if product:
                        product.stock -= order_item.quantity
                        product.save()
                
                # Clear user's cart
                Cart.clear_user_cart(current_user.id)
                
                return jsonify({
                    'success': True,
                    'order_id': order.id,
                    'order_number': order.order_number
                })
            else:
                return jsonify({'error': 'Order not found'}), 404
        else:
            return jsonify({'error': 'Invalid signature'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@payment_bp.route('/payment-success/<order_id>')
@login_required
def payment_success(order_id):
    """Payment success page"""
    order = Order.get_by_id(order_id)
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('main.index'))
    
    # Verify order belongs to current user
    if order.user_id != current_user.id:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('main.index'))
    
    return render_template('payment_success.html', order=order)


@payment_bp.route('/payment-failed')
@login_required
def payment_failed():
    """Payment failed page"""
    return render_template('payment_failed.html')


@payment_bp.route('/orders')
@login_required
def my_orders():
    """User's order history"""
    page = request.args.get('page', 1, type=int)
    all_orders = Order.get_by_user(current_user.id)
    
    # Manual pagination
    per_page = 10
    total = len(all_orders)
    start = (page - 1) * per_page
    end = start + per_page
    orders = all_orders[start:end]
    
    class Pagination:
        def __init__(self, page, per_page, total, items):
            self.page = page
            self.per_page = per_page
            self.total = total
            self.items = items
            self.pages = (total + per_page - 1) // per_page
            self.has_prev = page > 1
            self.has_next = page < self.pages
    
    pagination = Pagination(page, per_page, total, orders)
    
    return render_template('my_orders.html', orders=pagination)


@payment_bp.route('/orders/<order_id>')
@login_required
def order_detail(order_id):
    """Order detail page"""
    order = Order.get_by_id(order_id)
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('payment.my_orders'))
    
    # Verify order belongs to current user
    if order.user_id != current_user.id:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('payment.my_orders'))
    
    return render_template('order_detail.html', order=order)
