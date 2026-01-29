from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()


class User(UserMixin, db.Model):
    """User model for customer accounts"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    address = db.Column(db.Text)
    city = db.Column(db.String(50))
    state = db.Column(db.String(50))
    pincode = db.Column(db.String(10))
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    cart_items = db.relationship('Cart', backref='user', lazy=True, cascade='all, delete-orphan')
    orders = db.relationship('Order', backref='user', lazy=True)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Product(db.Model):
    """Product model for furniture items"""
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50), nullable=False)  # Sofa, Bed, Table, Chair, etc.
    price = db.Column(db.Float, nullable=False)
    discount_price = db.Column(db.Float)
    stock = db.Column(db.Integer, default=0)
    image_url = db.Column(db.String(500))  # S3 URL
    material = db.Column(db.String(100))
    color = db.Column(db.String(50))
    dimensions = db.Column(db.String(100))  # e.g., "180x90x75 cm"
    weight = db.Column(db.Float)  # in kg
    is_featured = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    cart_items = db.relationship('Cart', backref='product', lazy=True)
    order_items = db.relationship('OrderItem', backref='product', lazy=True)
    
    @property
    def final_price(self):
        """Return discount price if available, otherwise regular price"""
        return self.discount_price if self.discount_price else self.price
    
    @staticmethod
    def get_all():
        """Get all products"""
        return Product.query.all()
    
    @staticmethod
    def get_by_id(product_id):
        """Get product by ID"""
        return Product.query.get(product_id)
    
    @staticmethod
    def get_featured():
        """Get featured products"""
        return Product.query.filter_by(is_featured=True, is_active=True).all()
    
    @staticmethod
    def get_by_category(category):
        """Get products by category"""
        return Product.query.filter_by(category=category, is_active=True).all()
    
    def save(self):
        """Save product to database"""
        db.session.add(self)
        db.session.commit()
    
    def delete(self):
        """Delete product from database"""
        db.session.delete(self)
        db.session.commit()
    
    def __repr__(self):
        return f'<Product {self.name}>'


class Cart(db.Model):
    """Shopping cart model"""
    __tablename__ = 'cart'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    quantity = db.Column(db.Integer, default=1, nullable=False)
    added_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    @property
    def subtotal(self):
        """Calculate subtotal for this cart item"""
        return self.product.final_price * self.quantity
    
    @staticmethod
    def get_by_user(user_id):
        """Get all cart items for a user"""
        return Cart.query.filter_by(user_id=user_id).all()
    
    @staticmethod
    def clear_cart(user_id):
        """Clear all cart items for a user"""
        Cart.query.filter_by(user_id=user_id).delete()
        db.session.commit()
    
    def __repr__(self):
        return f'<Cart User:{self.user_id} Product:{self.product_id}>'


class Order(db.Model):
    """Order model"""
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(50), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Shipping Information
    shipping_name = db.Column(db.String(100), nullable=False)
    shipping_email = db.Column(db.String(120), nullable=False)
    shipping_phone = db.Column(db.String(15), nullable=False)
    shipping_address = db.Column(db.Text, nullable=False)
    shipping_city = db.Column(db.String(50), nullable=False)
    shipping_state = db.Column(db.String(50), nullable=False)
    shipping_pincode = db.Column(db.String(10), nullable=False)
    
    # Order Details
    total_amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), default='razorpay')
    payment_status = db.Column(db.String(20), default='pending')  # pending, completed, failed
    razorpay_order_id = db.Column(db.String(100))
    razorpay_payment_id = db.Column(db.String(100))
    razorpay_signature = db.Column(db.String(200))
    
    # Order Status
    status = db.Column(db.String(20), default='pending')  # pending, processing, shipped, delivered, cancelled
    notes = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    order_items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    @staticmethod
    def get_by_user(user_id):
        """Get all orders for a user"""
        return Order.query.filter_by(user_id=user_id).order_by(Order.created_at.desc()).all()
    
    @staticmethod
    def get_by_order_number(order_number):
        """Get order by order number"""
        return Order.query.filter_by(order_number=order_number).first()
    
    @staticmethod
    def get_all():
        """Get all orders"""
        return Order.query.order_by(Order.created_at.desc()).all()
    
    @staticmethod
    def get_by_id(order_id):
        """Get order by ID"""
        return Order.query.get(order_id)
    
    def save(self):
        """Save order to database"""
        db.session.add(self)
        db.session.commit()
    
    def delete(self):
        """Delete order from database"""
        db.session.delete(self)
        db.session.commit()
    
    def __repr__(self):
        return f'<Order {self.order_number}>'


class OrderItem(db.Model):
    """Order items model - products in an order"""
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    product_name = db.Column(db.String(200), nullable=False)  # Store name in case product is deleted
    product_price = db.Column(db.Float, nullable=False)  # Store price at time of order
    quantity = db.Column(db.Integer, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)
    
    def __repr__(self):
        return f'<OrderItem Order:{self.order_id} Product:{self.product_name}>'
