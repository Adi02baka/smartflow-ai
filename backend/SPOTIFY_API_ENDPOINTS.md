# Spotify API Endpoints

## Available Endpoints

All endpoints require a `token` query parameter containing the Spotify access token.

### 1. Get User Playlists
**GET** `/spotify/playlists?token=<access_token>`

Returns a list of the authenticated user's playlists.

**Response:**
```json
{
  "playlists": [
    {
      "id": "playlist_id",
      "name": "Playlist Name",
      "tracks": 25
    }
  ]
}
```

### 2. Get Playlist Tracks
**GET** `/spotify/playlist/{playlist_id}?token=<access_token>`

Returns all tracks in a specific playlist.

**Response:**
```json
{
  "tracks": [
    {
      "id": "track_id",
      "name": "Track Name",
      "artist": "Artist Name",
      "album": "Album Name",
      "duration_ms": 240000
    }
  ]
}
```

### 3. Get Audio Features
**GET** `/spotify/audio-features?ids=<track_id1,track_id2,...>&token=<access_token>`

Returns audio features for multiple tracks (up to 100 track IDs).

**Response:**
```json
{
  "features": [
    {
      "id": "track_id",
      "tempo": 120.5,
      "energy": 0.8,
      "danceability": 0.7,
      "valence": 0.6,
      "loudness": -5.2
    }
  ]
}
```

## Usage Examples

### Get Playlists
```bash
curl "http://127.0.0.1:8000/spotify/playlists?token=YOUR_ACCESS_TOKEN"
```

### Get Playlist Tracks
```bash
curl "http://127.0.0.1:8000/spotify/playlist/37i9dQZF1DXcBWIGoYBM5M?token=YOUR_ACCESS_TOKEN"
```

### Get Audio Features
```bash
curl "http://127.0.0.1:8000/spotify/audio-features?ids=4iV5W9uYEdYUVa79Axb7Rh,3n3Ppam7vgaVa1oRU5vV4o&token=YOUR_ACCESS_TOKEN"
```

## Frontend Integration

After user logs in, the access token is stored in localStorage as `spotify_token`. Use it to make API calls:

```javascript
const token = localStorage.getItem('spotify_token');
const response = await fetch(`http://127.0.0.1:8000/spotify/playlists?token=${token}`);
const data = await response.json();
```

