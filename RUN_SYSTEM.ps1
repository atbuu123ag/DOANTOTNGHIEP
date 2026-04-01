#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Deepfake Detection System - Quick Start
    Run the complete project with one command
#>

# Set error action
$ErrorActionPreference = "Continue"

# Get script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectDir = $ScriptDir

# Colors
$Green = "`e[32m"
$Yellow = "`e[33m"
$Cyan = "`e[36m"
$Red = "`e[31m"
$Reset = "`e[0m"

Write-Host ""
Write-Host "$Green========================================$Reset"
Write-Host "$Cyan Deepfake Detection System - Quick Start $Reset"
Write-Host "$Green========================================$Reset"
Write-Host ""

# Python path
$PythonPath = Join-Path $ProjectDir ".venv\Scripts\python.exe"

# Check Python
Write-Host "$Cyan [1/4] Checking Python installation...$Reset"
if (-not (Test-Path $PythonPath)) {
    Write-Host "$Red ERROR: Python not found at $PythonPath $Reset"
    Write-Host "$Yellow Please ensure virtual environment is set up $Reset"
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "$Green OK: Python found $Reset"
Write-Host ""

# Check Model
Write-Host "$Cyan [2/4] Checking trained model...$Reset"
$ModelPath = Join-Path $ProjectDir "deepfake_detector\models\efficientnet_model.h5"
if (-not (Test-Path $ModelPath)) {
    Write-Host "$Yellow WARNING: Model file not found $Reset"
    Write-Host "$Yellow Location: $ModelPath $Reset"
    $response = Read-Host "Train model first or continue? (Y/N)"
    if ($response -ne "Y") {
        exit 1
    }
} else {
    $ModelSize = (Get-Item $ModelPath).Length / 1024 / 1024
    Write-Host "$Green OK: Model found ($([math]::Round($ModelSize, 2)) MB) $Reset"
}
Write-Host ""

# Check Dataset
Write-Host "$Cyan [3/4] Checking dataset structure...$Reset"
$DatasetPath = Join-Path $ProjectDir "Dataset"
if (-not (Test-Path "$DatasetPath\Train\Real")) {
    Write-Host "$Yellow WARNING: Dataset folder not properly structured $Reset"
} else {
    Write-Host "$Green OK: Dataset structure found $Reset"
}
Write-Host ""

# Start services
Write-Host "$Cyan [4/4] Starting services...$Reset"
Write-Host ""

$BackendPath = Join-Path $ProjectDir "deepfake_detector\backend"
$FrontendPath = Join-Path $ProjectDir "deepfake_detector\frontend"

# Start Backend
Write-Host "$Green Starting Backend Server on http://localhost:5000 $Reset"
Start-Process powershell -ArgumentList "-NoExit -Command `"cd '$BackendPath'; & '$PythonPath' app.py`"" -WindowStyle Normal

# Wait
Start-Sleep -Seconds 3

# Start Frontend
Write-Host "$Green Starting Frontend Server on http://localhost:8000 $Reset"
Start-Process powershell -ArgumentList "-NoExit -Command `"cd '$FrontendPath'; & '$PythonPath' -m http.server 8000`"" -WindowStyle Normal

# Wait
Start-Sleep -Seconds 2

# Open browser
Write-Host "$Green Opening browser... $Reset"
$IndexPath = Join-Path $ProjectDir "deepfake_detector\frontend\index.html"
if (Test-Path $IndexPath) {
    Start-Process $IndexPath
} else {
    Start-Process "http://localhost:8000"
}

Write-Host ""
Write-Host "$Green========================================$Reset"
Write-Host "$Cyan SUCCESS: System Started! $Reset"
Write-Host "$Green========================================$Reset"
Write-Host ""
Write-Host "$Cyan Available URLs: $Reset"
Write-Host "  Backend API: http://localhost:5000"
Write-Host "  Frontend:    http://localhost:8000"
Write-Host "  Direct File: Open deepfake_detector/frontend/index.html"
Write-Host ""
Write-Host "$Yellow Important: $Reset"
Write-Host "  - Do NOT close the terminal windows"
Write-Host "  - Use Ctrl+C in terminals to stop services"
Write-Host "  - Browser should open automatically"
Write-Host ""
Write-Host "$Cyan Next Steps: $Reset"
Write-Host "  1. Upload an image (JPG/PNG)"
Write-Host "  2. Click 'Analyze Image'"
Write-Host "  3. View prediction result"
Write-Host ""
Write-Host "$Green System is ready to use! $Reset"
Write-Host ""

Read-Host "Press Enter to continue"
