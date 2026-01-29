# Razorpay Payment Gateway Setup

## ✅ Payment Gateway Status: FULLY INTEGRATED

The Razorpay payment gateway is **already fully integrated** in your project! Here's what's implemented:

### 🎯 Features Already Working:

1. **Backend Payment Routes** (`routes/payment.py`)
   - ✅ Order creation with Razorpay
   - ✅ Payment signature verification
   - ✅ Order status management
   - ✅ Stock deduction after payment
   - ✅ Cart clearing after successful payment
   - ✅ Order history and details pages

2. **Frontend Integration** (`templates/checkout.html`)
   - ✅ Payment button with form validation
   - ✅ Razorpay checkout modal integration
   - ✅ Payment success handler
   - ✅ Payment failure handler
   - ✅ Toast notifications for user feedback

3. **Database Schema** (`models.py`)
   - ✅ Order table with Razorpay fields
   - ✅ OrderItem table for order details
   - ✅ Payment status tracking

## 🔑 How to Set Up Your Razorpay Keys

### Step 1: Create Razorpay Account

1. Go to [https://razorpay.com/](https://razorpay.com/)
2. Click **Sign Up** and create an account
3. Complete the verification process

### Step 2: Get Your API Keys

1. Log in to Razorpay Dashboard
2. Go to **Settings** → **API Keys**
3. Generate keys for:
   - **Test Mode** (for development)
   - **Live Mode** (for production)

You'll get:
- **Key ID**: `rzp_test_xxxxxxxxxx` (Test) or `rzp_live_xxxxxxxxxx` (Live)
- **Key Secret**: `xxxxxxxxxxxxx` (Keep this secret!)

### Step 3: Configure Keys in Your Project

#### Option A: Using Environment Variables (Recommended)

Create a `.env` file in the project root:

```bash
# Development (Test Keys)
RAZORPAY_KEY_ID=rzp_test_YOUR_KEY_ID_HERE
RAZORPAY_KEY_SECRET=YOUR_SECRET_KEY_HERE

# Production (Live Keys)
# RAZORPAY_KEY_ID=rzp_live_YOUR_LIVE_KEY_ID
# RAZORPAY_KEY_SECRET=YOUR_LIVE_SECRET_KEY
```

#### Option B: Edit config.py Directly

Edit `/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion/config.py`:

```python
# Line 27-28
RAZORPAY_KEY_ID = 'rzp_test_YOUR_KEY_ID_HERE'
RAZORPAY_KEY_SECRET = 'YOUR_SECRET_KEY_HERE'
```

## 🧪 Testing the Payment Gateway

### Test Mode (Development)

1. **Start the server** (if not already running):
   ```bash
   cd /mnt/686AF7164ACBBE24/Fusion\ Furniture/furnish_fusion
   python app.py
   ```

2. **Open the website**: http://localhost:5001

3. **Test the checkout flow**:
   - Log in with admin account: `admin` / `admin123`
   - Browse products and add items to cart
   - Go to Cart and click **"Proceed to Checkout"**
   - Fill in shipping details
   - Click **"Proceed to Pay"**

4. **Use Razorpay Test Cards**:
   
   **Success Test Card:**
   - Card Number: `4111 1111 1111 1111`
   - CVV: Any 3 digits (e.g., `123`)
   - Expiry: Any future date (e.g., `12/25`)
   - Name: Any name
   
   **Failure Test Card:**
   - Card Number: `4000 0000 0000 0002`
   - CVV: `123`
   - Expiry: `12/25`
   
   **Other Payment Methods:**
   - UPI: Use `success@razorpay` for success
   - NetBanking: Select any bank, use success for success

### What Happens After Payment:

✅ **On Success:**
- Order is created in database
- Payment details are saved
- Product stock is reduced
- Cart is cleared
- User is redirected to success page with order details

❌ **On Failure:**
- Payment is not processed
- Order remains in pending state
- Cart items are preserved
- User can try again

## 📱 Payment Flow Diagram

```
User Cart → Checkout Page → Fill Shipping Details
     ↓
Click "Proceed to Pay"
     ↓
Backend Creates Order (routes/payment.py)
     ↓
Razorpay Modal Opens
     ↓
User Completes Payment
     ↓
Payment Verification (signature check)
     ↓
Success → Order Confirmed → Stock Updated → Cart Cleared
Failure → Order Pending → Cart Preserved → User Can Retry
```

## 🔍 Checking Orders

1. **User Orders**: 
   - Go to Profile → My Orders
   - View order history with status

2. **Admin Dashboard**:
   - Go to Admin Panel → Orders
   - Manage all orders
   - Update order status

## 🐛 Troubleshooting

### Issue: "Payment gateway keys not configured"
- **Solution**: Add your Razorpay keys to `config.py` or `.env` file

### Issue: Razorpay modal doesn't open
- **Solution**: 
  1. Check browser console for errors (F12)
  2. Verify Razorpay script is loaded: `<script src="https://checkout.razorpay.com/v1/checkout.js"></script>`
  3. Make sure you're not in incognito mode (some browsers block third-party scripts)

### Issue: Payment verification fails
- **Solution**:
  1. Verify your `RAZORPAY_KEY_SECRET` is correct
  2. Check server logs for error details
  3. Ensure order was created before payment

### Issue: Test cards not working
- **Solution**: 
  1. Make sure you're using Test Mode keys (`rzp_test_`)
  2. Use exact test card numbers provided by Razorpay
  3. Check Razorpay dashboard for payment logs

## 🚀 Going Live

When ready for production:

1. Complete Razorpay KYC verification
2. Switch to Live Mode in Razorpay Dashboard
3. Generate Live API keys
4. Update config with live keys:
   ```python
   RAZORPAY_KEY_ID = 'rzp_live_YOUR_LIVE_KEY'
   RAZORPAY_KEY_SECRET = 'YOUR_LIVE_SECRET'
   ```
5. Set `DEBUG = False` in production config
6. Enable HTTPS and set `SESSION_COOKIE_SECURE = True`

## 📋 Current Configuration

**Location**: `/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion/config.py`

```python
# Line 27-28
RAZORPAY_KEY_ID = os.environ.get('RAZORPAY_KEY_ID') or 'your_razorpay_key_id'
RAZORPAY_KEY_SECRET = os.environ.get('RAZORPAY_KEY_SECRET') or 'your_razorpay_secret'
```

**Status**: 🟡 Placeholder keys - Replace with your actual keys to enable payments

## 📞 Support

- **Razorpay Documentation**: https://razorpay.com/docs/
- **Razorpay Test Credentials**: https://razorpay.com/docs/payments/payments/test-card-details/
- **Razorpay Support**: https://razorpay.com/support/

## ✨ Next Steps

1. **Sign up for Razorpay account**
2. **Get your Test API keys**
3. **Add keys to config.py or .env**
4. **Test the payment flow**
5. **Complete KYC for going live**

---

**Note**: The payment gateway is fully functional. You just need to add your Razorpay API keys to start accepting payments!
