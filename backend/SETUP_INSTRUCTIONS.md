# SmartFlow AI - Ollama Setup Instructions

## ✅ Configuration Complete!

You've successfully added `OLLAMA_MODEL=mixtral:8x7b` to your `.env` file.

## 🚀 Quick Setup (3 Steps)

### Step 1: Install Ollama

**Windows:**
1. Visit: https://ollama.ai/download
2. Download and install the Windows version
3. Ollama will start automatically after installation

**Verify installation:**
```powershell
ollama --version
```

### Step 2: Install the Model

Pull the mixtral:8x7b model:

```powershell
ollama pull mixtral:8x7b
```

**Note:** 
- Model size: ~26GB
- Download time: 10-30 minutes (depending on internet speed)
- Requires significant RAM (~16GB+ recommended)

**Alternative (smaller/faster models for testing):**
```powershell
ollama pull llama3.2     # ~2GB, faster
ollama pull phi3         # ~2GB, faster
ollama pull gemma:2b     # ~1.5GB, fastest
```

Then update `.env`:
```env
OLLAMA_MODEL=llama3.2
```

### Step 3: Verify and Restart

**Verify setup:**
```powershell
cd backend
python verify_ollama_setup.py
```

**Restart backend server:**
```powershell
python run_server.py
```

## 🎯 Automated Setup Script

You can also use the automated setup script:

```powershell
cd backend
.\quick_setup_ollama.ps1
```

This script will:
- Check if Ollama is installed
- Check if the model is available
- Offer to install the model if needed
- Verify the setup

## ✅ Verification Checklist

- [ ] Ollama is installed (`ollama --version` works)
- [ ] Model is installed (`ollama list` shows `mixtral:8x7b`)
- [ ] Backend can connect to Ollama (run `python verify_ollama_setup.py`)
- [ ] Backend server is restarted
- [ ] Frontend can arrange playlists

## 🧪 Test the Setup

1. **Test Ollama directly:**
   ```powershell
   ollama run mixtral:8x7b "Say hello"
   ```

2. **Test backend connection:**
   ```powershell
   cd backend
   python test_ollama_model.py
   ```

3. **Test in frontend:**
   - Open http://localhost:3001
   - Log in with Spotify
   - Select a playlist
   - Click "Arrange with AI"
   - Check the response for `model_used: mixtral:8x7b`

## 📋 Current Configuration

- **OLLAMA_MODEL**: `mixtral:8x7b`
- **OLLAMA_URL**: `http://localhost:11434/api/generate` (default)
- **Backend Port**: `8000`
- **Frontend Port**: `3001`

## 🐛 Troubleshooting

### Ollama Not Found
- Install Ollama from https://ollama.ai/download
- Restart terminal after installation
- Verify: `ollama --version`

### Model Not Found
```powershell
ollama pull mixtral:8x7b
ollama list  # Verify it's installed
```

### Connection Error
- Make sure Ollama is running (starts automatically)
- Check if port 11434 is accessible
- Try: `ollama serve` (if not running)

### Model Too Slow
- Use a smaller model: `llama3.2` or `phi3`
- Update `.env`: `OLLAMA_MODEL=llama3.2`
- Restart backend

### Out of Memory
- `mixtral:8x7b` requires significant RAM
- Use a smaller model
- Close other applications

## 📚 Additional Resources

- **Full Setup Guide**: `backend/OLLAMA_SETUP_COMPLETE.md`
- **Model Options**: `backend/OLLAMA_MODELS.md`
- **Verification Script**: `backend/verify_ollama_setup.py`
- **Test Script**: `backend/test_ollama_model.py`

## 🎉 Next Steps

Once setup is complete:

1. ✅ Ollama installed
2. ✅ Model pulled
3. ✅ Backend restarted
4. ✅ Test playlist arrangement

Your SmartFlow AI is now ready to use Ollama for intelligent playlist arrangement! 🎵

