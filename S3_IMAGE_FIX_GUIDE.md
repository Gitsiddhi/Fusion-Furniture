# 🔧 S3 Image Display Fix Guide

## ❌ Current Issue
Your S3 bucket images are returning **403 Forbidden** error, meaning they're not publicly accessible.

**Test Result:**
```bash
curl -I "https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp"
# Returns: HTTP/1.1 403 Forbidden
```

---

## ✅ Solution: Make S3 Bucket Publicly Accessible

### Option 1: AWS Management Console (Easiest)

#### Step 1: Unblock Public Access
1. Go to **AWS S3 Console**: https://s3.console.aws.amazon.com/s3/
2. Click on your bucket: `furniture-image`
3. Go to **Permissions** tab
4. Under **Block public access (bucket settings)**, click **Edit**
5. **UNCHECK** all 4 checkboxes:
   - ❌ Block all public access
   - ❌ Block public access to buckets and objects granted through new access control lists (ACLs)
   - ❌ Block public access to buckets and objects granted through any access control lists (ACLs)
   - ❌ Block public access to buckets and objects granted through new public bucket or access point policies
   - ❌ Block public and cross-account access to buckets and objects through any public bucket or access point policies
6. Click **Save changes**
7. Type `confirm` when prompted

#### Step 2: Add Bucket Policy
1. Still in **Permissions** tab
2. Scroll down to **Bucket policy** section
3. Click **Edit**
4. Paste this policy (replace `furniture-image` if needed):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::furniture-image/*"
        }
    ]
}
```

5. Click **Save changes**

#### Step 3: Verify Images are Public
Run this command to test:
```bash
curl -I "https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp"
```

**Expected result:**
```
HTTP/1.1 200 OK  ✅
Content-Type: image/webp
```

---

### Option 2: Using AWS CLI (For Advanced Users)

#### Step 1: Install AWS CLI
```bash
sudo apt install awscli -y
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter region: eu-north-1
# Enter output format: json
```

#### Step 2: Unblock Public Access
```bash
aws s3api delete-public-access-block \
    --bucket furniture-image \
    --region eu-north-1
```

#### Step 3: Apply Bucket Policy
Create a file `bucket-policy.json`:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::furniture-image/*"
        }
    ]
}
```

Apply the policy:
```bash
aws s3api put-bucket-policy \
    --bucket furniture-image \
    --policy file://bucket-policy.json \
    --region eu-north-1
```

#### Step 4: Make Existing Objects Public
```bash
aws s3 sync s3://furniture-image s3://furniture-image \
    --acl public-read \
    --region eu-north-1
```

---

### Option 3: Python Script (Automated)

I can create a Python script to fix this:

```python
import boto3
import json

# Your AWS credentials (from config.py)
AWS_ACCESS_KEY_ID = 'AKIAQGDVO5SQ4QMFMBW4'
AWS_SECRET_ACCESS_KEY = 'your_secret_key_here'  # ADD YOUR SECRET KEY
AWS_REGION = 'eu-north-1'
BUCKET_NAME = 'furniture-image'

s3_client = boto3.client(
    's3',
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)

# Step 1: Remove public access block
try:
    s3_client.delete_public_access_block(Bucket=BUCKET_NAME)
    print("✅ Removed public access block")
except Exception as e:
    print(f"❌ Error: {e}")

# Step 2: Set bucket policy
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
    print("✅ Applied public read policy")
except Exception as e:
    print(f"❌ Error: {e}")

# Step 3: Make existing objects public
try:
    response = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
    if 'Contents' in response:
        for obj in response['Contents']:
            s3_client.put_object_acl(
                Bucket=BUCKET_NAME,
                Key=obj['Key'],
                ACL='public-read'
            )
            print(f"✅ Made public: {obj['Key']}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n🎉 All done! Test your images now.")
```

---

## 🔍 Verify the Fix

### Test 1: Check Single Image
```bash
curl -I "https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp"
```
Should return: `HTTP/1.1 200 OK` ✅

### Test 2: Test in Browser
Open this URL in your browser:
```
https://furniture-image.s3.eu-north-1.amazonaws.com/sofa.webp
```
You should see the image! ✅

### Test 3: Check All Product Images
```bash
cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"
python3 test_s3_integration.py
```

### Test 4: Refresh Your Website
Open: http://127.0.0.1:5001/products

Images should now display! 🎉

---

## 📋 Quick Checklist

- [ ] Unblock public access on S3 bucket
- [ ] Add bucket policy for public read access
- [ ] Make existing objects public-read
- [ ] Test with curl command
- [ ] Test in browser
- [ ] Refresh website

---

## ⚠️ Important Notes

### Security Consideration
Making your bucket public means **anyone** can view these images. This is:
- ✅ **Safe** for product images (they're meant to be seen)
- ❌ **Unsafe** for private data, user uploads, or sensitive documents

### Alternative: Pre-signed URLs
If you don't want to make the bucket public, use **pre-signed URLs** instead. But this requires code changes:

```python
# Generate temporary signed URL (expires in 1 hour)
url = s3_client.generate_presigned_url(
    'get_object',
    Params={'Bucket': 'furniture-image', 'Key': 'sofa.webp'},
    ExpiresIn=3600
)
```

However, for an e-commerce site with product images, **public bucket** is the standard approach.

---

## 🆘 Still Not Working?

### Common Issues:

1. **Bucket policy not applied correctly**
   - Make sure bucket name matches exactly
   - Check for typos in the policy JSON

2. **AWS credentials invalid**
   - Verify your access keys are correct
   - Check if IAM user has S3 permissions

3. **Region mismatch**
   - Ensure you're using the correct region: `eu-north-1`

4. **Browser cache**
   - Clear browser cache or use Ctrl+Shift+R
   - Try in incognito/private mode

5. **CORS Issues** (if using JavaScript to load images)
   - Add CORS configuration to bucket

---

## 📞 Need Help?

After following these steps, run the test script:
```bash
python3 test_s3_integration.py
```

This will show you exactly what's working and what's not.
