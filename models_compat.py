"""
Dynamic import to use either DynamoDB or MySQL models based on config
"""
from flask import current_app

def get_models():
    """Get the appropriate models based on configuration"""
    if current_app and current_app.config.get('USE_DYNAMODB', False):
        from models_dynamodb import User, Product, Cart, Order, OrderItem
        return {
            'User': User,
            'Product': Product,
            'Cart': Cart,
            'Order': Order,
            'OrderItem': OrderItem,
            'db': None  # No db session for DynamoDB
        }
    else:
        from models import db, User, Product, Cart, Order, OrderItem
        return {
            'User': User,
            'Product': Product,
            'Cart': Cart,
            'Order': Order,
            'OrderItem': OrderItem,
            'db': db
        }

# Try to import from DynamoDB first, fallback to MySQL
try:
    from flask import current_app
    if current_app.config.get('USE_DYNAMODB', False):
        from models_dynamodb import User, Product, Cart, Order, OrderItem
        db = None
    else:
        from models import db, User, Product, Cart, Order, OrderItem
except:
    # Default to MySQL if no app context
    from models import db, User, Product, Cart, Order, OrderItem
