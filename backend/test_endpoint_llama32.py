#!/usr/bin/env python3
"""
Test the /ai/arrange-llm endpoint with llama3.2:3b
"""
import requests
import json
import time
from pathlib import Path
from dotenv import load_dotenv
import os

# Load .env
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

BACKEND_URL = 'http://127.0.0.1:8000'
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', os.getenv('LLM_MODEL', 'llama3.2:3b'))

print("=" * 70)
print("Testing SmartFlow AI Endpoint with llama3.2:3b")
print("=" * 70)
print()
print(f"Configuration: OLLAMA_MODEL={OLLAMA_MODEL}")
print()

# Step 1: Check if backend is running
print("Step 1: Checking backend server...")
try:
    response = requests.get(f'{BACKEND_URL}/', timeout=5)
    if response.status_code == 200:
        print("  [OK] Backend server is running")
    else:
        print(f"  [WARNING] Backend returned status {response.status_code}")
except Exception as e:
    print(f"  [ERROR] Backend is not running: {e}")
    print("  [INFO] Please start the backend server: python run_server.py")
    exit(1)

print()

# Step 2: Check Ollama and model
print("Step 2: Checking Ollama service and model...")
try:
    ollama_response = requests.get('http://localhost:11434/api/tags', timeout=5)
    if ollama_response.status_code == 200:
        models = ollama_response.json().get('models', [])
        model_names = [m.get('name', '') for m in models]
        print(f"  [OK] Ollama is running")
        if OLLAMA_MODEL in model_names or any(OLLAMA_MODEL in name for name in model_names):
            print(f"  [OK] Model '{OLLAMA_MODEL}' is available")
        else:
            print(f"  [WARNING] Model '{OLLAMA_MODEL}' not found")
            print(f"  [INFO] Available models: {', '.join(model_names)}")
except Exception as e:
    print(f"  [ERROR] Cannot connect to Ollama: {e}")

print()

# Step 3: Test the endpoint
print("Step 3: Testing /ai/arrange-llm endpoint...")
print("  [INFO] This may take 10-30 seconds for llama3.2:3b to process...")
print()

test_payload = {
    "playlist_id": "test_playlist_001",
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
        }
    ]
}

try:
    start_time = time.time()
    response = requests.post(
        f'{BACKEND_URL}/ai/arrange-llm',
        json=test_payload,
        headers={"Content-Type": "application/json"},
        timeout=60
    )
    elapsed_time = time.time() - start_time
    
    print(f"  [INFO] Response received in {elapsed_time:.2f} seconds")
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
            print(f"     Energy: {energy}, Tempo: {tempo}")
        print()
        print("=" * 70)
        print("[SUCCESS] All tests passed! SmartFlow AI is working correctly.")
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
except requests.exceptions.Timeout:
    print("  [ERROR] Request timed out")
    print("  [INFO] The model may be processing. Try increasing the timeout.")
except Exception as e:
    print(f"  [ERROR] {e}")
    import traceback
    traceback.print_exc()

print()

