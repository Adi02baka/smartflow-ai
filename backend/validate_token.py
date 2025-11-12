"""
Endpoint to validate Spotify access token
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
import requests, os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix='/auth', tags=['Authentication'])
SPOTIFY_API_BASE = os.getenv('SPOTIFY_API_BASE', 'https://api.spotify.com/v1')

def get_headers(token: str):
    return {'Authorization': f'Bearer {token}'}

@router.get('/validate')
def validate_token(token: str):
    """
    Validate a Spotify access token by making a simple API call
    """
    try:
        # Try to get user info - this is a simple endpoint that requires authentication
        url = f'{SPOTIFY_API_BASE}/me'
        r = requests.get(url, headers=get_headers(token))
        
        if r.status_code == 200:
            user_data = r.json()
            return JSONResponse(content={
                'valid': True,
                'user_id': user_data.get('id'),
                'display_name': user_data.get('display_name')
            })
        elif r.status_code == 401:
            return JSONResponse(content={
                'valid': False,
                'error': 'Token expired or invalid',
                'status': 401
            })
        elif r.status_code == 403:
            return JSONResponse(content={
                'valid': False,
                'error': 'Access forbidden - token may not have required permissions',
                'status': 403
            })
        else:
            return JSONResponse(content={
                'valid': False,
                'error': f'Unexpected error: {r.status_code}',
                'status': r.status_code
            })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Error validating token: {str(e)}')

