#!/usr/bin/env python3
"""Verify that phi3:3.8b-instruct is properly configured and available"""

import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# Get configured model
LLM_MODEL = os.getenv('LLM_MODEL', os.getenv('OLLAMA_MODEL', 'phi3:3.8b-instruct'))
OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')

print("=" * 60)
print("SmartFlow AI - Phi3 Model Verification")
print("=" * 60)
print(f"\n[CONFIG] Configured Model: {LLM_MODEL}")
print(f"[CONFIG] Ollama URL: {OLLAMA_URL}")

# Check if Ollama is running
print("\n[STEP 1] Checking Ollama service...")
try:
    response = requests.get('http://localhost:11434/api/tags', timeout=5)
    if response.status_code == 200:
        models = response.json().get('models', [])
        model_names = [m.get('name', '') for m in models]
        print(f"  [OK] Ollama is running")
        print(f"  [INFO] Found {len(model_names)} installed model(s)")
        
        # Check if phi3:3.8b-instruct is available
        print(f"\n[STEP 2] Checking if '{LLM_MODEL}' is installed...")
        if LLM_MODEL in model_names:
            print(f"  [OK] Model '{LLM_MODEL}' is installed and available")
        else:
            # Check for similar phi3 models
            phi3_models = [name for name in model_names if 'phi3' in name.lower()]
            if phi3_models:
                print(f"  [WARNING] Model '{LLM_MODEL}' not found, but found similar models:")
                for model in phi3_models:
                    print(f"    - {model}")
                print(f"  [INFO] You may need to run: ollama pull {LLM_MODEL}")
            else:
                print(f"  [ERROR] Model '{LLM_MODEL}' not found")
                print(f"  [INFO] Install it with: ollama pull {LLM_MODEL}")
        
        # List all installed models
        print(f"\n[INFO] All installed models:")
        for name in model_names:
            marker = " <-- CURRENT" if name == LLM_MODEL else ""
            print(f"  - {name}{marker}")
            
    else:
        print(f"  [ERROR] Ollama returned status {response.status_code}")
except requests.exceptions.ConnectionError:
    print("  [ERROR] Cannot connect to Ollama service")
    print("  [INFO] Make sure Ollama is running: ollama serve")
except Exception as e:
    print(f"  [ERROR] Unexpected error: {e}")

# Test the model with a simple request
print(f"\n[STEP 3] Testing model '{LLM_MODEL}' with a simple request...")
try:
    test_response = requests.post(
        OLLAMA_URL,
        json={
            "model": LLM_MODEL,
            "prompt": "Say 'Hello' in JSON format: {\"message\": \"...\"}",
            "stream": False,
            "format": "json"
        },
        timeout=30
    )
    if test_response.status_code == 200:
        result = test_response.json()
        print(f"  [OK] Model '{LLM_MODEL}' responded successfully")
        print(f"  [INFO] Response preview: {result.get('response', '')[:100]}...")
    else:
        print(f"  [ERROR] Model returned status {test_response.status_code}")
        print(f"  [INFO] Response: {test_response.text}")
except requests.exceptions.Timeout:
    print(f"  [WARNING] Request timed out (model may be loading or slow)")
except requests.exceptions.RequestException as e:
    print(f"  [ERROR] Request failed: {e}")
    print(f"  [INFO] Make sure the model '{LLM_MODEL}' is installed: ollama pull {LLM_MODEL}")
except Exception as e:
    print(f"  [ERROR] Unexpected error: {e}")

print("\n" + "=" * 60)
print("Verification Complete")
print("=" * 60)
print("\n[SUMMARY]")
print(f"  - Model configured: {LLM_MODEL}")
print(f"  - Backend will use this model for playlist arrangement")
print(f"  - Make sure Ollama is running and the model is installed")
print("\n")

