# Starting SmartFlow AI Servers

## Configuration Summary

- **Backend (FastAPI)**: Port 3000
- **Frontend (React)**: Port 3001
- **CORS**: Backend allows requests from both ports

## Prerequisites

1. **Python 3.8+** installed and in PATH
   - If you see "Python was not found" errors, install Python from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Node.js and npm** installed (for frontend)

## Installation Steps

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
```

### Frontend Setup
```bash
cd frontend
npm install
```

## Starting the Servers

### Option 1: Manual Start (Recommended)

**Terminal 1 - Backend:**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 3000 --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

### Option 2: Using the Run Script

**Backend:**
```bash
cd backend
python run_server.py
```

**Frontend:**
```bash
cd frontend
npm start
```

## Verify Servers Are Running

- **Backend API**: http://localhost:3000
- **Backend Docs**: http://localhost:3000/docs
- **Frontend**: http://localhost:3001

## Troubleshooting

### Python Not Found
- Install Python from [python.org](https://www.python.org/downloads/)
- Or use `py` launcher: `py -m uvicorn main:app --host 0.0.0.0 --port 3000 --reload`

### Port Already in Use
- Check what's using the port: `netstat -ano | findstr ":3000"`
- Kill the process or use a different port

### Frontend Not Starting on 3001
- The `.env` file in `frontend/` should contain `PORT=3001`
- If missing, create it: `echo PORT=3001 > frontend/.env`

