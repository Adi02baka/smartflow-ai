# PowerShell script to setup Ollama model for SmartFlow AI
# This script checks if Ollama is installed and pulls the required model

Write-Host "============================================================" -ForegroundColor Green
Write-Host "SmartFlow AI - Ollama Model Setup" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Check if Ollama is installed
Write-Host "Checking Ollama installation..." -ForegroundColor Cyan
try {
    $ollamaVersion = ollama --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "[OK] Ollama is installed" -ForegroundColor Green
        Write-Host "Version: $ollamaVersion" -ForegroundColor White
    } else {
        Write-Host "[ERROR] Ollama is not installed or not in PATH" -ForegroundColor Red
        Write-Host ""
        Write-Host "Please install Ollama from: https://ollama.ai/download" -ForegroundColor Yellow
        exit 1
    }
} catch {
    Write-Host "[ERROR] Ollama is not installed or not in PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Ollama from: https://ollama.ai/download" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Read model from .env file
$envFile = Join-Path $PSScriptRoot ".env"
if (Test-Path $envFile) {
    $envContent = Get-Content $envFile
    $modelLine = $envContent | Where-Object { $_ -match "OLLAMA_MODEL=" }
    if ($modelLine) {
        $model = ($modelLine -split "=")[1].Trim()
        Write-Host "Found model in .env: $model" -ForegroundColor Cyan
    } else {
        $model = "mixtral:8x7b"
        Write-Host "Using default model: $model" -ForegroundColor Yellow
    }
} else {
    $model = "mixtral:8x7b"
    Write-Host "No .env file found, using default model: $model" -ForegroundColor Yellow
}

Write-Host ""

# Check if model is available
Write-Host "Checking available models..." -ForegroundColor Cyan
try {
    $models = ollama list 2>&1
    if ($LASTEXITCODE -eq 0) {
        if ($models -match $model) {
            Write-Host "[OK] Model '$model' is already installed!" -ForegroundColor Green
        } else {
            Write-Host "[INFO] Model '$model' is not installed" -ForegroundColor Yellow
            Write-Host ""
            Write-Host "Pulling model '$model'..." -ForegroundColor Cyan
            Write-Host "This may take several minutes depending on your internet connection..." -ForegroundColor Yellow
            Write-Host ""
            
            ollama pull $model
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host ""
                Write-Host "[OK] Model '$model' installed successfully!" -ForegroundColor Green
            } else {
                Write-Host ""
                Write-Host "[ERROR] Failed to pull model '$model'" -ForegroundColor Red
                exit 1
            }
        }
    } else {
        Write-Host "[WARNING] Could not list models, attempting to pull anyway..." -ForegroundColor Yellow
        ollama pull $model
    }
} catch {
    Write-Host "[ERROR] Error checking/pulling model: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Make sure Ollama is running (it should start automatically)" -ForegroundColor White
Write-Host "2. Restart the backend server" -ForegroundColor White
Write-Host "3. Test playlist arrangement in the frontend" -ForegroundColor White
Write-Host ""

