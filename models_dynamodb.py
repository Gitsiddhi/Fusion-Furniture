"""
DynamoDB Models and Database Interface
This replaces SQLAlchemy with boto3 DynamoDB
"""
import boto3
from boto3.dynamodb.conditions import Key, Attr
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from decimal import Decimal
import uuid

def get_dynamodb_resource():
    """Get DynamoDB resource with credentials from config"""
    from config import DevelopmentConfig
    conf = DevelopmentConfig()
    return boto3.resource(
        'dynamodb',
        region_name=conf.AWS_REGION,
        aws_access_key_id=conf.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=conf.AWS_SECRET_ACCESS_KEY
    )

def get_dynamodb_client():
    """Get DynamoDB client with credentials from config"""
    from config import DevelopmentConfig
    conf = DevelopmentConfig()
    return boto3.client(
        'dynamodb',
        region_name=conf.AWS_REGION,
        aws_access_key_id=conf.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=conf.AWS_SECRET_ACCESS_KEY
    )

# DynamoDB client - lazy loading
_dynamodb = None

def get_dynamodb():
    """Get or create DynamoDB resource (lazy loading)"""
    global _dynamodb
    if _dynamodb is None:
        _dynamodb = get_dynamodb_resource()
    return _dynamodb

# Table names
USERS_TABLE = 'FurnishFusion_Users'
PRODUCTS_TABLE = 'FurnishFusion_Products'
CART_TABLE = 'FurnishFusion_Cart'
ORDERS_TABLE = 'FurnishFusion_Orders'
ORDER_ITEMS_TABLE = 'FurnishFusion_OrderItems'


