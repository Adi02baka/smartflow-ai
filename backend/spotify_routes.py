from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict, Any
import requests, os
from dotenv import load_dotenv
from utils_token import get_access_token, refresh_spotify_token

load_dotenv()

router = APIRouter(prefix='/spotify', tags=['Spotify'])
SPOTIFY_API_BASE = os.getenv('SPOTIFY_API_BASE', 'https://api.spotify.com/v1')

class SavePlaylistRequest(BaseModel):
    playlist_id: str
    arranged_tracks: List[Dict[str, Any]]
    
    class Config:
        # Allow extra fields in case frontend sends additional data
        extra = 'ignore'

# Helper to format Authorization header with auto-refresh
def get_headers(token: str = None):
    """Get headers with token, using stored token if not provided, and refresh if needed"""
    # Always use stored token from backend to ensure we can refresh it
    # Frontend token might be expired, so we ignore it and use server-side token
    token = get_access_token()
    if not token:
        # Try to refresh if no token available
        token = refresh_spotify_token()
    if not token:
        raise ValueError("No valid access token available. Please log in again.")
    return {'Authorization': f'Bearer {token}'}

# Helper to make API call with auto-retry on token refresh
def make_spotify_request(method: str, url: str, token: str = None, **kwargs):
    """Make a Spotify API request with automatic token refresh on 401/403
    
    Note: token parameter is ignored - we always use server-side stored token
    to ensure we can refresh it automatically.
    """
    try:
        headers = get_headers(token)  # token param ignored, uses server-side token
        response = requests.request(method, url, headers=headers, **kwargs)
        
        # If token expired, try to refresh and retry once
        if response.status_code in (401, 403):
            print(f'[INFO] Token expired ({response.status_code}), refreshing...')
            new_token = refresh_spotify_token()
            if new_token:
                print('[OK] Token refreshed, retrying request...')
                headers = {'Authorization': f'Bearer {new_token}'}
                response = requests.request(method, url, headers=headers, **kwargs)
                
                # If still failing after refresh, it might be a permissions issue
                if response.status_code in (401, 403):
                    error_data = response.json() if response.content else {}
                    print(f'[ERROR] Request failed after token refresh: {response.status_code} - {error_data}')
            else:
                print('[WARNING] Token refresh failed, returning original error')
        
        return response
    except ValueError as e:
        # No token available
        print(f'[ERROR] {e}')
        # Create a mock response to indicate auth error
        class MockResponse:
            status_code = 401
            def json(self):
                return {'error': {'message': str(e), 'status': 401}}
        return MockResponse()

@router.get('/playlists')
def get_playlists(token: str = None):
    """Get user playlists with automatic token refresh"""
    url = f'{SPOTIFY_API_BASE}/me/playlists'
    r = make_spotify_request('GET', url, token)
    
    if r.status_code != 200:
        try:
            error_detail = r.json()
        except:
            error_detail = {'error': f'HTTP {r.status_code}'}
        raise HTTPException(status_code=r.status_code, detail=error_detail)
    
    data = r.json()
    playlists = []
    for p in data['items']:
        playlist_data = {
            'id': p['id'],
            'name': p['name'],
            'tracks': p['tracks']['total'],
            'images': p.get('images', [])
        }
        playlists.append(playlist_data)
    return JSONResponse(content={'playlists': playlists})

@router.get('/playlist/{playlist_id}')
def get_playlist_tracks(playlist_id: str, token: str = None):
    """Get playlist tracks with automatic token refresh"""
    url = f'{SPOTIFY_API_BASE}/playlists/{playlist_id}/tracks'
    r = make_spotify_request('GET', url, token)
    
    if r.status_code != 200:
        try:
            error_detail = r.json()
        except:
            error_detail = {'error': f'HTTP {r.status_code}'}
        raise HTTPException(status_code=r.status_code, detail=error_detail)
    
    items = r.json().get('items', [])
    tracks = []
    for item in items:
        t = item.get('track')
        # Only include tracks that have an ID (some tracks might be null or unavailable)
        if t and t.get('id'):
            tracks.append({
                'id': t['id'],
                'name': t.get('name', 'Unknown'),
                'artist': t['artists'][0]['name'] if t.get('artists') else 'Unknown Artist',
                'album': t.get('album', {}).get('name', 'Unknown Album'),
                'duration_ms': t.get('duration_ms', 0)
            })
    return JSONResponse(content={'tracks': tracks})

