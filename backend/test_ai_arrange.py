#!/usr/bin/env python3
"""
Test script for AI arrangement endpoint
"""
import requests
import json

# Test data
test_payload = {
    "playlist_id": "test_playlist_123",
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
        }
    ]
}

print("=" * 60)
print("Testing AI Arrangement Endpoint")
print("=" * 60)
print()

try:
    response = requests.post(
        "http://127.0.0.1:8000/ai/arrange",
        json=test_payload,
        headers={"Content-Type": "application/json"},
        timeout=10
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
        print(f"Reasoning: {result['reasoning']}")
    else:
        print(f"[ERROR] Status: {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("[ERROR] Could not connect to backend")
    print("Make sure the backend is running on port 8000")
except Exception as e:
    print(f"[ERROR] {e}")

print()

