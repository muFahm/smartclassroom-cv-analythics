<#
.SYNOPSIS
    Smart Classroom - Start Django Web Server (Windows Native)
.DESCRIPTION
    Mengaktifkan virtual environment Windows, lalu menjalankan Django runserver.
    Semua output (stdout + stderr) di-redirect ke file django_terminal.log
    agar bisa di-debug dari WSL.
.NOTES
    Author  : Smart Classroom Team
    Version : 1.0
#>

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Smart Classroom - Django Web Server" -ForegroundColor Cyan
Write-Host "  Starting..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Path ke virtual environment Windows
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$VenvPath = Join-Path $ProjectRoot "wsvenv-win"
$ActivateScript = Join-Path $VenvPath "Scripts\Activate.ps1"

# Log file
$LogFile = Join-Path $ProjectRoot "django_terminal.log"

Write-Host "Project Root : $ProjectRoot" -ForegroundColor Yellow
Write-Host "Virtual Env  : $VenvPath" -ForegroundColor Yellow
Write-Host "Log File     : $LogFile" -ForegroundColor Yellow
Write-Host ""

# Check virtual environment exists
if (-not (Test-Path $ActivateScript)) {
    Write-Host "[ERROR] Virtual environment tidak ditemukan di:" -ForegroundColor Red
    Write-Host "        $ActivateScript" -ForegroundColor Red
    Write-Host "        Jalankan: python -m venv wsvenv-win" -ForegroundColor Yellow
    pause
    exit 1
}

# Activate virtual environment
Write-Host "[INFO] Mengaktifkan virtual environment..." -ForegroundColor Green
. $ActivateScript

# Verify Python
$pythonVersion = python --version
Write-Host "[INFO] Python: $pythonVersion" -ForegroundColor Green

# Run Django server with log redirect
Write-Host "[INFO] Menjalankan Django runserver di port 8000..." -ForegroundColor Green
Write-Host "[INFO] Log sedang ditulis ke: django_terminal.log" -ForegroundColor Green
Write-Host "[INFO] Tekan Ctrl+C untuk menghentikan server." -ForegroundColor Yellow
Write-Host ""

# Redirect both stdout and stderr to log file AND show in console
python manage.py runserver 0.0.0.0:8000 --noreload *>&1 | Tee-Object -FilePath $LogFile

# If we get here, server stopped
Write-Host ""
Write-Host "[INFO] Server dihentikan." -ForegroundColor Yellow
pause