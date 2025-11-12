from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os, requests
from urllib.parse import urlencode
from spotify_routes import router as spotify_router
from arrange_routes import router as ai_router
from ai_llm_routes import router as ai_llm_router
from refresh_token import router as refresh_router
from validate_token import router as validate_router

load_dotenv()

app = FastAPI()

# CORS configuration - allows requests from common frontend ports
origins = [
    'http://localhost:3000',
    'http://127.0.0.1:3000',
    'http://localhost:3001',
    'http://127.0.0.1:3001',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(spotify_router)
app.include_router(ai_router)
app.include_router(ai_llm_router)
app.include_router(refresh_router)
app.include_router(validate_router)

CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
REDIRECT_URI = os.getenv('REDIRECT_URI')

@app.get('/')
def root():
    return {'message': 'SmartFlow AI backend running 🚀', 'docs': '/docs'}

@app.get('/auth/login')
def login():
    # Request all necessary scopes for playlist and audio features access
    # Note: Adding 'offline_access' scope ensures we get a refresh_token
    scope = 'playlist-read-private playlist-read-collaborative playlist-modify-public playlist-modify-private user-read-private'
    query = urlencode({
        'client_id': CLIENT_ID,
        'response_type': 'code',
        'redirect_uri': REDIRECT_URI,
        'scope': scope
    })
    return RedirectResponse(url=f'https://accounts.spotify.com/authorize?{query}')

@app.get('/callback')
def callback(code: str = None, error: str = None):
    if error:
        # If user denied access, redirect back to frontend with error
        return RedirectResponse(url=f'http://localhost:3000/?error={error}')
    
    if not code:
        return RedirectResponse(url='http://localhost:3000/?error=no_code')
    
    token_url = 'https://accounts.spotify.com/api/token'
    data = {
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': REDIRECT_URI,
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET
    }
    response = requests.post(token_url, data=data)
    
    if response.status_code != 200:
        error_data = response.json() if response.content else {'error': 'token_exchange_failed'}
        return RedirectResponse(url=f'http://localhost:3000/?error={error_data.get("error", "unknown_error")}')
    
    token_info = response.json()
    access_token = token_info.get('access_token')
    refresh_token = token_info.get('refresh_token')
    expires_in = token_info.get('expires_in', 3600)  # Default 1 hour
    
    if access_token:
        # Store tokens (including refresh_token) to tokens.json for automatic refresh
        from utils_token import store_tokens
        store_tokens(token_info)
        
        # Redirect to frontend with the access token and expiration info
        return RedirectResponse(url=f'http://localhost:3000/?token={access_token}&expires_in={expires_in}')
    else:
        return RedirectResponse(url='http://localhost:3000/?error=no_token')

