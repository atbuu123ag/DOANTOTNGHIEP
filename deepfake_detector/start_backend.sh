#!/bin/bash

# Start Deepfake Detection System

echo ""
echo "========================================"
echo "Deepfake Image Detection System - MVP"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "[ERROR] Python is not installed or not in PATH"
    exit 1
fi

echo "[INFO] Python found"
echo ""

# Navigate to backend folder
cd "$(dirname "$0")/deepfake_detector/backend"

# Check if requirements are installed
echo "[INFO] Checking dependencies..."
python -m pip show flask > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "[INFO] Installing requirements..."
    python -m pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install requirements"
        exit 1
    fi
fi

echo ""
echo "[INFO] Dependencies ready"
echo "[INFO] Starting Flask backend server..."
echo ""
echo "Server will run at: http://localhost:5000"
echo "API endpoint: http://localhost:5000/api/predict"
echo ""
echo "Open frontend/index.html in your browser to use the system"
echo ""

# Run Flask app
python app.py
