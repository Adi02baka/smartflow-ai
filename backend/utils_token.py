import requests
import os
import json
from pathlib import Path
from dotenv import load_dotenv

# Load .env from backend directory
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
TOKENS_FILE = Path(__file__).parent / 'tokens.json'

# Load access token safely
def get_access_token():
    """Get the current access token from tokens.json"""
    try:
        if TOKENS_FILE.exists():
            with open(TOKENS_FILE, 'r') as f:
                tokens = json.load(f)
            return tokens.get('access_token')
    except Exception as e:
        print(f'Warning: Could not load tokens: {e}')
    return None

# Get refresh token
def get_refresh_token():
    """Get the refresh token from tokens.json"""
    try:
        if TOKENS_FILE.exists():
            with open(TOKENS_FILE, 'r') as f:
                tokens = json.load(f)
            return tokens.get('refresh_token')
    except Exception as e:
        print(f'Warning: Could not load refresh token: {e}')
    return None

# Refresh token automatically if needed
def refresh_spotify_token():
    """Refresh the Spotify access token using the refresh token"""
    try:
        if not TOKENS_FILE.exists():
            print('[WARNING] No tokens file found, user must log in again.')
            return None
        
        with open(TOKENS_FILE, 'r') as f:
            tokens = json.load(f)
        
        refresh_token = tokens.get('refresh_token')
        if not refresh_token:
            print('[WARNING] No refresh token found, user must log in again.')
            return None

        token_url = 'https://accounts.spotify.com/api/token'
        data = {
            'grant_type': 'refresh_token',
            'refresh_token': refresh_token,
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET
        }

        r = requests.post(token_url, data=data)
        
        if r.status_code != 200:
            error_data = r.json() if r.content else {}
            print(f'[ERROR] Token refresh failed: {r.status_code} - {error_data}')
            return None

        new_tokens = r.json()

        if 'access_token' in new_tokens:
            # Update tokens, preserving refresh_token if not returned
            tokens['access_token'] = new_tokens['access_token']
            if 'expires_in' in new_tokens:
                tokens['expires_in'] = new_tokens['expires_in']
            # Keep existing refresh_token if new one not provided
            if 'refresh_token' not in new_tokens:
                # Refresh token might not be returned, keep the old one
                pass
            else:
                tokens['refresh_token'] = new_tokens['refresh_token']
            
            with open(TOKENS_FILE, 'w') as f:
                json.dump(tokens, f)
            
            print('[OK] Spotify token refreshed successfully!')
            return tokens['access_token']
        else:
            print('[ERROR] Token refresh failed: No access_token in response')
            return None
            
    except Exception as e:
        print(f'[ERROR] Error refreshing token: {e}')
        return None

# Store tokens after login
def store_tokens(token_info: dict):
    """Store tokens to tokens.json file"""
    try:
        with open(TOKENS_FILE, 'w') as f:
            json.dump(token_info, f, indent=2)
        print('[OK] Tokens stored successfully')
        return True
    except Exception as e:
        print(f'[ERROR] Error storing tokens: {e}')
        return False
