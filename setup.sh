#!/bin/bash

# Furnish Fusion MySQL Setup Script
# This script helps you set up MySQL database for Furnish Fusion

echo "=========================================="
echo "🏠 Furnish Fusion - MySQL Setup Helper"
echo "=========================================="
echo ""

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL is not installed!"
    echo ""
    echo "To install MySQL on Ubuntu/Debian:"
    echo "  sudo apt update"
    echo "  sudo apt install mysql-server"
    echo ""
    exit 1
fi

# Check if MySQL is running
if ! systemctl is-active --quiet mysql && ! systemctl is-active --quiet mysqld; then
    echo "⚠️  MySQL server is not running!"
    echo ""
    echo "Starting MySQL server..."
    sudo systemctl start mysql || sudo systemctl start mysqld
    echo ""
fi

echo "✅ MySQL server is running"
echo ""

# Check if Python dependencies are installed
echo "Checking Python dependencies..."
if ! python3 -c "import pymysql" 2>/dev/null; then
    echo "⚠️  PyMySQL not installed. Installing dependencies..."
    pip install -r requirements.txt
    echo ""
fi

echo "✅ Python dependencies are ready"
echo ""

# Show options
echo "What would you like to do?"
echo ""
echo "  1) Complete Setup (Recommended - Does everything)"
echo "  2) Test MySQL Connection Only"
echo "  3) Create Database and User Only"
echo "  4) Create Admin User Only"
echo "  5) Exit"
echo ""
read -p "Enter your choice (1-5): " choice

case $choice in
    1)
        echo ""
        echo "Starting complete setup..."
        python3 complete_setup.py
        ;;
    2)
        echo ""
        echo "Testing MySQL connection..."
        python3 test_mysql_connection.py
        ;;
    3)
        echo ""
        echo "Creating database and user..."
        python3 setup_mysql.py
        ;;
    4)
        echo ""
        echo "Creating admin user..."
        python3 create_admin.py
        ;;
    5)
        echo "Goodbye!"
        exit 0
        ;;
    *)
        echo "Invalid choice. Please run the script again."
        exit 1
        ;;
esac

echo ""
echo "=========================================="
echo "Done!"
echo "=========================================="
