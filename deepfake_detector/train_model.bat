@echo off
REM Train Deepfake Detection Model

echo.
echo ========================================
echo Deepfake Model Training
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [INFO] Python found
echo.

REM Navigate to models folder
cd /d "%~dp0\deepfake_detector\models"

REM Check if requirements are installed
echo [INFO] Checking dependencies...
python -m pip show tensorflow >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing requirements...
    python -m pip install tensorflow keras pillow numpy scikit-learn matplotlib
    if errorlevel 1 (
        echo [ERROR] Failed to install requirements
        pause
        exit /b 1
    )
)

echo.
echo [INFO] Dependencies ready
echo [INFO] Starting model training...
echo.
echo Training will use images from: ..\Dataset
echo Model will be saved as: efficientnet_model.h5
echo.

REM Run training script
python train.py