@router.get('/audio-features')
def get_audio_features(ids: str, token: str = None):
    # Clean and filter IDs
    ids_list = [id.strip() for id in ids.split(',') if id.strip()]
    
    if not ids_list:
        return JSONResponse(content={'features': []})
    
    # Spotify API limit: 100 IDs per request
    all_features = []
    batch_size = 100
    
    for i in range(0, len(ids_list), batch_size):
        batch = ids_list[i:i + batch_size]
        ids_param = ','.join(batch)
        url = f'{SPOTIFY_API_BASE}/audio-features?ids={ids_param}'
        
        try:
            r = make_spotify_request('GET', url, token, timeout=10)
            if r.status_code != 200:
                try:
                    error_detail = r.json()
                    # Log full error for debugging
                    print(f"Spotify API Error: Status {r.status_code}, Response: {error_detail}")
                    
                    # Extract meaningful error message
                    if isinstance(error_detail, dict):
                        error_info = error_detail.get('error', {})
                        if isinstance(error_info, dict):
                            error_msg = error_info.get('message', f"Spotify API error: {error_info.get('status', r.status_code)}")
                        else:
                            error_msg = str(error_info) if error_info else f"Spotify API error: {r.status_code}"
                    else:
                        error_msg = str(error_detail)
                    
                    # Add helpful message for 403 errors
                    if r.status_code == 403:
                        error_msg = f"Access forbidden (403). This usually means: 1) Token expired (log out and back in), 2) Missing permissions (grant all requested scopes), or 3) API rate limit. Error: {error_msg}"
                    elif r.status_code == 401:
                        error_msg = f"Unauthorized (401). Token is invalid or expired. Please log out and log back in. Error: {error_msg}"
                except Exception as parse_error:
                    error_msg = f'Spotify API error: {r.status_code}'
                    if r.status_code == 403:
                        error_msg = f"Access forbidden (403). Token may be expired or missing required permissions. Please log out and log back in."
                    print(f"Error parsing response: {parse_error}")
                raise HTTPException(status_code=r.status_code, detail=error_msg)
            
            data = r.json().get('audio_features', [])
            batch_features = [
                {
                    'id': f['id'],
                    'tempo': f.get('tempo'),
                    'energy': f.get('energy'),
                    'danceability': f.get('danceability'),
                    'valence': f.get('valence'),
                    'loudness': f.get('loudness')
                }
                for f in data if f and f.get('id')
            ]
            all_features.extend(batch_features)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f'Error fetching audio features: {str(e)}')
    
    return JSONResponse(content={'features': all_features})

def get_all_playlist_track_uris(playlist_id: str, token: str = None):
    """Get all track URIs from a playlist, handling pagination"""
    all_uris = []
    url = f'{SPOTIFY_API_BASE}/playlists/{playlist_id}/tracks'
    params = {'fields': 'items(track(uri)),next', 'limit': 100}
    offset = 0
    
    while True:
        current_params = {**params, 'offset': offset}
        response = make_spotify_request('GET', url, token, params=current_params)
        
        if response.status_code != 200:
            print(f'[WARNING] Failed to get playlist tracks: {response.status_code}')
            if response.content:
                try:
                    error_data = response.json()
                    print(f'[WARNING] Error details: {error_data}')
                except:
                    print(f'[WARNING] Error response: {response.text}')
            break
        
        data = response.json()
        items = data.get('items', [])
        
        for item in items:
            track = item.get('track')
            if track and track.get('uri'):
                all_uris.append(track['uri'])
        
        # Check if there are more pages
        next_url = data.get('next')
        if not next_url or len(items) == 0:
            break
        
        offset += len(items)
    
    return all_uris

