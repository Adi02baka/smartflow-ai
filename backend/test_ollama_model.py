#!/usr/bin/env python3
"""
Test Ollama model configuration with a simple request
"""
import os
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

# Load .env
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', os.getenv('LLM_MODEL', 'llama3.2'))

print("=" * 60)
print("Testing Ollama Model Configuration")
print("=" * 60)
print()
print(f"OLLAMA_URL: {OLLAMA_URL}")
print(f"OLLAMA_MODEL: {OLLAMA_MODEL}")
print()

# Test connection
print("Testing connection to Ollama...")
try:
    test_prompt = """You are a music playlist arranger. Return a JSON object with this structure:
{
  "order": ["track1", "track2", "track3"],
  "reasoning": "Test arrangement"
}"""

    print(f"Sending test request to {OLLAMA_MODEL}...")
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": test_prompt,
            "stream": False,
            "format": "json"
        },
        timeout=60
    )
    
    if response.status_code == 200:
        result = response.json()
        response_text = result.get('response', '')
        
        print("[OK] Model responded successfully!")
        print()
        print("Response preview:")
        print(response_text[:200] + "..." if len(response_text) > 200 else response_text)
        print()
        
        # Try to parse JSON
        try:
            parsed = json.loads(response_text)
            print("[OK] Response is valid JSON!")
            print(f"Keys: {list(parsed.keys())}")
        except:
            print("[WARNING] Response is not valid JSON, but model is working")
            print("The model may need adjustment in the prompt format")
        
    else:
        print(f"[ERROR] Request failed with status: {response.status_code}")
        print(f"Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("[ERROR] Cannot connect to Ollama")
    print("Make sure Ollama is running: ollama serve")
except Exception as e:
    print(f"[ERROR] {e}")

print()

