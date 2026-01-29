#!/usr/bin/env python3
"""
Script to sync product images from S3 bucket
Lists all images in the furniture-fusion S3 bucket and updates product image URLs in DynamoDB
"""

import boto3
from config import DevelopmentConfig
from models_dynamodb import Product, get_dynamodb

# Initialize AWS configuration
config = DevelopmentConfig()
AWS_ACCESS_KEY_ID = config.AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY = config.AWS_SECRET_ACCESS_KEY
AWS_S3_BUCKET = config.AWS_S3_BUCKET
AWS_REGION = config.AWS_REGION

def list_s3_images():
    """List all images in the S3 bucket"""
    print(f"📦 Connecting to S3 bucket: {AWS_S3_BUCKET}")
    print(f"🌍 Region: {AWS_REGION}\n")
    
    try:
        s3_client = boto3.client(
            's3',
            region_name=AWS_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY
        )
        
        # List all objects in the bucket
        response = s3_client.list_objects_v2(Bucket=AWS_S3_BUCKET)
        
        if 'Contents' not in response:
            print("❌ No images found in the S3 bucket")
            return []
        
        images = []
        print("✅ Images found in S3 bucket:\n")
        print("-" * 80)
        
        for obj in response['Contents']:
            key = obj['Key']
            size = obj['Size']
            last_modified = obj['LastModified']
            
            # Generate the public URL
            image_url = f"https://{AWS_S3_BUCKET}.s3.{AWS_REGION}.amazonaws.com/{key}"
            
            images.append({
                'key': key,
                'url': image_url,
                'size': size,
                'last_modified': last_modified
            })
            
            print(f"📷 {key}")
            print(f"   URL: {image_url}")
            print(f"   Size: {size / 1024:.2f} KB")
            print(f"   Modified: {last_modified}")
            print("-" * 80)
        
        print(f"\n✨ Total images found: {len(images)}\n")
        return images
        
    except Exception as e:
        print(f"❌ Error accessing S3 bucket: {str(e)}")
        return []


def update_product_images(images):
    """Update product image URLs in DynamoDB"""
    print("\n🔄 Updating product image URLs in DynamoDB...")
    
    try:
        # Get all products
        products = Product.get_all()
        
        if not products:
            print("⚠️  No products found in database")
            return
        
        print(f"📊 Found {len(products)} products in database\n")
        
        updated_count = 0
        
        for product in products:
            # Try to match product with images by category or name
            for image in images:
                image_name = image['key'].lower()
                product_name = product.name.lower()
                product_category = product.category.lower()
                
                # Check if image matches product category or name
                if (product_category in image_name or 
                    any(word in image_name for word in product_name.split())):
                    
                    old_url = product.image_url
                    new_url = image['url']
                    
                    if old_url != new_url:
                        product.image_url = new_url
                        product.save()
                        updated_count += 1
                        print(f"✅ Updated: {product.name}")
                        print(f"   Old: {old_url}")
                        print(f"   New: {new_url}\n")
                    break
        
        print(f"\n✨ Updated {updated_count} product images\n")
        
    except Exception as e:
        print(f"❌ Error updating products: {str(e)}")


def set_default_fallback_images():
    """Set default fallback images for products without images"""
    print("\n🖼️  Setting default fallback images for products without images...")
    
    try:
        products = Product.get_all()
        default_url = f"https://{AWS_S3_BUCKET}.s3.{AWS_REGION}.amazonaws.com/bed.webp"
        
        updated_count = 0
        
        for product in products:
            if not product.image_url or 'furniture-image' in product.image_url:
                product.image_url = default_url
                product.save()
                updated_count += 1
                print(f"✅ Set default image for: {product.name}")
        
        print(f"\n✨ Set default images for {updated_count} products\n")
        
    except Exception as e:
        print(f"❌ Error setting default images: {str(e)}")


def main():
    """Main function"""
    print("=" * 80)
    print("🚀 S3 IMAGE SYNC UTILITY")
    print("=" * 80)
    print(f"📦 Bucket: {AWS_S3_BUCKET}")
    print(f"🌍 Region: {AWS_REGION}")
    print("=" * 80)
    print()
    
    # List all images in S3
    images = list_s3_images()
    
    if images:
        # Update product images
        update_product_images(images)
        
        # Set default fallback images
        set_default_fallback_images()
    
    print("=" * 80)
    print("✅ SYNC COMPLETE!")
    print("=" * 80)


if __name__ == "__main__":
    main()
