# Utility functions for playlist processing
import requests, os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from backend directory
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

def save_playlist_to_convex(user_id, playlist_id, name, tracks):
    convex_url = os.getenv('CONVEX_FUNCTION_URL_SAVE_PLAYLIST')
    if not convex_url:
        print('CONVEX_FUNCTION_URL_SAVE_PLAYLIST not set, skipping Convex save')
        return
    
    payload = {
        'userId': user_id,
        'playlistId': playlist_id,
        'name': name,
        'tracks': tracks
    }
    try:
        r = requests.post(convex_url, json=payload)
        print('Convex save response:', r.status_code, r.text)
        return r.status_code == 200
    except Exception as e:
        print('Convex save failed:', e)
        return False


def save_arrangement_to_convex(playlist_id, arranged_tracks, reasoning):
    convex_url = os.getenv('CONVEX_FUNCTION_URL_SAVE_ARRANGEMENT')
    if not convex_url:
        print('CONVEX_FUNCTION_URL_SAVE_ARRANGEMENT not set, skipping Convex save')
        return
    
    payload = {
        'playlistId': playlist_id,
        'arrangedTracks': arranged_tracks,
        'reasoning': reasoning
    }
    try:
        r = requests.post(convex_url, json=payload)
        print('Convex arrangement save response:', r.status_code, r.text)
        return r.status_code == 200
    except Exception as e:
        print('Convex arrangement save failed:', e)
        return False

