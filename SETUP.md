# Furnish Fusion - Installation & Setup

## Quick Start

### 1. Install Dependencies
```bash
cd furnish_fusion
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 3. Initialize Database
```bash
# The database will be created automatically on first run
# Or manually create it:
python -c "from app import create_app; from models import db; app = create_app(); app.app_context().push(); db.create_all(); print('Database created!')"
```

### 4. Create Admin User
```bash
python create_admin.py
```

### 5. Add Sample Products (Optional)
```bash
python seed_data.py
```

### 6. Run Application
```bash
python app.py
```

Visit: http://localhost:5001

## Default Credentials

**Admin Login:**
- Username: `admin`
- Password: `admin123`

**Important:** Change the password after first login!

## Project Structure
```
furnish_fusion/
├── app.py                 # Application entry point
├── config.py              # Configuration settings
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── create_admin.py        # Admin user creation script
├── seed_data.py          # Sample data population
├── .env.example          # Environment variables template
├── routes/               # Application routes
│   ├── __init__.py
│   ├── views.py         # Main views
│   ├── auth.py          # Authentication
│   ├── cart.py          # Shopping cart
│   ├── payment.py       # Payment & orders
│   └── admin.py         # Admin panel
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── products.html
│   ├── product_detail.html
│   ├── cart.html
│   ├── checkout.html
│   ├── profile.html
│   ├── my_orders.html
│   ├── order_detail.html
│   ├── payment_success.html
│   ├── about.html
│   ├── contact.html
│   ├── admin/          # Admin templates
│   │   ├── dashboard.html
│   │   ├── products.html
│   │   ├── add_product.html
│   │   ├── edit_product.html
│   │   ├── orders.html
│   │   └── order_detail.html
│   └── errors/         # Error pages
│       ├── 404.html
│       └── 500.html
└── static/             # Static files
    ├── css/
    │   └── style.css
    ├── js/
    │   └── main.js
    └── images/
```

## Common Issues

### Port Already in Use
```bash
# If port 5001 is in use, change it in app.py:
app.run(debug=True, host='0.0.0.0', port=5002)
```

### Database Connection Error
- Check your DATABASE_URL in .env
- For SQLite (default), no setup needed
- For MySQL, ensure server is running

### AWS S3 Upload Failing
- Verify AWS credentials in .env
- Check S3 bucket permissions
- Ensure bucket exists in specified region

### Razorpay Payment Not Working
- Using test API keys? Use test cards
- Verify API keys in .env
- Check Razorpay dashboard for errors

## Development vs Production

### Development (default)
- Uses SQLite database
- Debug mode enabled
- Detailed error messages

### Production
```python
# In app.py, change:
app = create_app('production')

# Update .env:
FLASK_ENV=production
DATABASE_URL=mysql+pymysql://...
```

## Testing

### Test Payment (Razorpay Test Mode)
- Card: 4111 1111 1111 1111
- Expiry: Any future date
- CVV: Any 3 digits
- Name: Any name

## Support

For detailed documentation, see README.md

**Happy Coding! 🚀**
