#!/bin/bash

# ========================================
# Deepfake Detection System - Quick Start
# ========================================
# Run the complete project with one command

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$SCRIPT_DIR"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RED='\033[0;31m'
NC='\033[0m' # No Color

clear
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${CYAN} Deepfake Detection System - Quick Start ${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

# Python path
PYTHON_PATH="$PROJECT_DIR/.venv/bin/python"

# Check Python
echo -e "${CYAN}[1/4] Checking Python installation...${NC}"
if [ ! -f "$PYTHON_PATH" ]; then
    echo -e "${RED}ERROR: Python not found at $PYTHON_PATH${NC}"
    echo -e "${YELLOW}Please ensure virtual environment is set up${NC}"
    read -p "Press Enter to exit..."
    exit 1
fi
echo -e "${GREEN}OK: Python found${NC}"
echo ""

# Check Model
echo -e "${CYAN}[2/4] Checking trained model...${NC}"
MODEL_PATH="$PROJECT_DIR/deepfake_detector/models/efficientnet_model.h5"
if [ ! -f "$MODEL_PATH" ]; then
    echo -e "${YELLOW}WARNING: Model file not found${NC}"
    echo -e "${YELLOW}Location: $MODEL_PATH${NC}"
    read -p "Train model first or continue? (Y/N): " response
    if [[ ! $response =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    MODEL_SIZE=$(du -m "$MODEL_PATH" | cut -f1)
    echo -e "${GREEN}OK: Model found ($MODEL_SIZE MB)${NC}"
fi
echo ""

# Check Dataset
echo -e "${CYAN}[3/4] Checking dataset structure...${NC}"
DATASET_PATH="$PROJECT_DIR/Dataset"
if [ ! -d "$DATASET_PATH/Train/Real" ]; then
    echo -e "${YELLOW}WARNING: Dataset folder not properly structured${NC}"
else
    echo -e "${GREEN}OK: Dataset structure found${NC}"
fi
echo ""

# Start services
echo -e "${CYAN}[4/4] Starting services...${NC}"
echo ""

BACKEND_PATH="$PROJECT_DIR/deepfake_detector/backend"
FRONTEND_PATH="$PROJECT_DIR/deepfake_detector/frontend"

# Start Backend
echo -e "${GREEN}Starting Backend Server on http://localhost:5000${NC}"
(cd "$BACKEND_PATH" && "$PYTHON_PATH" app.py) &
BACKEND_PID=$!

# Wait
sleep 3

# Start Frontend
echo -e "${GREEN}Starting Frontend Server on http://localhost:8000${NC}"
(cd "$FRONTEND_PATH" && "$PYTHON_PATH" -m http.server 8000) &
FRONTEND_PID=$!

# Wait
sleep 2

# Open browser
echo -e "${GREEN}Opening browser...${NC}"
INDEX_PATH="$PROJECT_DIR/deepfake_detector/frontend/index.html"

if [ -f "$INDEX_PATH" ]; then
    # Try different browsers
    if command -v xdg-open &> /dev/null; then
        xdg-open "$INDEX_PATH" &
    elif command -v open &> /dev/null; then
        open "$INDEX_PATH" &
    elif command -v firefox &> /dev/null; then
        firefox "$INDEX_PATH" &
    elif command -v chrome &> /dev/null; then
        chrome "http://localhost:8000" &
    fi
else
    if command -v xdg-open &> /dev/null; then
        xdg-open "http://localhost:8000" &
    elif command -v open &> /dev/null; then
        open "http://localhost:8000" &
    fi
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${CYAN} SUCCESS: System Started! ${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${CYAN}Available URLs:${NC}"
echo "  Backend API: http://localhost:5000"
echo "  Frontend:    http://localhost:8000"
echo "  Direct File: Open deepfake_detector/frontend/index.html"
echo ""
echo -e "${YELLOW}Important:${NC}"
echo "  - Keep this terminal open"
echo "  - Press Ctrl+C to stop services"
echo "  - Browser should open automatically"
echo ""
echo -e "${CYAN}Next Steps:${NC}"
echo "  1. Upload an image (JPG/PNG)"
echo "  2. Click 'Analyze Image'"
echo "  3. View prediction result"
echo ""
echo -e "${GREEN}System is ready to use!${NC}"
echo ""

# Wait for user interrupt
wait

# Cleanup
kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
