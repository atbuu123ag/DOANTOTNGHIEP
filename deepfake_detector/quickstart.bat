@echo off
REM Quick Start Script for Windows

echo.
echo ========================================
echo Deepfake Detection System - Quick Start
echo ========================================
echo.

echo Choose an option:
echo 1. Setup Dataset Structure
echo 2. Train Model
echo 3. Start Backend Server
echo 4. Run API Tests
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    cd /d "%~dp0\deepfake_detector\models"
    python dataset_utils.py
) else if "%choice%"=="2" (
    echo.
    cd /d "%~dp0"
    call train_model.bat
) else if "%choice%"=="3" (
    echo.
    cd /d "%~dp0"
    call start_backend.bat
) else if "%choice%"=="4" (
    echo.
    cd /d "%~dp0\deepfake_detector\backend"
    python test_api.py
    pause
) else if "%choice%"=="5" (
    exit /b 0
) else (
    echo Invalid choice
    pause
)

pause
goto start
