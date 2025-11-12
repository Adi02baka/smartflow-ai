#!/usr/bin/env python3
"""
Debug script to test Mixtral endpoint and see actual errors
"""
import requests
import json
import traceback
from pathlib import Path
from dotenv import load_dotenv
import os

env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
LLM_MODEL = os.getenv('LLM_MODEL', os.getenv('OLLAMA_MODEL', 'mixtral:8x7b'))

print("=" * 70)
print("Debugging Mixtral Endpoint")
print("=" * 70)
print()

# Test 1: Check Ollama connection
print("Test 1: Testing Ollama connection directly...")
try:
    test_prompt = "Return JSON: {\"test\": \"value\"}"
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": LLM_MODEL,
            "prompt": test_prompt,
            "stream": False,
            "format": "json"
        },
        timeout=30
    )
    print(f"  Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"  Response: {result.get('response', '')[:200]}")
        print("  [OK] Ollama connection works")
    else:
        print(f"  Error: {response.text}")
except Exception as e:
    print(f"  [ERROR] Ollama connection failed: {e}")
    traceback.print_exc()

print()

# Test 2: Test endpoint with minimal data
print("Test 2: Testing endpoint with minimal data...")
try:
    payload = {
        "playlist_id": "test_debug",
        "tracks": [
            {
                "id": "track1",
                "name": "Test Song",
                "artist": "Test Artist"
            }
        ]
    }
    
    response = requests.post(
        "http://127.0.0.1:8000/ai/arrange-llm",
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=60
    )
    
    print(f"  Status: {response.status_code}")
    print(f"  Content-Type: {response.headers.get('content-type')}")
    
    if response.status_code == 200:
        result = response.json()
        print("  [SUCCESS] Endpoint works!")
        print(f"  Response: {json.dumps(result, indent=2)[:500]}")
    else:
        print(f"  Error Status: {response.status_code}")
        try:
            error_data = response.json()
            print(f"  Error JSON: {json.dumps(error_data, indent=2)}")
        except:
            print(f"  Error Text: {response.text}")
            
except Exception as e:
    print(f"  [ERROR] Request failed: {e}")
    traceback.print_exc()

print()

