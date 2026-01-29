#!/bin/bash
clear
echo "╔════════════════════════════════════════════════════════════╗"
echo "║        🏠 Furnish Fusion - Quick Start Setup               ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "This script will set up your MySQL database and admin user."
echo ""
echo "⚠️  You will need your MySQL root password."
echo "   (If you don't have one, just press Enter when asked)"
echo ""
read -p "Press Enter to continue or Ctrl+C to cancel..."
echo ""

# Run the complete setup
python3 complete_setup.py

# Check if setup was successful
if [ $? -eq 0 ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║                  🎉 Setup Successful!                      ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "Next steps:"
    echo "  1. Run the application:  python3 app.py"
    echo "  2. Open browser:        http://localhost:5001"
    echo "  3. Admin login:         admin / admin123"
    echo ""
    read -p "Would you like to start the application now? (y/n): " start_app
    if [[ $start_app =~ ^[Yy]$ ]]; then
        echo ""
        echo "Starting Furnish Fusion..."
        echo "Access it at: http://localhost:5001"
        echo ""
        python3 app.py
    fi
else
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║              ⚠️  Setup encountered errors                  ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "Troubleshooting steps:"
    echo "  1. Make sure MySQL is running:  sudo systemctl start mysql"
    echo "  2. Test connection:            python3 test_mysql_connection.py"
    echo "  3. Check the error messages above"
    echo ""
fi
