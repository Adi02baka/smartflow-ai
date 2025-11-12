#!/usr/bin/env python3
"""
Test script for LLM arrangement endpoint
"""
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Test data
test_payload = {
    "playlist_id": "test_playlist_llm_123",
    "tracks": [
        {
            "id": "track1",
            "name": "High Energy Track",
            "artist": "Artist A",
            "energy": 0.9,
            "tempo": 140,
            "valence": 0.8,
            "danceability": 0.85
        },
        {
            "id": "track2",
            "name": "Medium Energy Track",
            "artist": "Artist B",
            "energy": 0.6,
            "tempo": 120,
            "valence": 0.6,
            "danceability": 0.7
        },
        {
            "id": "track3",
            "name": "Low Energy Track",
            "artist": "Artist C",
            "energy": 0.3,
            "tempo": 90,
            "valence": 0.4,
            "danceability": 0.5
        },
        {
            "id": "track4",
            "name": "Upbeat Track",
            "artist": "Artist D",
            "energy": 0.75,
            "tempo": 130,
            "valence": 0.85,
            "danceability": 0.8
        }
    ]
}

print("=" * 60)
print("Testing LLM Arrangement Endpoint")
print("=" * 60)
print()

# Check configuration
from pathlib import Path
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
llm_model = os.getenv('LLM_MODEL', os.getenv('OLLAMA_MODEL', 'mixtral:8x7b'))

print("Configuration:")
print(f"  [INFO] Ollama URL: {ollama_url}")
print(f"  [INFO] LLM Model: {llm_model}")
print()

# Check if Ollama is running
print("Checking Ollama service...")
try:
    ollama_check = requests.get('http://localhost:11434/api/tags', timeout=5)
    if ollama_check.status_code == 200:
        print("  [OK] Ollama is running")
    else:
        print(f"  [WARNING] Ollama returned status {ollama_check.status_code}")
except Exception as e:
    print(f"  [ERROR] Cannot connect to Ollama: {e}")
    print("  Make sure Ollama is running: ollama serve")

print()

try:
    response = requests.post(
        "http://127.0.0.1:8000/ai/arrange-llm",
        json=test_payload,
        headers={"Content-Type": "application/json"},
        timeout=180  # Increased timeout for Mixtral 8x7B (larger model)
    )
    
    print(f"Status Code: {response.status_code}")
    print()
    
    if response.status_code == 200:
        result = response.json()
        print("[SUCCESS]")
        print()
        print("Response:")
        print(json.dumps(result, indent=2))
        print()
        print(f"Playlist ID: {result['playlist_id']}")
        print(f"Arranged {len(result['arranged_tracks'])} tracks")
        print(f"Model Used: {result.get('model_used', 'Unknown')}")
        print(f"LLM Provider: {result.get('llm_provider', 'Unknown')}")
        print(f"Reasoning: {result['reasoning']}")
        print()
        print("Arranged Track Order:")
        for i, track in enumerate(result['arranged_tracks'], 1):
            print(f"  {i}. {track['name']} by {track['artist']} (ID: {track['id']})")
    else:
        print(f"[ERROR] Status: {response.status_code}")
        try:
            error_data = response.json()
            print(f"Error: {json.dumps(error_data, indent=2)}")
        except:
            print(response.text)
        
except requests.exceptions.ConnectionError:
    print("[ERROR] Could not connect to backend")
    print("Make sure the backend is running on port 8000")
except requests.exceptions.Timeout:
    print("[ERROR] Request timed out")
    print("LLM requests can take longer. Try increasing timeout or checking LLM service.")
except Exception as e:
    print(f"[ERROR] {e}")

print()

