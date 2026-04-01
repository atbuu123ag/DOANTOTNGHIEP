#!/bin/bash

# Quick Start Script for Linux/macOS

echo ""
echo "========================================"
echo "Deepfake Detection System - Quick Start"
echo "========================================"
echo ""

while true; do
    echo "Choose an option:"
    echo "1. Setup Dataset Structure"
    echo "2. Train Model"
    echo "3. Start Backend Server"
    echo "4. Run API Tests"
    echo "5. Exit"
    echo ""
    read -p "Enter your choice (1-5): " choice
    
    case $choice in
        1)
            echo ""
            cd "$(dirname "$0")/deepfake_detector/models"
            python dataset_utils.py
            ;;
        2)
            echo ""
            cd "$(dirname "$0")"
            bash train_model.sh
            ;;
        3)
            echo ""
            cd "$(dirname "$0")"
            bash start_backend.sh
            ;;
        4)
            echo ""
            cd "$(dirname "$0")/deepfake_detector/backend"
            python test_api.py
            ;;
        5)
            exit 0
            ;;
        *)
            echo "Invalid choice"
            ;;
    esac
done
