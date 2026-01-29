#!/bin/bash
# Complete MySQL Setup and Server Start for Furnish Fusion

echo "============================================================"
echo "Furnish Fusion - MySQL Setup & Server Start"
echo "============================================================"

cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"

# Step 1: Setup MySQL Database
echo ""
echo "Step 1: Setting up MySQL Database..."
echo "------------------------------------------------------------"
python3 setup_mysql.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Database setup failed. Please check your MySQL installation."
    exit 1
fi

# Step 2: Initialize Database Tables
echo ""
echo "Step 2: Creating database tables..."
echo "------------------------------------------------------------"
python3 -c "from app import create_app, db; app = create_app('development'); app.app_context().push(); db.create_all(); print('✅ Database tables created successfully!')"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Table creation failed."
    exit 1
fi

# Step 3: Create Admin User
echo ""
echo "Step 3: Creating admin user..."
echo "------------------------------------------------------------"
python3 create_admin.py

# Step 4: Start Server
echo ""
echo "Step 4: Starting Flask server..."
echo "------------------------------------------------------------"
echo ""
echo "✅ All setup completed! Starting server..."
echo ""
echo "🌐 Your application will be available at:"
echo "   Local:   http://127.0.0.1:5001"
echo "   Network: http://192.168.29.198:5001"
echo ""
echo "🔐 Admin Credentials:"
echo "   Username: admin"
echo "   Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo "============================================================"
echo ""

python3 app.py
