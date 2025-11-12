#!/usr/bin/env python3
"""
Verify Ollama setup and model availability
"""
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load .env
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', os.getenv('LLM_MODEL', 'llama3.2'))

print("=" * 60)
print("Ollama Setup Verification")
print("=" * 60)
print()

# Check environment variables
print("Environment Variables:")
print(f"  OLLAMA_URL: {OLLAMA_URL}")
print(f"  OLLAMA_MODEL: {OLLAMA_MODEL}")
print()

# Check if Ollama is running
print("Checking Ollama service...")
try:
    # Try to connect to Ollama
    response = requests.get(OLLAMA_URL.replace('/api/generate', '/api/tags'), timeout=5)
    if response.status_code == 200:
        print("[OK] Ollama service is running")
        
        # Get list of available models
        models_data = response.json()
        available_models = [model['name'] for model in models_data.get('models', [])]
        
        print(f"\nAvailable models ({len(available_models)}):")
        for model in available_models:
            print(f"  - {model}")
        
        print()
        
        # Check if our model is available
        if OLLAMA_MODEL in available_models:
            print(f"[OK] Model '{OLLAMA_MODEL}' is available!")
            model_available = True
        else:
            print(f"[WARNING] Model '{OLLAMA_MODEL}' is NOT available")
            print(f"\nTo install the model, run:")
            print(f"  ollama pull {OLLAMA_MODEL}")
            print()
            print("Or use one of the available models by updating .env:")
            if available_models:
                print(f"  OLLAMA_MODEL={available_models[0]}")
            model_available = False
        
    else:
        print(f"[ERROR] Ollama returned status code: {response.status_code}")
        model_available = False
        
except requests.exceptions.ConnectionError:
    print("[ERROR] Cannot connect to Ollama service")
    print()
    print("Ollama is not running or not accessible at:")
    print(f"  {OLLAMA_URL}")
    print()
    print("Solutions:")
    print("1. Install Ollama: https://ollama.ai/download")
    print("2. Start Ollama service")
    print("3. Verify Ollama is running: ollama --version")
    print()
    model_available = False
    available_models = []
except Exception as e:
    print(f"[ERROR] Error checking Ollama: {e}")
    print()
    print("Make sure Ollama is installed and running")
    model_available = False
    available_models = []

print()
print("=" * 60)

# Test a simple API call if model is available
if model_available and OLLAMA_MODEL in available_models:
    print("\nTesting model with a simple request...")
    try:
        test_response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": "Say 'OK' in JSON format: {\"status\": \"ok\"}",
                "stream": False,
                "format": "json"
            },
            timeout=30
        )
        
        if test_response.status_code == 200:
            print("[OK] Model is responding correctly!")
            result = test_response.json()
            print(f"Response: {result.get('response', '')[:100]}...")
        else:
            print(f"[WARNING] Model test returned status: {test_response.status_code}")
    except Exception as e:
        print(f"[WARNING] Model test failed: {e}")

print()

