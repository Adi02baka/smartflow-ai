"""
Endpoint to refresh Spotify access tokens
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
import requests, os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix='/auth', tags=['Authentication'])

CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')

@router.post('/refresh')
def refresh_token(refresh_token: str):
    """
    Refresh a Spotify access token using a refresh token.
    Note: This requires storing refresh tokens securely.
    For now, this is a placeholder - in production, refresh tokens should be stored server-side.
    """
    if not refresh_token:
        raise HTTPException(status_code=400, detail='Refresh token is required')
    
    token_url = 'https://accounts.spotify.com/api/token'
    data = {
        'grant_type': 'refresh_token',
        'refresh_token': refresh_token,
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET
    }
    
    response = requests.post(token_url, data=data)
    
    if response.status_code != 200:
        error_data = response.json() if response.content else {'error': 'token_refresh_failed'}
        raise HTTPException(status_code=response.status_code, detail=error_data)
    
    token_info = response.json()
    return JSONResponse(content={
        'access_token': token_info.get('access_token'),
        'expires_in': token_info.get('expires_in', 3600)
    })

