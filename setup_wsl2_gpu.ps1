#!/usr/bin/env powershell
# WSL2 GPU Setup Launcher

Write-Host "=== WSL2 GPU Setup Launcher ===" -ForegroundColor Cyan
Write-Host ""

# Check if WSL is installed
$wslCheck = wsl --list --verbose 2>&1
if ($wslCheck -match "Windows Subsystem for Linux is not installed") {
    Write-Host "ERROR: WSL2 is not installed yet." -ForegroundColor Red
    Write-Host "Please restart Windows and wait for WSL2 installation to complete." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "After restart:"
    Write-Host "  1. Open PowerShell as Administrator"
    Write-Host "  2. Run: wsl --install -d Ubuntu-22.04"
    Write-Host "  3. Wait for Ubuntu to install and create a user"
    Write-Host "  4. Then run this script again"
    exit 1
}

Write-Host "WSL2 Status:" -ForegroundColor Green
Write-Host $wslCheck
Write-Host ""

# Copy setup script to WSL accessible location
Write-Host "Copying setup script to WSL..." -ForegroundColor Cyan
Copy-Item -Path "E:\DOANTOTNGHIEP\setup_wsl2_gpu.sh" -Destination "E:\DOANTOTNGHIEP\setup_wsl2_gpu.sh" -Force

# Run setup script in WSL
Write-Host ""
Write-Host "Starting WSL2 GPU setup (this will take 10-15 minutes)..." -ForegroundColor Cyan
Write-Host ""

wsl bash -c "chmod +x /mnt/e/DOANTOTNGHIEP/setup_wsl2_gpu.sh && /mnt/e/DOANTOTNGHIEP/setup_wsl2_gpu.sh"

Write-Host ""
Write-Host "=== Setup Complete ===" -ForegroundColor Green
Write-Host ""
Write-Host "To train with GPU, open WSL2 Ubuntu terminal and run:"
Write-Host "  source /mnt/e/DOANTOTNGHIEP/wsl2_venv/bin/activate"
Write-Host "  cd /mnt/e/DOANTOTNGHIEP"
Write-Host "  python deepfake_detector/models/run_full_train.py"
Write-Host ""
