# Ollama Models Configuration

SmartFlow AI supports multiple Ollama models for playlist arrangement. You can switch between different models by setting the `OLLAMA_MODEL` or `LLM_MODEL` environment variable.

## Supported Models

### Recommended Models

1. **llama3.2** (Default)
   - Model: `llama3.2`
   - Good balance of speed and quality
   - Great for most playlist arrangements
   - Pull: `ollama pull llama3.2`

2. **mixtral:8x7b**
   - Model: `mixtral:8x7b`
   - High-quality arrangements
   - Better understanding of music flow
   - Pull: `ollama pull mixtral:8x7b`

3. **llama3**
   - Model: `llama3`
   - Good quality, slightly slower than llama3.2
   - Pull: `ollama pull llama3`

4. **phi3**
   - Model: `phi3`
   - Fast and efficient
   - Good for smaller playlists
   - Pull: `ollama pull phi3`

5. **gemma**
   - Model: `gemma`
   - Balanced performance
   - Pull: `ollama pull gemma`

## Configuration

### Option 1: Using OLLAMA_MODEL (Recommended)

Add to `backend/.env`:

```env
OLLAMA_MODEL=mixtral:8x7b
```

### Option 2: Using LLM_MODEL (Alternative)

Add to `backend/.env`:

```env
LLM_MODEL=llama3.2
```

**Note:** `OLLAMA_MODEL` takes precedence over `LLM_MODEL` if both are set.

## Installing Models

Before using a model, make sure it's installed in Ollama:

```bash
# Install a specific model
ollama pull llama3.2
ollama pull mixtral:8x7b
ollama pull llama3
ollama pull phi3
ollama pull gemma

# List installed models
ollama list
```

## Model Selection Guide

- **For Speed:** Use `llama3.2` or `phi3`
- **For Quality:** Use `mixtral:8x7b` or `llama3`
- **For Balance:** Use `llama3.2` (default) or `gemma`

## Testing Models

To test different models:

1. Update `.env` file with desired model
2. Restart the backend server
3. Try arranging a playlist
4. Check the response for `model_used` field to confirm which model was used

## Troubleshooting

### Model Not Found Error

If you get an error that the model is not available:

```bash
# Pull the model first
ollama pull <model-name>

# Then restart the backend
```

### Model Too Slow

If the model is too slow:
- Try a smaller/faster model like `llama3.2` or `phi3`
- Check your system resources (RAM, CPU)

### Model Not Producing Good Results

If arrangements are not good:
- Try a larger model like `mixtral:8x7b`
- Make sure audio features are being fetched (check console logs)

