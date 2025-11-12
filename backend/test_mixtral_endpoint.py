#!/usr/bin/env python3
"""
Test script for Mixtral 8x7B endpoint integration
"""
import requests
import json
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# Configuration
OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
LLM_MODEL = os.getenv('LLM_MODEL', os.getenv('OLLAMA_MODEL', 'mixtral:8x7b'))
BACKEND_URL = 'http://127.0.0.1:8000/ai/arrange-llm'

print("=" * 70)
print("Testing Mixtral 8x7B Endpoint Integration")
print("=" * 70)
print()

# Step 1: Check Ollama service
print("Step 1: Checking Ollama service...")
try:
    ollama_check = requests.get('http://localhost:11434/api/tags', timeout=5)
    if ollama_check.status_code == 200:
        models = ollama_check.json().get('models', [])
        model_names = [m.get('name', '') for m in models]
        print(f"  [OK] Ollama is running")
        print(f"  [INFO] Available models: {', '.join(model_names) if model_names else 'None'}")
        if LLM_MODEL in model_names or any(LLM_MODEL in name for name in model_names):
            print(f"  [OK] Model '{LLM_MODEL}' is available")
        else:
            print(f"  [WARNING] Model '{LLM_MODEL}' not found in available models")
            print(f"  [INFO] Run: ollama pull {LLM_MODEL}")
    else:
        print(f"  [ERROR] Ollama returned status {ollama_check.status_code}")
except Exception as e:
    print(f"  [ERROR] Cannot connect to Ollama: {e}")
    print("  [INFO] Make sure Ollama is running: ollama serve")
    exit(1)

print()

# Step 2: Check backend server
print("Step 2: Checking backend server...")
try:
    backend_check = requests.get('http://127.0.0.1:8000/', timeout=5)
    if backend_check.status_code == 200:
        print("  [OK] Backend server is running")
    else:
        print(f"  [WARNING] Backend returned status {backend_check.status_code}")
except Exception as e:
    print(f"  [ERROR] Cannot connect to backend: {e}")
    print("  [INFO] Make sure the backend is running on port 8000")
    print("  [INFO] Run: python backend/run_server.py or uvicorn main:app --reload")
    exit(1)

print()

# Step 3: Test endpoint with sample data
print("Step 3: Testing /ai/arrange-llm endpoint...")
print(f"  [INFO] Using model: {LLM_MODEL}")
print(f"  [INFO] Ollama URL: {OLLAMA_URL}")
print()

test_payload = {
    "playlist_id": "test_mixtral_playlist_001",
    "playlist_name": "Test Playlist",
    "tracks": [
        {
            "id": "track_high_energy",
            "name": "High Energy Track",
            "artist": "Artist A",
            "energy": 0.9,
            "tempo": 140.0,
            "valence": 0.8,
            "danceability": 0.85
        },
        {
            "id": "track_medium",
            "name": "Medium Energy Track",
            "artist": "Artist B",
            "energy": 0.6,
            "tempo": 120.0,
            "valence": 0.6,
            "danceability": 0.7
        },
        {
            "id": "track_low",
            "name": "Low Energy Track",
            "artist": "Artist C",
            "energy": 0.3,
            "tempo": 90.0,
            "valence": 0.4,
            "danceability": 0.5
        },
        {
            "id": "track_upbeat",
            "name": "Upbeat Track",
            "artist": "Artist D",
            "energy": 0.75,
            "tempo": 130.0,
            "valence": 0.85,
            "danceability": 0.8
        },
        {
            "id": "track_mellow",
            "name": "Mellow Track",
            "artist": "Artist E",
            "energy": 0.4,
            "tempo": 100.0,
            "valence": 0.5,
            "danceability": 0.6
        }
    ]
}

try:
    print("  [INFO] Sending request to endpoint...")
    print("  [INFO] This may take 30-60 seconds for Mixtral 8x7B to process...")
    print()
    
    response = requests.post(
        BACKEND_URL,
        json=test_payload,
        headers={"Content-Type": "application/json"},
        timeout=180  # Increased timeout for Mixtral 8x7B
    )
    
    print(f"  [INFO] Status Code: {response.status_code}")
    print()
    
    if response.status_code == 200:
        result = response.json()
        print("  [SUCCESS] Endpoint test passed!")
        print()
        print("Response Summary:")
        print(f"  Playlist ID: {result['playlist_id']}")
        print(f"  Model Used: {result.get('model_used', 'Unknown')}")
        print(f"  LLM Provider: {result.get('llm_provider', 'Unknown')}")
        print(f"  Arranged Tracks: {len(result['arranged_tracks'])}")
        print(f"  Reasoning: {result.get('reasoning', 'N/A')}")
        print()
        print("Arranged Track Order:")
        for i, track in enumerate(result['arranged_tracks'], 1):
            energy = track.get('energy', 'N/A')
            tempo = track.get('tempo', 'N/A')
            print(f"  {i}. {track['name']} by {track['artist']}")
            print(f"     Energy: {energy}, Tempo: {tempo}, ID: {track['id']}")
        print()
        print("=" * 70)
        print("[SUCCESS] All tests passed! Mixtral 8x7B integration is working correctly.")
        print("=" * 70)
    else:
        print(f"  [ERROR] Status: {response.status_code}")
        try:
            error_data = response.json()
            print(f"  Error Details: {json.dumps(error_data, indent=2)}")
        except:
            print(f"  Error Response: {response.text}")
        print()
        print("=" * 70)
        print("[ERROR] Endpoint test failed!")
        print("=" * 70)
        
except requests.exceptions.ConnectionError:
    print("  [ERROR] Could not connect to backend")
    print("  [INFO] Make sure the backend is running on port 8000")
    print("  [INFO] Run: python backend/run_server.py or uvicorn main:app --reload")
except requests.exceptions.Timeout:
    print("  [ERROR] Request timed out")
    print("  [INFO] Mixtral 8x7B is a large model and may take longer to respond")
    print("  [INFO] Try increasing the timeout or check if Ollama is processing the request")
except Exception as e:
    print(f"  [ERROR] {e}")
    import traceback
    traceback.print_exc()

print()

