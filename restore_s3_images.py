#!/usr/bin/env python3
"""
Restore S3 Images for All Products
This script updates products to use S3 bucket images
"""
from app import create_app
from models import db, Product
import boto3
from botocore.exceptions import ClientError

def restore_s3_images():
    """Update all products to use S3 image URLs"""
    app = create_app('development')
    
    with app.app_context():
        print("=" * 80)
        print("RESTORING S3 IMAGES")
        print("=" * 80)
        print()
        
        # S3 Configuration
        s3_bucket = app.config['AWS_S3_BUCKET']
        s3_region = app.config['AWS_REGION']
        base_url = f"https://{s3_bucket}.s3.{s3_region}.amazonaws.com"
        
        # Create S3 client
        try:
            s3_client = boto3.client(
                's3',
                aws_access_key_id=app.config['AWS_ACCESS_KEY_ID'],
                aws_secret_access_key=app.config['AWS_SECRET_ACCESS_KEY'],
                region_name=s3_region
            )
            
            # Get list of files in bucket
            response = s3_client.list_objects_v2(Bucket=s3_bucket)
            
            if 'Contents' not in response:
                print("⚠️  Bucket is empty!")
                return
            
            # Create a mapping of available images
            available_images = {}
            for obj in response['Contents']:
                filename = obj['Key']
                print(f"Found in S3: {filename}")
                available_images[filename.lower()] = filename
            
            print()
            print("=" * 80)
            print("UPDATING PRODUCT IMAGES")
            print("=" * 80)
            print()
            
            # Define category to S3 image mapping
            category_mapping = {
                'Sofa': 'L-shape sofa.jpg',
                'Bed': 'bed.webp',
                'Table': 'dinning-dinner_set.webp',
                'Chair': 'office_chair.jpg',
                'Wardrobe': 'wooden wardrobe-3-door.jpeg',
            }
            
            # Update all products
            products = Product.query.all()
            updated_count = 0
            
            for product in products:
                old_url = product.image_url
                category = product.category
                
                # Get the S3 image for this category
                if category in category_mapping:
                    s3_file = category_mapping[category]
                    # Construct the S3 URL
                    product.image_url = f"{base_url}/{s3_file}"
                    
                    print(f"✓ {product.name} ({category})")
                    print(f"  S3 Image: {s3_file}")
                    print(f"  URL: {product.image_url}")
                    print()
                    
                    updated_count += 1
                else:
                    print(f"⚠️  {product.name} - No S3 image for category: {category}")
            
            # Commit changes
            db.session.commit()
            
            print("=" * 80)
            print(f"✅ SUCCESS! Updated {updated_count} products with S3 images")
            print("=" * 80)
            print()
            print("📝 S3 Bucket Details:")
            print(f"   Bucket: {s3_bucket}")
            print(f"   Region: {s3_region}")
            print(f"   Base URL: {base_url}")
            print()
            print("⚠️  IMPORTANT: Make sure your S3 bucket is PUBLIC")
            print("   Run: python3 fix_s3_permissions.py")
            print()
            
        except ClientError as e:
            print(f"❌ S3 Error: {e}")
            return
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
            return

if __name__ == '__main__':
    restore_s3_images()
