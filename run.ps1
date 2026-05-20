# Windows Infrastructure Check Orchestrator
# This script automates virtual environment activation and executes the check suite.

$PSScriptRoot = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
Set-Location -Path $PSScriptRoot

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   Windows Check and Reporting Framework Orchestrator     " -ForegroundColor Yellow
Write-Host "==========================================================" -ForegroundColor Cyan

# 1. Check for Virtual Environment
$venvPath = Join-Path -Path $PSScriptRoot -ChildPath ".venv"
$activatePath = Join-Path -Path $venvPath -ChildPath "Scripts\Activate.ps1"

if (Test-Path -Path $activatePath) {
    Write-Host "[*] Activating Python Virtual Environment..." -ForegroundColor Gray
    . $activatePath
} else {
    Write-Host "[!] Virtual environment (.venv) not found at standard path." -ForegroundColor Yellow
    Write-Host "[*] Proceeding with system-wide python/pytest..." -ForegroundColor Gray
}

# 2. Run Pytest
# -s allows raw stdout/stderr printing (critical to display the beautiful Rich console tables!)
# -v makes test results verbose
# -ra prints summary of all tests except passed
Write-Host "[*] Executing Infrastructure Checks via Pytest..." -ForegroundColor Gray
Write-Host ""

pytest -s -v

Write-Host ""
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   Infrastructure Check Completed                         " -ForegroundColor Yellow
Write-Host "==========================================================" -ForegroundColor Cyan
