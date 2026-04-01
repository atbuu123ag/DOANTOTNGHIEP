#!/bin/bash

# Train Deepfake Detection Model

echo ""
echo "========================================"
echo "Deepfake Model Training"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "[ERROR] Python is not installed or not in PATH"
    exit 1
fi

echo "[INFO] Python found"
echo ""

# Navigate to models folder
cd "$(dirname "$0")/deepfake_detector/models"

# Check if requirements are installed
echo "[INFO] Checking dependencies..."
python -m pip show tensorflow > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "[INFO] Installing requirements..."
    python -m pip install tensorflow keras pillow numpy scikit-learn matplotlib
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install requirements"
        exit 1
    fi
fi

echo ""
echo "[INFO] Dependencies ready"
echo "[INFO] Starting model training..."
echo ""
echo "Training will use images from: ../Dataset"
echo "Model will be saved as: efficientnet_model.h5"
echo ""

# Run training script
python train.py
