#!/usr/bin/env python3
"""
Test Razorpay Payment Gateway Integration
This script verifies that the payment gateway is properly configured.
"""

import sys
import os

# Add project directory to path
sys.path.insert(0, '/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion')

from config import DevelopmentConfig

def print_section(title):
    """Print formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_razorpay_config():
    """Check Razorpay configuration"""
    print_section("RAZORPAY PAYMENT GATEWAY STATUS")
    
    config = DevelopmentConfig()
    
    print(f"✓ Razorpay Key ID: {config.RAZORPAY_KEY_ID}")
    print(f"✓ Razorpay Secret: {'*' * len(config.RAZORPAY_KEY_SECRET)}")
    
    # Check if placeholder keys are being used
    if config.RAZORPAY_KEY_ID == 'your_razorpay_key_id':
        print("\n⚠️  WARNING: Using placeholder keys!")
        print("   Payment gateway will NOT work until you add real keys.\n")
        return False
    else:
        print("\n✅ Razorpay keys are configured!")
        return True

def check_payment_routes():
    """Check if payment routes exist"""
    print_section("PAYMENT ROUTES CHECK")
    
    routes_file = '/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion/routes/payment.py'
    
    if os.path.exists(routes_file):
        with open(routes_file, 'r') as f:
            content = f.read()
            
        required_routes = [
            ('create_order', 'Order Creation'),
            ('verify_payment', 'Payment Verification'),
            ('payment_success', 'Success Page'),
            ('my_orders', 'Order History')
        ]
        
        print("Checking required routes:")
        all_found = True
        for route, description in required_routes:
            if route in content:
                print(f"  ✓ {description} ({route})")
            else:
                print(f"  ✗ {description} ({route}) - MISSING!")
                all_found = False
        
        return all_found
    else:
        print("✗ Payment routes file not found!")
        return False

def check_checkout_page():
    """Check if checkout page has Razorpay integration"""
    print_section("CHECKOUT PAGE CHECK")
    
    checkout_file = '/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion/templates/checkout.html'
    
    if os.path.exists(checkout_file):
        with open(checkout_file, 'r') as f:
            content = f.read()
        
        checks = [
            ('checkout.razorpay.com/v1/checkout.js', 'Razorpay Script'),
            ('new Razorpay', 'Razorpay Initialization'),
            ('verify_payment', 'Payment Verification Handler'),
            ('payment.create_order', 'Order Creation Call')
        ]
        
        print("Checking checkout page components:")
        all_found = True
        for check_text, description in checks:
            if check_text in content:
                print(f"  ✓ {description}")
            else:
                print(f"  ✗ {description} - MISSING!")
                all_found = False
        
        return all_found
    else:
        print("✗ Checkout page not found!")
        return False

def print_test_instructions():
    """Print testing instructions"""
    print_section("HOW TO TEST PAYMENT GATEWAY")
    
    print("""
1. START THE SERVER (if not running):
   cd /mnt/686AF7164ACBBE24/Fusion\\ Furniture/furnish_fusion
   python app.py

2. OPEN BROWSER:
   http://localhost:5001

3. LOGIN:
   Username: admin
   Password: admin123

4. ADD PRODUCTS TO CART:
   - Browse products
   - Click "Add to Cart" on any product
   - Go to Cart (icon in navbar)

5. PROCEED TO CHECKOUT:
   - Click "Proceed to Checkout"
   - Fill in shipping details
   - Click "Proceed to Pay"

6. USE RAZORPAY TEST CARDS:

   ✅ SUCCESS TEST CARD:
   Card Number: 4111 1111 1111 1111
   CVV: 123
   Expiry: 12/25
   Name: Test User
   
   ❌ FAILURE TEST CARD:
   Card Number: 4000 0000 0000 0002
   CVV: 123
   Expiry: 12/25
   
   💳 OTHER TEST METHODS:
   UPI: success@razorpay (for success)
   NetBanking: Select any bank
   
7. VERIFY RESULTS:
   - On success: Check "My Orders" in profile
   - Check admin panel for order details
   - Verify product stock is reduced
   - Verify cart is cleared
""")

def print_setup_instructions():
    """Print setup instructions for Razorpay keys"""
    print_section("RAZORPAY API KEYS SETUP")
    
    print("""
⚠️  IMPORTANT: To enable payments, you need Razorpay API keys!

STEP 1: CREATE RAZORPAY ACCOUNT
   → Go to: https://razorpay.com/
   → Click "Sign Up"
   → Complete registration

STEP 2: GET TEST API KEYS
   → Login to Razorpay Dashboard
   → Go to Settings → API Keys
   → Switch to "Test Mode"
   → Generate/View keys
   
   You'll get:
   - Key ID: rzp_test_xxxxxxxxxxxxx
   - Key Secret: xxxxxxxxxxxxxxxxxxxxx

STEP 3: ADD KEYS TO YOUR PROJECT

   Option A - Environment Variables (Recommended):
   Create .env file in project root:
   
   RAZORPAY_KEY_ID=rzp_test_YOUR_KEY_HERE
   RAZORPAY_KEY_SECRET=YOUR_SECRET_HERE
   
   Option B - Edit config.py directly:
   Edit line 27-28 in config.py:
   
   RAZORPAY_KEY_ID = 'rzp_test_YOUR_KEY_HERE'
   RAZORPAY_KEY_SECRET = 'YOUR_SECRET_HERE'

STEP 4: RESTART SERVER
   - Stop current server (Ctrl+C)
   - Start again: python app.py
   - Test payment flow

📚 MORE INFO:
   - Full Guide: See RAZORPAY_SETUP.md
   - Razorpay Docs: https://razorpay.com/docs/
   - Test Cards: https://razorpay.com/docs/payments/payments/test-card-details/
""")

def main():
    """Main test function"""
    print("\n" + "="*60)
    print("  RAZORPAY PAYMENT GATEWAY - INTEGRATION TEST")
    print("="*60)
    
    # Run all checks
    config_ok = check_razorpay_config()
    routes_ok = check_payment_routes()
    checkout_ok = check_checkout_page()
    
    # Summary
    print_section("INTEGRATION STATUS SUMMARY")
    
    status_items = [
        ("Payment Routes", routes_ok),
        ("Checkout Page", checkout_ok),
        ("Razorpay Configuration", config_ok)
    ]
    
    all_ok = all(status for _, status in status_items)
    
    for item, status in status_items:
        icon = "✅" if status else "❌"
        print(f"{icon} {item}")
    
    if all_ok:
        print("\n🎉 Payment Gateway is FULLY INTEGRATED!")
        print("   Ready to accept payments once you add your Razorpay keys.")
        print_test_instructions()
    else:
        print("\n⚠️  Payment Gateway has issues that need to be fixed.")
    
    if not config_ok:
        print_setup_instructions()
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
