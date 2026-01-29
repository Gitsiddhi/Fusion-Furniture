#!/bin/bash

# Furnish Fusion Server Startup Script
# This script sets up AWS credentials and starts the Flask server

cd "/mnt/686AF7164ACBBE24/Fusion Furniture/furnish_fusion"

# Export AWS credentials (set these in your environment or uncomment and add your credentials)
# export AWS_ACCESS_KEY_ID='your-access-key-id'
# export AWS_SECRET_ACCESS_KEY='your-secret-access-key'
export AWS_REGION='eu-north-1'

# Kill any existing server process
echo "Stopping any existing server..."
pkill -f "python3 app.py" 2>/dev/null
sleep 2

# Start the server
echo "Starting Furnish Fusion server..."
nohup python3 app.py > server.log 2>&1 &

# Wait for server to start
sleep 5

# Check if server is running
if pgrep -f "python3 app.py" > /dev/null; then
    echo "✅ Server started successfully!"
    echo "   - Local: http://127.0.0.1:5001"
    echo "   - Network: http://192.168.29.198:5001"
    echo ""
    echo "Server logs: tail -f server.log"
else
    echo "❌ Server failed to start. Check server.log for errors."
    tail -20 server.log
fi