@router.post('/save-playlist')
def save_playlist(request: SavePlaylistRequest, token: str = None):
    """
    Update an existing playlist with arranged tracks in the new order.
    This replaces all tracks in the playlist with the arranged order.
    """
    try:
        playlist_id = request.playlist_id
        arranged_tracks = request.arranged_tracks
        
        print(f'[INFO] Saving playlist {playlist_id} with {len(arranged_tracks)} tracks')
        
        # Extract track IDs from arranged tracks
        track_ids = []
        for track in arranged_tracks:
            track_id = track.get('id') if isinstance(track, dict) else None
            if track_id:
                track_ids.append(track_id)
        
        if not track_ids:
            raise HTTPException(status_code=400, detail='No valid track IDs provided in arranged tracks')
        
        print(f'[INFO] Extracted {len(track_ids)} valid track IDs')
        
        # Get all existing tracks first to clear them properly (with pagination)
        print(f'[INFO] Getting existing tracks from playlist...')
        existing_uris = get_all_playlist_track_uris(playlist_id, token)
        print(f'[INFO] Found {len(existing_uris)} existing tracks in playlist')
        
        # Clear the existing playlist by removing all tracks
        if existing_uris:
            print(f'[INFO] Clearing {len(existing_uris)} existing tracks...')
            # Remove in batches of 100 (Spotify limit)
            batch_size = 100
            for i in range(0, len(existing_uris), batch_size):
                batch = existing_uris[i:i + batch_size]
                clear_url = f'{SPOTIFY_API_BASE}/playlists/{playlist_id}/tracks'
                clear_payload = {'tracks': [{'uri': uri} for uri in batch]}
                clear_response = make_spotify_request('DELETE', clear_url, token, json=clear_payload)
                
                if clear_response.status_code not in (200, 201):
                    error_detail = clear_response.json() if clear_response.content else {}
                    print(f'[ERROR] Failed to clear tracks batch {i//batch_size + 1}: {clear_response.status_code} - {error_detail}')
                    # Continue anyway - we'll try to add tracks
                else:
                    print(f'[OK] Cleared batch {i//batch_size + 1} ({len(batch)} tracks)')
        
        # Add tracks in batches (Spotify API limit: 100 tracks per request)
        print(f'[INFO] Adding {len(track_ids)} arranged tracks...')
        batch_size = 100
        spotify_uris = [f'spotify:track:{track_id}' for track_id in track_ids]
        
        for i in range(0, len(spotify_uris), batch_size):
            batch = spotify_uris[i:i + batch_size]
            add_url = f'{SPOTIFY_API_BASE}/playlists/{playlist_id}/tracks'
            add_payload = {'uris': batch, 'position': 0}
            add_response = make_spotify_request('POST', add_url, token, json=add_payload)
            
            if add_response.status_code not in (200, 201):
                error_detail = add_response.json() if add_response.content else {}
                error_text = add_response.text if hasattr(add_response, 'text') else str(error_detail)
                print(f'[ERROR] Failed to add tracks batch {i//batch_size + 1}: {add_response.status_code} - {error_text}')
                raise HTTPException(
                    status_code=add_response.status_code,
                    detail=f'Failed to add tracks to playlist: {error_detail if error_detail else error_text}'
                )
            else:
                print(f'[OK] Added batch {i//batch_size + 1} ({len(batch)} tracks)')
        
        print(f'[SUCCESS] Successfully saved {len(track_ids)} tracks to playlist {playlist_id}')
        return JSONResponse(content={
            'success': True,
            'message': f'Successfully saved {len(track_ids)} tracks to playlist',
            'playlist_id': playlist_id,
            'tracks_count': len(track_ids)
        })
    
    except HTTPException:
        raise
    except Exception as e:
        error_msg = str(e)
        print(f'[ERROR] Exception in save_playlist: {error_msg}')
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f'Error saving playlist: {error_msg}')

