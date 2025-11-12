from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import numpy as np
from utils import save_arrangement_to_convex

router = APIRouter(prefix='/ai', tags=['AI Arrangement'])

class Track(BaseModel):
    id: str
    name: str
    artist: str
    energy: Optional[float] = None
    tempo: Optional[float] = None
    valence: Optional[float] = None
    danceability: Optional[float] = None

class ArrangeRequest(BaseModel):
    playlist_id: str
    tracks: List[Track]

def calculate_transition_cost(track_a, track_b):
    """Calculate transition cost between two tracks based on audio features"""
    # Default values if features are missing
    energy_a = track_a.get('energy', 0.5)
    energy_b = track_b.get('energy', 0.5)
    tempo_a = track_a.get('tempo', 120)
    tempo_b = track_b.get('tempo', 120)
    valence_a = track_a.get('valence', 0.5)
    valence_b = track_b.get('valence', 0.5)
    
    energy_diff = abs(energy_a - energy_b)
    tempo_diff = abs(tempo_a - tempo_b) / 200  # Normalize tempo difference
    valence_diff = abs(valence_a - valence_b)
    return (energy_diff + tempo_diff + valence_diff) / 3

def greedy_reorder(tracks):
    if not tracks:
        return []
    ordered = [tracks[0]]
    remaining = tracks[1:]
    while remaining:
        last = ordered[-1]
        next_track = min(remaining, key=lambda t: calculate_transition_cost(last, t))
        ordered.append(next_track)
        remaining.remove(next_track)
    return ordered

@router.post('/arrange')
def arrange_playlist(request: ArrangeRequest):
    try:
        playlist_id = request.playlist_id
        tracks = [track.dict() for track in request.tracks]
        
        if not tracks:
            raise HTTPException(status_code=400, detail='No tracks provided')

        # Sort tracks using energy, tempo, valence optimization
        arranged = greedy_reorder(tracks)

        # Generate reasoning summary
        energies = [t.get('energy', 0.5) for t in arranged if t.get('energy') is not None]
        valences = [t.get('valence', 0.5) for t in arranged if t.get('valence') is not None]
        
        avg_energy = np.mean(energies) if energies else 0.5
        avg_valence = np.mean(valences) if valences else 0.5
            
        reasoning = (
            f"AI arranged this playlist for a balanced flow. Average energy: {avg_energy:.2f}, "
            f"average mood (valence): {avg_valence:.2f}. Optimized for smooth transitions between tracks."
        )

        # Save result to Convex
        arranged_ids = [t['id'] for t in arranged]
        save_arrangement_to_convex(playlist_id, arranged_ids, reasoning)

        return JSONResponse(content={
            'playlist_id': playlist_id,
            'arranged_tracks': arranged,
            'reasoning': reasoning
        })

    except Exception as e:
        print('Arrangement failed:', e)
        raise HTTPException(status_code=500, detail=str(e))

