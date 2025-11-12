# PowerShell script to restart the backend server
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Restarting SmartFlow AI Backend Server" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""

# Check if backend is running on port 8000
Write-Host "Checking if backend is running on port 8000..." -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/" -TimeoutSec 2 -ErrorAction Stop
    Write-Host "[INFO] Backend is currently running" -ForegroundColor Yellow
    Write-Host "[INFO] Stopping existing backend processes..." -ForegroundColor Yellow
    
    # Find processes using port 8000 (Windows)
    $processes = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique
    if ($processes) {
        foreach ($pid in $processes) {
            try {
                Stop-Process -Id $pid -Force -ErrorAction Stop
                Write-Host "  [OK] Stopped process $pid" -ForegroundColor Green
            } catch {
                Write-Host "  [WARNING] Could not stop process $pid" -ForegroundColor Yellow
            }
        }
    }
    
    # Wait a moment for processes to stop
    Start-Sleep -Seconds 2
} catch {
    Write-Host "[INFO] Backend is not running" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Starting backend server with new configuration..." -ForegroundColor Cyan
Write-Host ""

# Start the backend server in the background
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Start uvicorn in a new window so user can see the logs
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$scriptPath'; python run_server.py"

Write-Host "[OK] Backend server started in a new window" -ForegroundColor Green
Write-Host ""
Write-Host "Waiting for server to start..." -ForegroundColor Cyan
Start-Sleep -Seconds 3

# Test if server is responding
Write-Host "Testing server connection..." -ForegroundColor Cyan
try {
    $testResponse = Invoke-WebRequest -Uri "http://127.0.0.1:8000/" -TimeoutSec 5 -ErrorAction Stop
    Write-Host "[SUCCESS] Backend server is running and responding!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Server is ready at: http://127.0.0.1:8000" -ForegroundColor Green
    Write-Host "API docs available at: http://127.0.0.1:8000/docs" -ForegroundColor Green
} catch {
    Write-Host "[WARNING] Server may still be starting up..." -ForegroundColor Yellow
    Write-Host "  Please check the server window for any errors" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Backend server restart complete!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green

