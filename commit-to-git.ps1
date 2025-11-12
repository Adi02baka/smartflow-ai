# SmartFlow AI - Git Commit Script
# Run this script after installing Git to commit all code to repository

Write-Host "=== SmartFlow AI - Git Repository Setup ===" -ForegroundColor Green
Write-Host ""

# Check if git is available
try {
    $gitVersion = git --version 2>&1
    Write-Host "Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Git is not installed or not in PATH!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Git first:" -ForegroundColor Yellow
    Write-Host "  1. Download from: https://git-scm.com/download/win" -ForegroundColor Cyan
    Write-Host "  2. Or use GitHub Desktop: https://desktop.github.com/" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "After installing, restart PowerShell and run this script again." -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Step 1: Initializing Git repository..." -ForegroundColor Yellow
if (Test-Path ".git") {
    Write-Host "Git repository already initialized." -ForegroundColor Green
} else {
    git init
    Write-Host "Git repository initialized." -ForegroundColor Green
}

Write-Host ""
Write-Host "Step 2: Configuring Git user (if not already set)..." -ForegroundColor Yellow
$userName = git config user.name 2>$null
$userEmail = git config user.email 2>$null

if (-not $userName) {
    Write-Host "Git user name not set. Please enter your name:" -ForegroundColor Yellow
    $name = Read-Host "Your name"
    if ($name) {
        git config user.name $name
        Write-Host "User name set to: $name" -ForegroundColor Green
    }
}

if (-not $userEmail) {
    Write-Host "Git user email not set. Please enter your email:" -ForegroundColor Yellow
    $email = Read-Host "Your email"
    if ($email) {
        git config user.email $email
        Write-Host "User email set to: $email" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Step 3: Adding all files to staging..." -ForegroundColor Yellow
git add .
Write-Host "Files added to staging." -ForegroundColor Green

Write-Host ""
Write-Host "Step 4: Creating initial commit..." -ForegroundColor Yellow
$commitMessage = @"
Initial commit: SmartFlow AI - Self-Learning Playlist System

Features:
- Full-stack music playback app with invisible feedback logging
- Convex database integration for playlist management
- AI-powered playlist arrangement with before/after comparison
- Background worker for automatic model retraining
- React frontend with Spotify integration
- FastAPI backend with LLM integration (Ollama/OpenAI)
- Self-learning system that improves from user feedback
"@

git commit -m $commitMessage

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✓ Successfully committed all code to Git repository!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Repository Status:" -ForegroundColor Yellow
    git status --short
    Write-Host ""
    Write-Host "To push to a remote repository (GitHub/GitLab):" -ForegroundColor Yellow
    Write-Host "  1. Create a repository on GitHub/GitLab" -ForegroundColor Cyan
    Write-Host "  2. Run: git remote add origin <your-repo-url>" -ForegroundColor Cyan
    Write-Host "  3. Run: git push -u origin main" -ForegroundColor Cyan
} else {
    Write-Host ""
    Write-Host "ERROR: Commit failed. Check the error message above." -ForegroundColor Red
    Write-Host "You may need to configure git user.name and user.email first." -ForegroundColor Yellow
}

