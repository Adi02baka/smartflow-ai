#!/usr/bin/env python3
"""
Test endpoint with llama3.2:3b (smaller model that fits in available memory)
"""
import requests
import json
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# Use llama3.2:3b for testing
TEST_MODEL = 'llama3.2:3b'
BACKEND_URL = 'http://127.0.0.1:8000/ai/arrange-llm'

print("=" * 70)
print(f"Testing Endpoint with {TEST_MODEL}")
print("=" * 70)
print()

# Test endpoint
payload = {
    "playlist_id": "test_llama32",
    "playlist_name": "Test Playlist",
    "tracks": [
        {
            "id": "track1",
            "name": "High Energy Track",
            "artist": "Artist A",
            "energy": 0.9,
            "tempo": 140.0,
            "valence": 0.8
        },
        {
            "id": "track2",
            "name": "Medium Energy Track",
            "artist": "Artist B",
            "energy": 0.6,
            "tempo": 120.0,
            "valence": 0.6
        },
        {
            "id": "track3",
            "name": "Low Energy Track",
            "artist": "Artist C",
            "energy": 0.3,
            "tempo": 90.0,
            "valence": 0.4
        }
    ]
}

# Temporarily override model by setting environment variable
import os
original_model = os.environ.get('LLM_MODEL')
os.environ['LLM_MODEL'] = TEST_MODEL

try:
    print(f"Testing with model: {TEST_MODEL}")
    print("Sending request...")
    
    response = requests.post(
        BACKEND_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=60
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n[SUCCESS] Endpoint works!")
        print(f"Model Used: {result.get('model_used')}")
        print(f"LLM Provider: {result.get('llm_provider')}")
        print(f"Arranged Tracks: {len(result['arranged_tracks'])}")
        print(f"Reasoning: {result.get('reasoning', 'N/A')[:200]}")
        print("\nArranged Order:")
        for i, track in enumerate(result['arranged_tracks'], 1):
            print(f"  {i}. {track['name']} by {track['artist']}")
    else:
        error_data = response.json() if response.headers.get('content-type', '').startswith('application/json') else {}
        print(f"\n[ERROR] Status {response.status_code}")
        print(f"Error: {json.dumps(error_data, indent=2) if error_data else response.text}")
        
finally:
    if original_model:
        os.environ['LLM_MODEL'] = original_model
    elif 'LLM_MODEL' in os.environ:
        del os.environ['LLM_MODEL']

print()

