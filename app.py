from flask import Flask, render_template
from flask_login import LoginManager
from config import config
from datetime import datetime
import os

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Check if using DynamoDB or MySQL
    if app.config.get('USE_DYNAMODB', False):
        # Use DynamoDB models
        from models_dynamodb import User, init_dynamodb_tables
        
        # Initialize Flask-Login
        login_manager = LoginManager()
        login_manager.init_app(app)
        login_manager.login_view = 'auth.login'
        login_manager.login_message = 'Please log in to access this page.'
        login_manager.login_message_category = 'info'
        
        @login_manager.user_loader
        def load_user(user_id):
            return User.get_by_id(user_id)
        
        # Initialize DynamoDB tables
        with app.app_context():
            try:
                init_dynamodb_tables()
                print("✓ DynamoDB tables initialized")
            except Exception as e:
                print(f"⚠ DynamoDB initialization: {e}")
    else:
        # Use MySQL/SQLAlchemy models
        from models import db, User
        
        # Initialize extensions
        db.init_app(app)
        
        # Initialize Flask-Login
        login_manager = LoginManager()
        login_manager.init_app(app)
        login_manager.login_view = 'auth.login'
        login_manager.login_message = 'Please log in to access this page.'
        login_manager.login_message_category = 'info'
        
        @login_manager.user_loader
        def load_user(user_id):
            try:
                # Try to convert to int for SQLAlchemy integer IDs
                return db.session.get(User, int(user_id))
            except (ValueError, TypeError):
                # If it's a UUID string from old session, return None to force re-login
                return None
        
        # Create database tables
        with app.app_context():
            db.create_all()
    
    # Register blueprints
    from routes.views import main_bp
    from routes.auth import auth_bp
    from routes.cart import cart_bp
    from routes.payment import payment_bp
    from routes.admin import admin_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(payment_bp)
    app.register_blueprint(admin_bp)
    
    # Custom Jinja2 filters for date formatting
    @app.template_filter('format_datetime')
    def format_datetime(value, format='%B %d, %Y at %I:%M %p'):
        """Format datetime string to human readable format"""
        if isinstance(value, str):
            try:
                dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
                return dt.strftime(format)
            except:
                return value
        return value
    
    @app.template_filter('format_date')
    def format_date(value, format='%B %Y'):
        """Format date string to human readable format"""
        if isinstance(value, str):
            try:
                dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
                return dt.strftime(format)
            except:
                return value
        return value
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        if not app.config.get('USE_DYNAMODB', False):
            from models import db
            db.session.rollback()
        return render_template('errors/500.html'), 500
    
    return app


if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5001)