def init_dynamodb_tables():
    """Create DynamoDB tables if they don't exist"""
    dynamodb_client = get_dynamodb_client()
    
    tables = [
        {
            'TableName': USERS_TABLE,
            'KeySchema': [{'AttributeName': 'id', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [
                {'AttributeName': 'id', 'AttributeType': 'S'},
                {'AttributeName': 'username', 'AttributeType': 'S'},
                {'AttributeName': 'email', 'AttributeType': 'S'}
            ],
            'GlobalSecondaryIndexes': [
                {
                    'IndexName': 'username-index',
                    'KeySchema': [{'AttributeName': 'username', 'KeyType': 'HASH'}],
                    'Projection': {'ProjectionType': 'ALL'},
                    'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
                },
                {
                    'IndexName': 'email-index',
                    'KeySchema': [{'AttributeName': 'email', 'KeyType': 'HASH'}],
                    'Projection': {'ProjectionType': 'ALL'},
                    'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
                }
            ],
            'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        },
        {
            'TableName': PRODUCTS_TABLE,
            'KeySchema': [{'AttributeName': 'id', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [
                {'AttributeName': 'id', 'AttributeType': 'S'},
                {'AttributeName': 'category', 'AttributeType': 'S'},
                {'AttributeName': 'created_at', 'AttributeType': 'S'}
            ],
            'GlobalSecondaryIndexes': [
                {
                    'IndexName': 'category-index',
                    'KeySchema': [
                        {'AttributeName': 'category', 'KeyType': 'HASH'},
                        {'AttributeName': 'created_at', 'KeyType': 'RANGE'}
                    ],
                    'Projection': {'ProjectionType': 'ALL'},
                    'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
                }
            ],
            'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        },
        {
            'TableName': CART_TABLE,
            'KeySchema': [
                {'AttributeName': 'user_id', 'KeyType': 'HASH'},
                {'AttributeName': 'product_id', 'KeyType': 'RANGE'}
            ],
            'AttributeDefinitions': [
                {'AttributeName': 'user_id', 'AttributeType': 'S'},
                {'AttributeName': 'product_id', 'AttributeType': 'S'}
            ],
            'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        },
        {
            'TableName': ORDERS_TABLE,
            'KeySchema': [{'AttributeName': 'id', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [
                {'AttributeName': 'id', 'AttributeType': 'S'},
                {'AttributeName': 'user_id', 'AttributeType': 'S'},
                {'AttributeName': 'created_at', 'AttributeType': 'S'}
            ],
            'GlobalSecondaryIndexes': [
                {
                    'IndexName': 'user-orders-index',
                    'KeySchema': [
                        {'AttributeName': 'user_id', 'KeyType': 'HASH'},
                        {'AttributeName': 'created_at', 'KeyType': 'RANGE'}
                    ],
                    'Projection': {'ProjectionType': 'ALL'},
                    'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
                }
            ],
            'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        },
        {
            'TableName': ORDER_ITEMS_TABLE,
            'KeySchema': [
                {'AttributeName': 'order_id', 'KeyType': 'HASH'},
                {'AttributeName': 'product_id', 'KeyType': 'RANGE'}
            ],
            'AttributeDefinitions': [
                {'AttributeName': 'order_id', 'AttributeType': 'S'},
                {'AttributeName': 'product_id', 'AttributeType': 'S'}
            ],
            'ProvisionedThroughput': {'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        }
    ]
    
    existing_tables = dynamodb_client.list_tables()['TableNames']
    
    for table_config in tables:
        table_name = table_config['TableName']
        if table_name not in existing_tables:
            try:
                dynamodb_client.create_table(**table_config)
                print(f"✓ Created table: {table_name}")
            except Exception as e:
                print(f"✗ Error creating {table_name}: {e}")


# Helper function to convert float to Decimal for DynamoDB
def to_decimal(value):
    if value is None:
        return None
    return Decimal(str(value))


# Helper function to convert Decimal to float
def to_float(value):
    if value is None:
        return None
    return float(value)


class User:
    """User model for DynamoDB"""
    
    def __init__(self, id=None, username=None, email=None, password_hash=None, 
                 full_name=None, phone=None, address=None, city=None, state=None, 
                 pincode=None, is_admin=False, created_at=None):
        self.id = id or str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.full_name = full_name
        self.phone = phone
        self.address = address
        self.city = city
        self.state = state
        self.pincode = pincode
        self.is_admin = is_admin
        self.created_at = created_at or datetime.utcnow().isoformat()
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)
    
    def save(self):
        """Save user to DynamoDB"""
        table = get_dynamodb().Table(USERS_TABLE)
        table.put_item(Item={
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'password_hash': self.password_hash,
            'full_name': self.full_name or '',
            'phone': self.phone or '',
            'address': self.address or '',
            'city': self.city or '',
            'state': self.state or '',
            'pincode': self.pincode or '',
            'is_admin': self.is_admin,
            'created_at': self.created_at
        })
    
    @staticmethod
    def get_by_id(user_id):
        """Get user by ID"""
        table = get_dynamodb().Table(USERS_TABLE)
        response = table.get_item(Key={'id': user_id})
        if 'Item' in response:
            return User.from_dict(response['Item'])
        return None
    
    @staticmethod
    def get_by_username(username):
        """Get user by username"""
        table = get_dynamodb().Table(USERS_TABLE)
        response = table.query(
            IndexName='username-index',
            KeyConditionExpression=Key('username').eq(username)
        )
        if response['Items']:
            return User.from_dict(response['Items'][0])
        return None
    
    @staticmethod
    def get_by_email(email):
        """Get user by email"""
        table = get_dynamodb().Table(USERS_TABLE)
        response = table.query(
            IndexName='email-index',
            KeyConditionExpression=Key('email').eq(email)
        )
        if response['Items']:
            return User.from_dict(response['Items'][0])
        return None
    
    @staticmethod
    def from_dict(data):
        """Create User object from dictionary"""
        return User(
            id=data.get('id'),
            username=data.get('username'),
            email=data.get('email'),
            password_hash=data.get('password_hash'),
            full_name=data.get('full_name'),
            phone=data.get('phone'),
            address=data.get('address'),
            city=data.get('city'),
            state=data.get('state'),
            pincode=data.get('pincode'),
            is_admin=data.get('is_admin', False),
            created_at=data.get('created_at')
        )
    
    # Flask-Login required methods
    def get_id(self):
        return self.id
    
    @property
    def is_active(self):
        return True
    
    @property
    def is_authenticated(self):
        return True
    
    @property
    def is_anonymous(self):
        return False


class Product:
    """Product model for DynamoDB"""
    
    def __init__(self, id=None, name=None, description=None, category=None, 
                 price=None, discount_price=None, stock=0, image_url=None, 
                 material=None, color=None, dimensions=None, weight=None, 
                 is_featured=False, is_active=True, created_at=None, updated_at=None):
        self.id = id or str(uuid.uuid4())
        self.name = name
        self.description = description
        self.category = category
        self.price = price
        self.discount_price = discount_price
        self.stock = stock
        self.image_url = image_url
        self.material = material
        self.color = color
        self.dimensions = dimensions
        self.weight = weight
        self.is_featured = is_featured
        self.is_active = is_active
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()
    
    @property
    def final_price(self):
        """Return discount price if available, otherwise regular price"""
        return self.discount_price if self.discount_price else self.price
    
    def save(self):
        """Save product to DynamoDB"""
        table = get_dynamodb().Table(PRODUCTS_TABLE)
        self.updated_at = datetime.utcnow().isoformat()
        table.put_item(Item={
            'id': self.id,
            'name': self.name,
            'description': self.description or '',
            'category': self.category,
            'price': to_decimal(self.price),
            'discount_price': to_decimal(self.discount_price),
            'stock': self.stock,
            'image_url': self.image_url or '',
            'material': self.material or '',
            'color': self.color or '',
            'dimensions': self.dimensions or '',
            'weight': to_decimal(self.weight),
            'is_featured': self.is_featured,
            'is_active': self.is_active,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        })
    
    def delete(self):
        """Delete product from DynamoDB"""
        table = get_dynamodb().Table(PRODUCTS_TABLE)
        table.delete_item(Key={'id': self.id})
    
    @staticmethod
    def get_by_id(product_id):
        """Get product by ID"""
        table = get_dynamodb().Table(PRODUCTS_TABLE)
        response = table.get_item(Key={'id': product_id})
        if 'Item' in response:
            return Product.from_dict(response['Item'])
        return None
    
    @staticmethod
    def get_all(is_active=None, is_featured=None, category=None, limit=None):
        """Get all products with optional filters"""
        table = get_dynamodb().Table(PRODUCTS_TABLE)
        
        if category:
            # Use category index
            filter_expr = None
            if is_active is not None:
                filter_expr = Attr('is_active').eq(is_active)
            if is_featured is not None:
                if filter_expr:
                    filter_expr = filter_expr & Attr('is_featured').eq(is_featured)
                else:
                    filter_expr = Attr('is_featured').eq(is_featured)
            
            response = table.query(
                IndexName='category-index',
                KeyConditionExpression=Key('category').eq(category),
                FilterExpression=filter_expr,
                Limit=limit if limit else 1000
            )
        else:
            # Scan entire table
            scan_kwargs = {}
            filter_expr = None
            
            if is_active is not None:
                filter_expr = Attr('is_active').eq(is_active)
            if is_featured is not None:
                if filter_expr:
                    filter_expr = filter_expr & Attr('is_featured').eq(is_featured)
                else:
                    filter_expr = Attr('is_featured').eq(is_featured)
            
            if filter_expr:
                scan_kwargs['FilterExpression'] = filter_expr
            if limit:
                scan_kwargs['Limit'] = limit
            
            response = table.scan(**scan_kwargs)
        
        products = [Product.from_dict(item) for item in response['Items']]
        
        # Sort by created_at descending
        products.sort(key=lambda x: x.created_at, reverse=True)
        
        return products
    
    @staticmethod
    def search(search_term, is_active=True):
        """Search products by name or description"""
        all_products = Product.get_all(is_active=is_active)
        search_term = search_term.lower()
        return [p for p in all_products if search_term in p.name.lower() or 
                (p.description and search_term in p.description.lower())]
    
    @staticmethod
    def from_dict(data):
        """Create Product object from dictionary"""
        return Product(
            id=data.get('id'),
            name=data.get('name'),
            description=data.get('description'),
            category=data.get('category'),
            price=to_float(data.get('price')),
            discount_price=to_float(data.get('discount_price')),
            stock=data.get('stock', 0),
            image_url=data.get('image_url'),
            material=data.get('material'),
            color=data.get('color'),
            dimensions=data.get('dimensions'),
            weight=to_float(data.get('weight')),
            is_featured=data.get('is_featured', False),
            is_active=data.get('is_active', True),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )


class Cart:
    """Cart model for DynamoDB"""
    
    def __init__(self, user_id, product_id, quantity=1, added_at=None, product=None):
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity
        self.added_at = added_at or datetime.utcnow().isoformat()
        self._product = product
    
    @property
    def product(self):
        """Get the associated product"""
        if not self._product:
            self._product = Product.get_by_id(self.product_id)
        return self._product
    
    @property
    def subtotal(self):
        """Calculate subtotal for this cart item"""
        if self.product:
            # Convert Decimal to float for proper calculation
            price = float(self.product.final_price) if self.product.final_price else 0
            quantity = int(self.quantity) if self.quantity else 0
            return price * quantity
        return 0
    
    def save(self):
        """Save cart item to DynamoDB"""
        table = get_dynamodb().Table(CART_TABLE)
        table.put_item(Item={
            'user_id': self.user_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'added_at': self.added_at
        })
    
    def delete(self):
        """Delete cart item from DynamoDB"""
        table = get_dynamodb().Table(CART_TABLE)
        table.delete_item(Key={
            'user_id': self.user_id,
            'product_id': self.product_id
        })
    
    @staticmethod
    def get_by_user(user_id):
        """Get all cart items for a user"""
        table = get_dynamodb().Table(CART_TABLE)
        response = table.query(
            KeyConditionExpression=Key('user_id').eq(user_id)
        )
        carts = []
        for item in response['Items']:
            cart = Cart.from_dict(item)
            carts.append(cart)
        return carts
    
    @staticmethod
    def get_item(user_id, product_id):
        """Get specific cart item"""
        table = get_dynamodb().Table(CART_TABLE)
        response = table.get_item(Key={
            'user_id': user_id,
            'product_id': product_id
        })
        if 'Item' in response:
            return Cart.from_dict(response['Item'])
        return None
    
    @staticmethod
    def clear_user_cart(user_id):
        """Clear all items from user's cart"""
        items = Cart.get_by_user(user_id)
        for item in items:
            item.delete()
    
    @staticmethod
    def from_dict(data):
        """Create Cart object from dictionary"""
        return Cart(
            user_id=data.get('user_id'),
            product_id=data.get('product_id'),
            quantity=int(data.get('quantity', 1)),
            added_at=data.get('added_at')
        )


class Order:
    """Order model for DynamoDB"""
    
    def __init__(self, id=None, order_number=None, user_id=None, shipping_name=None,
                 shipping_email=None, shipping_phone=None, shipping_address=None,
                 shipping_city=None, shipping_state=None, shipping_pincode=None,
                 total_amount=None, payment_method='razorpay', payment_status='pending',
                 razorpay_order_id=None, razorpay_payment_id=None, razorpay_signature=None,
                 status='pending', notes=None, created_at=None, updated_at=None):
        self.id = id or str(uuid.uuid4())
        self.order_number = order_number or f"ORD-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
        self.user_id = user_id
        self.shipping_name = shipping_name
        self.shipping_email = shipping_email
        self.shipping_phone = shipping_phone
        self.shipping_address = shipping_address
        self.shipping_city = shipping_city
        self.shipping_state = shipping_state
        self.shipping_pincode = shipping_pincode
        self.total_amount = total_amount
        self.payment_method = payment_method
        self.payment_status = payment_status
        self.razorpay_order_id = razorpay_order_id
        self.razorpay_payment_id = razorpay_payment_id
        self.razorpay_signature = razorpay_signature
        self.status = status
        self.notes = notes
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()
        self._order_items = None
    
    @property
    def order_items(self):
        """Get order items"""
        if self._order_items is None:
            self._order_items = OrderItem.get_by_order(self.id)
        return self._order_items
    
    def save(self):
        """Save order to DynamoDB"""
        table = get_dynamodb().Table(ORDERS_TABLE)
        self.updated_at = datetime.utcnow().isoformat()
        table.put_item(Item={
            'id': self.id,
            'order_number': self.order_number,
            'user_id': self.user_id,
            'shipping_name': self.shipping_name,
            'shipping_email': self.shipping_email,
            'shipping_phone': self.shipping_phone,
            'shipping_address': self.shipping_address,
            'shipping_city': self.shipping_city,
            'shipping_state': self.shipping_state,
            'shipping_pincode': self.shipping_pincode,
            'total_amount': to_decimal(self.total_amount),
            'payment_method': self.payment_method,
            'payment_status': self.payment_status,
            'razorpay_order_id': self.razorpay_order_id or '',
            'razorpay_payment_id': self.razorpay_payment_id or '',
            'razorpay_signature': self.razorpay_signature or '',
            'status': self.status,
            'notes': self.notes or '',
            'created_at': self.created_at,
            'updated_at': self.updated_at
        })
    
    @staticmethod
    def get_by_id(order_id):
        """Get order by ID"""
        table = get_dynamodb().Table(ORDERS_TABLE)
        response = table.get_item(Key={'id': order_id})
        if 'Item' in response:
            return Order.from_dict(response['Item'])
        return None
    
    @staticmethod
    def get_by_razorpay_order_id(razorpay_order_id):
        """Get order by Razorpay order ID"""
        table = get_dynamodb().Table(ORDERS_TABLE)
        response = table.scan(
            FilterExpression=Attr('razorpay_order_id').eq(razorpay_order_id)
        )
        if response['Items']:
            return Order.from_dict(response['Items'][0])
        return None
    
    @staticmethod
    def get_by_user(user_id):
        """Get all orders for a user"""
        table = get_dynamodb().Table(ORDERS_TABLE)
        response = table.query(
            IndexName='user-orders-index',
            KeyConditionExpression=Key('user_id').eq(user_id),
            ScanIndexForward=False  # Sort descending by created_at
        )
        return [Order.from_dict(item) for item in response['Items']]
    
    @staticmethod
    def get_all():
        """Get all orders"""
        table = get_dynamodb().Table(ORDERS_TABLE)
        response = table.scan()
        orders = [Order.from_dict(item) for item in response['Items']]
        orders.sort(key=lambda x: x.created_at, reverse=True)
        return orders
    
    @staticmethod
    def from_dict(data):
        """Create Order object from dictionary"""
        return Order(
            id=data.get('id'),
            order_number=data.get('order_number'),
            user_id=data.get('user_id'),
            shipping_name=data.get('shipping_name'),
            shipping_email=data.get('shipping_email'),
            shipping_phone=data.get('shipping_phone'),
            shipping_address=data.get('shipping_address'),
            shipping_city=data.get('shipping_city'),
            shipping_state=data.get('shipping_state'),
            shipping_pincode=data.get('shipping_pincode'),
            total_amount=to_float(data.get('total_amount')),
            payment_method=data.get('payment_method'),
            payment_status=data.get('payment_status'),
            razorpay_order_id=data.get('razorpay_order_id'),
            razorpay_payment_id=data.get('razorpay_payment_id'),
            razorpay_signature=data.get('razorpay_signature'),
            status=data.get('status'),
            notes=data.get('notes'),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )


class OrderItem:
    """Order item model for DynamoDB"""
    
    def __init__(self, order_id, product_id, product_name, product_price, quantity, subtotal):
        self.order_id = order_id
        self.product_id = product_id
        self.product_name = product_name
        self.product_price = product_price
        self.quantity = quantity
        self.subtotal = subtotal
        self._product = None
    
    @property
    def product(self):
        """Get the associated product"""
        if not self._product:
            self._product = Product.get_by_id(self.product_id)
        return self._product
    
    def save(self):
        """Save order item to DynamoDB"""
        table = get_dynamodb().Table(ORDER_ITEMS_TABLE)
        table.put_item(Item={
            'order_id': self.order_id,
            'product_id': self.product_id,
            'product_name': self.product_name,
            'product_price': to_decimal(self.product_price),
            'quantity': self.quantity,
            'subtotal': to_decimal(self.subtotal)
        })
    
    @staticmethod
    def get_by_order(order_id):
        """Get all items for an order"""
        table = get_dynamodb().Table(ORDER_ITEMS_TABLE)
        response = table.query(
            KeyConditionExpression=Key('order_id').eq(order_id)
        )
        return [OrderItem.from_dict(item) for item in response['Items']]
    
    @staticmethod
    def from_dict(data):
        """Create OrderItem object from dictionary"""
        return OrderItem(
            order_id=data.get('order_id'),
            product_id=data.get('product_id'),
            product_name=data.get('product_name'),
            product_price=to_float(data.get('product_price')),
            quantity=int(data.get('quantity', 1)),
            subtotal=to_float(data.get('subtotal'))
        )
