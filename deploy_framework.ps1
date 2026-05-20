param (
    [Parameter(Mandatory=$true, HelpMessage="Absolute path to the target PyCharm project directory.")]
    [string]$TargetProjectPath
)

$PSScriptRoot = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
Set-Location -Path $PSScriptRoot

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "      Windows Check Framework Auto-Deployer               " -ForegroundColor Yellow
Write-Host "==========================================================" -ForegroundColor Cyan

# 1. Resolve and Validate Target Directory
$targetPath = [System.IO.Path]::GetFullPath($TargetProjectPath)

if (-not (Test-Path -Path $targetPath -PathType Container)) {
    Write-Host "[!] Error: Target directory '$targetPath' does not exist." -ForegroundColor Red
    exit 1
}

Write-Host "[*] Target Project: $targetPath" -ForegroundColor Gray

# 2. Define Directories and Files to Copy
$dirsToCopy = @("powershell", "src", "tests")
$filesToCopy = @("pyproject.toml", "run.ps1")

# 3. Create Directories and Copy Core Framework Files
foreach ($dir in $dirsToCopy) {
    $srcDir = Join-Path -Path $PSScriptRoot -ChildPath $dir
    $destDir = Join-Path -Path $targetPath -ChildPath $dir
    
    Write-Host "[*] Deploying directory: $dir..." -ForegroundColor Gray
    if (-not (Test-Path -Path $destDir)) {
        New-Item -ItemType Directory -Path $destDir -Force | Out-Null
    }
    Copy-Item -Path "$srcDir\*" -Destination $destDir -Recurse -Force
}

foreach ($file in $filesToCopy) {
    $srcFile = Join-Path -Path $PSScriptRoot -ChildPath $file
    $destFile = Join-Path -Path $targetPath -ChildPath $file
    
    Write-Host "[*] Copying file: $file..." -ForegroundColor Gray
    Copy-Item -Path $srcFile -Destination $destFile -Force
}

# 4. Merge or Create requirements.txt
$reqSrc = Join-Path -Path $PSScriptRoot -ChildPath "requirements.txt"
$reqDest = Join-Path -Path $targetPath -ChildPath "requirements.txt"

if (Test-Path -Path $reqDest) {
    Write-Host "[*] Merging requirements.txt..." -ForegroundColor Gray
    $existingReqs = Get-Content -Path $reqDest
    $newReqs = Get-Content -Path $reqSrc
    
    foreach ($req in $newReqs) {
        $cleanReq = $req.Split('>')[0].Split('=')[0].Trim()
        if (-not ($existingReqs -match "^$cleanReq")) {
            Add-Content -Path $reqDest -Value $req
        }
    }
} else {
    Write-Host "[*] Creating requirements.txt..." -ForegroundColor Gray
    Copy-Item -Path $reqSrc -Destination $reqDest -Force
}

# 5. Merge or Create .gitignore
$gitSrc = Join-Path -Path $PSScriptRoot -ChildPath ".gitignore"
$gitDest = Join-Path -Path $targetPath -ChildPath ".gitignore"

if (Test-Path -Path $gitDest) {
    Write-Host "[*] Merging .gitignore rules..." -ForegroundColor Gray
    $existingRules = Get-Content -Path $gitDest
    $newRules = Get-Content -Path $gitSrc
    
    foreach ($rule in $newRules) {
        if ($rule.Trim() -and -not ($existingRules -contains $rule.Trim())) {
            Add-Content -Path $gitDest -Value $rule
        }
    }
} else {
    Write-Host "[*] Creating .gitignore..." -ForegroundColor Gray
    Copy-Item -Path $gitSrc -Destination $gitDest -Force
}

# 6. Optional Dependency Installation in Target Venv
$targetVenv = Join-Path -Path $targetPath -ChildPath ".venv"
$targetPip = Join-Path -Path $targetVenv -ChildPath "Scripts\pip.exe"

if (Test-Path -Path $targetPip) {
    Write-Host ""
    Write-Host "[*] Found local virtual environment in target project." -ForegroundColor Gray
    Write-Host "[*] Installing Python check dependencies (pytest, rich, pytest-html) into target .venv..." -ForegroundColor Gray
    
    & $targetPip install -r $reqDest
} else {
    Write-Host ""
    Write-Host "[!] Note: No local .venv found in target project. Make sure to run 'pip install pytest rich pytest-html' in that project's environment." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   Framework Deployed Successfully to Target Project!      " -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Cyan
