#!/usr/bin/env python3
"""
Automated S3 Bucket Public Access Fix
This script will make your S3 bucket and images publicly accessible
"""
import boto3
import json
from config import DevelopmentConfig

def fix_s3_public_access():
    """Fix S3 bucket permissions to make images publicly accessible"""
    
    AWS_ACCESS_KEY_ID = DevelopmentConfig.AWS_ACCESS_KEY_ID
    AWS_SECRET_ACCESS_KEY = DevelopmentConfig.AWS_SECRET_ACCESS_KEY
    AWS_REGION = DevelopmentConfig.AWS_REGION
    BUCKET_NAME = DevelopmentConfig.AWS_S3_BUCKET
    
    print("=" * 80)
    print("S3 BUCKET PUBLIC ACCESS FIX")
    print("=" * 80)
    print(f"Bucket: {BUCKET_NAME}")
    print(f"Region: {AWS_REGION}")
    print()
    
    try:
        s3_client = boto3.client(
            's3',
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            region_name=AWS_REGION
        )
        
        # Step 1: Remove public access block
        print("Step 1: Removing public access block...")
        try:
            s3_client.delete_public_access_block(Bucket=BUCKET_NAME)
            print("✅ Successfully removed public access block\n")
        except s3_client.exceptions.NoSuchPublicAccessBlockConfiguration:
            print("ℹ️  No public access block configured (already open)\n")
        except Exception as e:
            print(f"⚠️  Warning: {str(e)}\n")
        
        # Step 2: Set bucket policy for public read
        print("Step 2: Applying public read policy...")
        bucket_policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "PublicReadGetObject",
                    "Effect": "Allow",
                    "Principal": "*",
                    "Action": "s3:GetObject",
                    "Resource": f"arn:aws:s3:::{BUCKET_NAME}/*"
                }
            ]
        }
        
        try:
            s3_client.put_bucket_policy(
                Bucket=BUCKET_NAME,
                Policy=json.dumps(bucket_policy)
            )
            print("✅ Successfully applied public read policy\n")
        except Exception as e:
            print(f"❌ Error applying bucket policy: {str(e)}\n")
            print("You may need to manually add this policy in AWS Console:")
            print(json.dumps(bucket_policy, indent=2))
            print()
        
        # Step 3: List and make existing objects public
        print("Step 3: Making existing objects public...")
        try:
            response = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
            
            if 'Contents' in response:
                print(f"Found {len(response['Contents'])} objects in bucket:")
                
                for obj in response['Contents']:
                    try:
                        s3_client.put_object_acl(
                            Bucket=BUCKET_NAME,
                            Key=obj['Key'],
                            ACL='public-read'
                        )
                        size_kb = obj['Size'] / 1024
                        print(f"  ✅ {obj['Key']} ({size_kb:.1f} KB) - Made public")
                    except Exception as e:
                        print(f"  ❌ {obj['Key']} - Error: {str(e)}")
                print()
            else:
                print("⚠️  Bucket is empty - no objects to make public\n")
                
        except Exception as e:
            print(f"❌ Error listing objects: {str(e)}\n")
        
        # Step 4: Verify access
        print("=" * 80)
        print("VERIFICATION")
        print("=" * 80)
        print("Testing image accessibility...")
        
        test_images = ['sofa.webp', 'bed.webp', 'chair.webp', 'table.webp', 'wardrobe.webp']
        
        for img in test_images:
            url = f"https://{BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/{img}"
            try:
                s3_client.head_object(Bucket=BUCKET_NAME, Key=img)
                print(f"✅ {img} - Exists and should be accessible")
                print(f"   URL: {url}")
            except s3_client.exceptions.NoSuchKey:
                print(f"⚠️  {img} - File not found in bucket")
            except Exception as e:
                print(f"❌ {img} - Error: {str(e)}")
        
        print()
        print("=" * 80)
        print("NEXT STEPS")
        print("=" * 80)
        print("1. Test image URL in browser:")
        print(f"   https://{BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/sofa.webp")
        print()
        print("2. Or use curl command:")
        print(f"   curl -I 'https://{BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/sofa.webp'")
        print()
        print("3. If you see 'HTTP/1.1 200 OK', images are working! ✅")
        print()
        print("4. Refresh your website: http://127.0.0.1:5001/products")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ FATAL ERROR: {str(e)}")
        print("\n⚠️  MANUAL FIX REQUIRED:")
        print("1. Go to AWS S3 Console: https://s3.console.aws.amazon.com/s3/")
        print(f"2. Click on bucket: {BUCKET_NAME}")
        print("3. Go to Permissions tab")
        print("4. Unblock public access")
        print("5. Add bucket policy for public read access")
        print("\nSee S3_IMAGE_FIX_GUIDE.md for detailed instructions.")

if __name__ == '__main__':
    print("\n⚠️  SECURITY WARNING:")
    print("This will make all images in your S3 bucket publicly accessible.")
    print("This is safe for product images in an e-commerce website.")
    print()
    
    response = input("Do you want to proceed? (yes/no): ")
    
    if response.lower() in ['yes', 'y']:
        print()
        fix_s3_public_access()
    else:
        print("\n❌ Operation cancelled.")
        print("See S3_IMAGE_FIX_GUIDE.md for manual instructions.")
