# Git Repository Setup for SmartFlow AI

## Prerequisites

Git needs to be installed on your system. If it's not installed:

### Option 1: Install Git for Windows
1. Download Git from: https://git-scm.com/download/win
2. Run the installer
3. Restart your terminal/PowerShell

### Option 2: Use GitHub Desktop
1. Download GitHub Desktop from: https://desktop.github.com/
2. It includes Git and provides a GUI interface

## Initialize Git Repository

Once Git is installed, run these commands in your project directory:

```bash
# Initialize git repository
git init

# Configure your git identity (replace with your details)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: SmartFlow AI - Self-Learning Playlist System

- Full-stack music playback app with invisible feedback logging
- Convex database integration for playlist management
- AI-powered playlist arrangement with before/after comparison
- Background worker for automatic model retraining
- React frontend with Spotify integration
- FastAPI backend with LLM integration"

# Check status
git status
```

## Connect to Remote Repository (Optional)

If you want to push to GitHub/GitLab:

```bash
# Add remote repository (replace with your repo URL)
git remote add origin https://github.com/yourusername/smartflow-ai.git

# Push to remote
git branch -M main
git push -u origin main
```

## Current Project Structure

```
SmartFlow AI/
├── backend/          # FastAPI backend with Spotify & LLM integration
├── frontend/         # React frontend application
├── convex/           # Convex database functions and schema
├── background/       # Background worker for model retraining
└── package.json      # Root package.json for Convex
```

## Important Files to Commit

- All source code files
- Configuration files (package.json, requirements.txt, etc.)
- Documentation files

## Files to Exclude (via .gitignore)

Create a `.gitignore` file with:

```
# Dependencies
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Environment variables
.env
.env.local
.env.*.local

# Build outputs
frontend/build/
frontend/dist/
*.log

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Convex
convex/_generated/
convex/.env.local

# Python
*.egg-info/
dist/
build/
venv/
env/
```

