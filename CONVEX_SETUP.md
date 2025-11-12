# Convex DB Integration Setup

## Overview
Convex DB has been integrated with SmartFlow AI backend to persist AI-arranged playlists, reasoning summaries, and tokens for real-time sync.

## Setup Steps

### 1. Initialize Convex (if not already done)
```bash
cd "F:\OneDrive\Desktop\SmartFlow AI"
npx convex dev
```

This will:
- Create a Convex account (if needed)
- Configure your project
- Generate the `convex/_generated` directory
- Deploy your functions

### 2. Get Your Convex Deployment URL

After running `npx convex dev`, you'll get a deployment URL like:
```
https://your-deployment-name.convex.site
```

### 3. Update Environment Variables

Add these to your `backend/.env` file:

```env
CONVEX_FUNCTION_URL_SAVE_PLAYLIST=https://your-deployment-name.convex.site/api/savePlaylist
CONVEX_FUNCTION_URL_SAVE_ARRANGEMENT=https://your-deployment-name.convex.site/api/saveArrangement
```

Replace `your-deployment-name` with your actual Convex deployment name.

## Schema

### Users Table
- `spotifyId`: User's Spotify ID
- `displayName`: Optional display name
- `accessToken`: Optional Spotify access token
- `refreshToken`: Optional Spotify refresh token

### Playlists Table
- `userId`: User ID who owns the playlist
- `playlistId`: Spotify playlist ID
- `name`: Playlist name
- `tracks`: Array of track objects with audio features
- `arrangedTracks`: Optional array of track IDs in AI-arranged order
- `reasoning`: Optional reasoning summary for the arrangement
- `createdAt`: Timestamp when playlist was saved

## Functions

### `savePlaylist` (Mutation)
Saves a playlist with tracks to Convex DB.

**Usage from backend:**
```python
from utils import save_playlist_to_convex

save_playlist_to_convex(
    user_id="user123",
    playlist_id="playlist456",
    name="My Playlist",
    tracks=[...]
)
```

### `getPlaylists` (Query)
Retrieves all playlists for a user.

### `saveArrangement` (Mutation)
Saves AI-arranged track order and reasoning.

**Usage from backend:**
```python
from utils import save_arrangement_to_convex

save_arrangement_to_convex(
    playlist_id="playlist456",
    arranged_tracks=["track1", "track2", ...],
    reasoning="AI reasoning for arrangement"
)
```

## HTTP Endpoints

Convex exposes HTTP endpoints that the FastAPI backend can call:

- `POST /api/savePlaylist` - Save playlist data
- `POST /api/saveArrangement` - Save AI arrangement

## Integration with Backend

The backend utilities (`backend/utils.py`) include functions to interact with Convex:

- `save_playlist_to_convex()` - Saves playlist to Convex
- `save_arrangement_to_convex()` - Saves arrangement to Convex

These functions are optional - if Convex URLs are not set in `.env`, they will skip saving without errors.

## Next Steps

1. Run `npx convex dev` to initialize and deploy
2. Copy your deployment URL
3. Update `backend/.env` with the Convex URLs
4. Import and use the utility functions in your backend code

