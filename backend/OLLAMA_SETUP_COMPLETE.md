# Ollama Setup Guide for SmartFlow AI

## ✅ Configuration Complete!

You've successfully added `OLLAMA_MODEL=mixtral:8x7b` to your `.env` file. Now let's complete the setup.

## Step 1: Install Ollama

Ollama is not currently installed on your system. Follow these steps:

### Windows Installation:

1. **Download Ollama:**
   - Visit: https://ollama.ai/download
   - Download the Windows installer
   - Run the installer and follow the setup wizard

2. **Verify Installation:**
   ```powershell
   ollama --version
   ```

3. **Start Ollama Service:**
   - Ollama should start automatically after installation
   - If not, you can start it manually or it will start on first use

## Step 2: Install the Mixtral Model

Once Ollama is installed, pull the model:

```powershell
ollama pull mixtral:8x7b
```

**Note:** This model is large (~26GB) and may take some time to download depending on your internet connection.

### Alternative: Use a Smaller Model

If you want to test quickly with a smaller model:

```powershell
# Smaller, faster models (good for testing)
ollama pull llama3.2        # ~2GB
ollama pull phi3            # ~2GB
ollama pull gemma:2b        # ~1.5GB

# Then update .env to use the smaller model
# OLLAMA_MODEL=llama3.2
```

## Step 3: Verify Setup

Run the verification script:

```powershell
cd backend
python verify_ollama_setup.py
```

Or test manually:

```powershell
# List installed models
ollama list

# Test the model
ollama run mixtral:8x7b "Say hello in JSON format"
```

## Step 4: Restart Backend Server

After Ollama is installed and the model is available:

1. Stop the current backend server (if running)
2. Restart it:
   ```powershell
   cd backend
   python run_server.py
   ```

## Step 5: Test Playlist Arrangement

1. Open the frontend: http://localhost:3001
2. Log in with Spotify
3. Select a playlist
4. Click "Arrange with AI"
5. The backend will use `mixtral:8x7b` for arrangement

## Troubleshooting

### Ollama Not Found

If `ollama` command is not found:
- Make sure Ollama is installed
- Restart your terminal/PowerShell
- Check if Ollama is in your PATH

### Model Not Found

If you get "model not found" error:
```powershell
# Pull the model
ollama pull mixtral:8x7b

# Verify it's installed
ollama list
```

### Connection Error

If you get connection errors:
- Make sure Ollama service is running
- Check if port 11434 is accessible
- Try: `ollama serve` (if Ollama isn't running automatically)

### Model Too Slow

If `mixtral:8x7b` is too slow:
- Use a smaller model: `llama3.2` or `phi3`
- Update `.env`: `OLLAMA_MODEL=llama3.2`
- Restart backend

### Out of Memory

If you get out of memory errors:
- `mixtral:8x7b` requires significant RAM (~16GB+ recommended)
- Use a smaller model: `llama3.2` or `phi3`
- Close other applications

## Quick Start (If Ollama is Already Installed)

```powershell
# 1. Pull the model
ollama pull mixtral:8x7b

# 2. Verify it's installed
ollama list

# 3. Test the backend
cd backend
python test_ollama_model.py

# 4. Restart backend server
python run_server.py
```

## Configuration Summary

Your current configuration:
- **OLLAMA_MODEL**: `mixtral:8x7b`
- **OLLAMA_URL**: `http://localhost:11434/api/generate` (default)

## Next Steps

1. ✅ Install Ollama
2. ✅ Pull `mixtral:8x7b` model
3. ✅ Verify setup
4. ✅ Restart backend
5. ✅ Test playlist arrangement

## Support

If you encounter issues:
1. Check `backend/verify_ollama_setup.py` output
2. Check `backend/test_ollama_model.py` output
3. Review Ollama logs
4. See `backend/OLLAMA_MODELS.md` for model options

Happy arranging! 🎵

