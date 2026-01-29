"""
Test AWS S3 Integration
This script verifies that all S3 configurations are correct
"""
from app import create_app
from models import db, Product
import boto3

def test_s3_integration():
    """Test S3 bucket access and product images"""
    app = create_app('development')
    
    with app.app_context():
        # Check AWS configuration
        print("=" * 80)
        print("AWS S3 CONFIGURATION")
        print("=" * 80)
        print(f"AWS Region: {app.config['AWS_REGION']}")
        print(f"S3 Bucket: {app.config['AWS_S3_BUCKET']}")
        print(f"Access Key: {app.config['AWS_ACCESS_KEY_ID'][:5]}***")
        print()
        
        # Test S3 connection
        try:
            s3_client = boto3.client(
                's3',
                aws_access_key_id=app.config['AWS_ACCESS_KEY_ID'],
                aws_secret_access_key=app.config['AWS_SECRET_ACCESS_KEY'],
                region_name=app.config['AWS_REGION']
            )
            
            # List objects in bucket
            response = s3_client.list_objects_v2(
                Bucket=app.config['AWS_S3_BUCKET'],
                MaxKeys=20
            )
            
            print("=" * 80)
            print("S3 BUCKET CONTENTS")
            print("=" * 80)
            if 'Contents' in response:
                print(f"✅ Successfully connected to S3 bucket!")
                print(f"\nFiles in bucket ({len(response['Contents'])} items):")
                for obj in response['Contents']:
                    size_kb = obj['Size'] / 1024
                    print(f"  • {obj['Key']} ({size_kb:.1f} KB)")
            else:
                print("⚠️  Bucket is empty")
            print()
            
        except Exception as e:
            print(f"❌ S3 Connection Error: {str(e)}")
            print()
        
        # Check products with images
        print("=" * 80)
        print("PRODUCTS WITH S3 IMAGES")
        print("=" * 80)
        products = Product.query.all()
        
        s3_images = 0
        no_images = 0
        
        for p in products:
            if p.image_url and 's3.eu-north-1.amazonaws.com' in p.image_url:
                s3_images += 1
                print(f"✓ {p.name:<40} → S3 Image")
            elif p.image_url:
                print(f"⊗ {p.name:<40} → Other: {p.image_url[:50]}")
            else:
                no_images += 1
                print(f"✗ {p.name:<40} → No Image")
        
        print()
        print("=" * 80)
        print("SUMMARY")
        print("=" * 80)
        print(f"Total Products: {len(products)}")
        print(f"With S3 Images: {s3_images}")
        print(f"Without Images: {no_images}")
        print(f"Success Rate: {(s3_images/len(products)*100):.1f}%")
        print("=" * 80)

if __name__ == '__main__':
    test_s3_integration()
