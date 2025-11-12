# Quick Setup Script for Ollama and SmartFlow AI
# This script helps you install Ollama and set up the model

Write-Host "============================================================" -ForegroundColor Green
Write-Host "SmartFlow AI - Ollama Quick Setup" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Step 1: Check if Ollama is installed
Write-Host "Step 1: Checking Ollama installation..." -ForegroundColor Cyan
try {
    $null = Get-Command ollama -ErrorAction Stop
    $version = ollama --version 2>&1
    Write-Host "[OK] Ollama is installed: $version" -ForegroundColor Green
    $ollamaInstalled = $true
} catch {
    Write-Host "[WARNING] Ollama is not installed" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please install Ollama:" -ForegroundColor Cyan
    Write-Host "1. Visit: https://ollama.ai/download" -ForegroundColor White
    Write-Host "2. Download and install the Windows version" -ForegroundColor White
    Write-Host "3. Run this script again after installation" -ForegroundColor White
    Write-Host ""
    $ollamaInstalled = $false
    
    # Offer to open the download page
    $response = Read-Host "Would you like to open the Ollama download page? (Y/N)"
    if ($response -eq "Y" -or $response -eq "y") {
        Start-Process "https://ollama.ai/download"
    }
    
    exit 1
}

Write-Host ""

# Step 2: Read model from .env
Write-Host "Step 2: Reading configuration..." -ForegroundColor Cyan
$envFile = Join-Path $PSScriptRoot ".env"
if (Test-Path $envFile) {
    $envContent = Get-Content $envFile
    $modelLine = $envContent | Where-Object { $_ -match "^OLLAMA_MODEL=" }
    if ($modelLine) {
        $model = ($modelLine -split "=")[1].Trim()
        Write-Host "[OK] Found model in .env: $model" -ForegroundColor Green
    } else {
        $model = "mixtral:8x7b"
        Write-Host "[INFO] Using default model: $model" -ForegroundColor Yellow
    }
} else {
    $model = "mixtral:8x7b"
    Write-Host "[WARNING] No .env file found, using default: $model" -ForegroundColor Yellow
}

Write-Host ""

# Step 3: Check if model is installed
Write-Host "Step 3: Checking if model is installed..." -ForegroundColor Cyan
try {
    $models = ollama list 2>&1
    if ($LASTEXITCODE -eq 0) {
        if ($models -match $model) {
            Write-Host "[OK] Model '$model' is already installed!" -ForegroundColor Green
            $modelInstalled = $true
        } else {
            Write-Host "[INFO] Model '$model' is not installed" -ForegroundColor Yellow
            $modelInstalled = $false
        }
    } else {
        Write-Host "[WARNING] Could not list models" -ForegroundColor Yellow
        $modelInstalled = $false
    }
} catch {
    Write-Host "[ERROR] Error checking models: $_" -ForegroundColor Red
    $modelInstalled = $false
}

Write-Host ""

# Step 4: Install model if needed
if (-not $modelInstalled) {
    Write-Host "Step 4: Installing model '$model'..." -ForegroundColor Cyan
    Write-Host ""
    Write-Host "⚠️  WARNING: This model is large and may take time to download" -ForegroundColor Yellow
    Write-Host "   Model size: ~26GB for mixtral:8x7b" -ForegroundColor Yellow
    Write-Host "   Download time: 10-30 minutes (depending on internet speed)" -ForegroundColor Yellow
    Write-Host ""
    
    $response = Read-Host "Do you want to install '$model' now? (Y/N)"
    if ($response -eq "Y" -or $response -eq "y") {
        Write-Host ""
        Write-Host "Pulling model... This may take a while..." -ForegroundColor Cyan
        ollama pull $model
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "[OK] Model '$model' installed successfully!" -ForegroundColor Green
            $modelInstalled = $true
        } else {
            Write-Host ""
            Write-Host "[ERROR] Failed to install model '$model'" -ForegroundColor Red
            Write-Host "You can try installing it manually: ollama pull $model" -ForegroundColor Yellow
        }
    } else {
        Write-Host ""
        Write-Host "[INFO] Skipping model installation" -ForegroundColor Yellow
        Write-Host "You can install it later with: ollama pull $model" -ForegroundColor White
    }
}

Write-Host ""

# Step 5: Test the setup
if ($modelInstalled) {
    Write-Host "Step 5: Testing setup..." -ForegroundColor Cyan
    Write-Host ""
    
    try {
        # Run the verification script
        $verifyScript = Join-Path $PSScriptRoot "verify_ollama_setup.py"
        if (Test-Path $verifyScript) {
            python $verifyScript
        } else {
            Write-Host "[INFO] Verification script not found, skipping test" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "[WARNING] Could not run verification script" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Setup Summary" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Ollama Installed: $(if ($ollamaInstalled) { '[OK]' } else { '[NOT INSTALLED]' })" -ForegroundColor $(if ($ollamaInstalled) { "Green" } else { "Red" })
Write-Host "Model Installed: $(if ($modelInstalled) { "[OK] $model" } else { "[NOT INSTALLED] $model" })" -ForegroundColor $(if ($modelInstalled) { "Green" } else { "Yellow" })
Write-Host ""

if ($ollamaInstalled -and $modelInstalled) {
    Write-Host "[SUCCESS] Setup complete! 🎉" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "1. Restart your backend server" -ForegroundColor White
    Write-Host "2. Test playlist arrangement in the frontend" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "[INCOMPLETE] Setup not complete" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please complete the missing steps:" -ForegroundColor Cyan
    if (-not $ollamaInstalled) {
        Write-Host "- Install Ollama from https://ollama.ai/download" -ForegroundColor White
    }
    if (-not $modelInstalled) {
        Write-Host "- Install model: ollama pull $model" -ForegroundColor White
    }
    Write-Host ""
}

Write-Host ""

