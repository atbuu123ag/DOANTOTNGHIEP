@echo off
REM Start Deepfake Detection System

echo.
echo ========================================
echo Deepfake Image Detection System - MVP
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

REM Navigate to backend folder
cd /d "%~dp0\deepfake_detector\backend"

REM Check if requirements are installed
echo [INFO] Checking dependencies...
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing requirements...
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install requirements
        pause
        exit /b 1
    )
)

echo.
echo [INFO] Dependencies ready
echo [INFO] Starting Flask backend server...
echo.
echo Server will run at: http://localhost:5000
echo API endpoint: http://localhost:5000/api/predict
echo.
echo Open frontend/index.html in your browser to use the system
echo.

REM Run Flask app (relative to current directory)
python backend/app.py
