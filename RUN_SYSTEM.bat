@echo off
REM ========================================
REM Deepfake Detection System - Quick Start
REM ========================================
REM This script starts the complete system with one click

setlocal enabledelayexpansion

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
set PROJECT_DIR=%SCRIPT_DIR%

REM Color codes
set RESET=[0m
set GREEN=[32m
set YELLOW=[33m
set RED=[31m
set CYAN=[36m

cls
echo.
echo %GREEN%========================================%RESET%
echo %CYAN%Deepfake Detection System - Quick Start%RESET%
echo %GREEN%========================================%RESET%
echo.

REM Check Python
echo %CYAN%[1/4] Checking Python installation...%RESET%
set PYTHON_PATH=%PROJECT_DIR%.venv\Scripts\python.exe
if not exist "%PYTHON_PATH%" (
    echo %RED%ERROR: Python not found at %PYTHON_PATH%%RESET%
    echo %YELLOW%Please ensure virtual environment is set up%RESET%
    pause
    exit /b 1
)
echo %GREEN%OK: Python found%RESET%
echo.

REM Check if trained model exists
echo %CYAN%[2/4] Checking trained model...%RESET%
set MODEL_PATH=%PROJECT_DIR%deepfake_detector\models\efficientnet_model.h5
if not exist "%MODEL_PATH%" (
    echo %YELLOW%WARNING: Model file not found%RESET%
    echo %YELLOW%Location: %MODEL_PATH%%RESET%
    echo %YELLOW%Please train the model first using:
    echo python deepfake_detector/models/train.py%RESET%
    echo.
    choice /C YN /M "Continue anyway? (Y/N)"
    if errorlevel 2 exit /b 1
    if errorlevel 1 goto continue
) else (
    set MODEL_SIZE=0
    for %%A in ("%MODEL_PATH%") do set MODEL_SIZE=%%~zA
    set /A MODEL_SIZE_MB=!MODEL_SIZE! / 1024 / 1024
    echo %GREEN%OK: Model found (!MODEL_SIZE_MB! MB)%RESET%
)
echo.

:continue
REM Check Dataset folder
echo %CYAN%[3/4] Checking dataset structure...%RESET%
set DATASET_PATH=%PROJECT_DIR%Dataset
if not exist "%DATASET_PATH%\Train\Real" (
    echo %YELLOW%WARNING: Dataset folder not properly structured%RESET%
) else (
    echo %GREEN%OK: Dataset structure found%RESET%
)
echo.

REM Start services
echo %CYAN%[4/4] Starting services...%RESET%
echo.

REM Start Backend in new window
echo %GREEN%Starting Backend Server on http://localhost:5000%RESET%
start "Deepfake - Backend Server" cmd /k "cd /d "%PROJECT_DIR%deepfake_detector\backend" && "%PYTHON_PATH%" app.py"

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start Frontend server in new window (optional)
echo %GREEN%Starting Frontend Server on http://localhost:8000%RESET%
start "Deepfake - Frontend Server" cmd /k "cd /d "%PROJECT_DIR%deepfake_detector\frontend" && "%PYTHON_PATH%" -m http.server 8000"

REM Wait for frontend to start
timeout /t 2 /nobreak

REM Open browser
echo %GREEN%Opening browser...%RESET%
timeout /t 1 /nobreak

REM Try to open frontend
if exist "%PROJECT_DIR%deepfake_detector\frontend\index.html" (
    start "" "%PROJECT_DIR%deepfake_detector\frontend\index.html"
) else (
    start http://localhost:8000
)

echo.
echo %GREEN%========================================%RESET%
echo %CYAN%SUCCESS: System Started!%RESET%
echo %GREEN%========================================%RESET%
echo.
echo %CYAN%Available URLs:%RESET%
echo   Backend API: http://localhost:5000
echo   Frontend:    http://localhost:8000
echo   Direct File: Open deepfake_detector/frontend/index.html
echo.
echo %YELLOW%Important:%RESET%
echo   - Do NOT close these terminal windows
echo   - Use Ctrl+C in terminals to stop services
echo   - Browser should open automatically
echo.
echo %CYAN%Next Steps:%RESET%
echo   1. Upload an image (JPG/PNG)
echo   2. Click "Analyze Image"
echo   3. View prediction result
echo.
echo %GREEN%System is ready to use!%RESET%
echo.

REM Keep this window open for information
pause
