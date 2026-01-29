import os
from datetime import timedelta
from urllib.parse import quote_plus

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-change-in-production'
    
    # Database Configuration - Using SQLite (local database)
    USE_DYNAMODB = False  # Set to True for DynamoDB, False for MySQL/SQLite
    
    # MySQL Database Configuration (kept for fallback)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///furnish_fusion.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Session Configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # AWS Configuration
    AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')
    AWS_S3_BUCKET = os.environ.get('AWS_S3_BUCKET') or 'furniture-fusion'
    AWS_REGION = os.environ.get('AWS_REGION') or 'eu-north-1'
    
    # Razorpay Configuration
    RAZORPAY_KEY_ID = os.environ.get('RAZORPAY_KEY_ID') or 'your_razorpay_key_id'
    RAZORPAY_KEY_SECRET = os.environ.get('RAZORPAY_KEY_SECRET') or 'your_razorpay_secret'
    
    # Upload Configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    # MySQL Database Configuration
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'furnish_user'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or 'FurnishPass@2026'
    MYSQL_DB = os.environ.get('MYSQL_DB') or 'furnish_fusion'
    
    # URL encode the password to handle special characters
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{MYSQL_USER}:{quote_plus(MYSQL_PASSWORD)}@{MYSQL_HOST}/{MYSQL_DB}?charset=utf8mb4'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # Example MySQL RDS connection string
    # SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://admin:password@furnish-fusion-db.xxxxx.us-east-1.rds.amazonaws.com:3306/furnish_fusion'
    SESSION_COOKIE_SECURE = True


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
