from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import os
import requests
import json
import re
from dotenv import load_dotenv
from utils import save_arrangement_to_convex

router = APIRouter(prefix='/ai', tags=['AI Arrangement (Mixtral-LLM)'])

# Load environment variables from .env file
from pathlib import Path
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# Ollama configuration - LLM model (configurable via environment variables)
OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
LLM_MODEL = os.getenv('LLM_MODEL', os.getenv('OLLAMA_MODEL', 'phi3:3.8b-instruct'))  # Default to phi3:3.8b-instruct

class Track(BaseModel):
    id: str
    name: str
    artist: str
    energy: Optional[float] = None
    tempo: Optional[float] = None
    valence: Optional[float] = None
    danceability: Optional[float] = None

class ArrangeLLMRequest(BaseModel):
    playlist_id: str
    tracks: List[Track]
    playlist_name: Optional[str] = None  # Optional playlist name for theme adaptation

def extract_json_from_text(text: str) -> dict:
    """Extract JSON from LLM response, handling various formats"""
    # Try to find JSON in the text
    json_match = re.search(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group())
        except:
            pass
    
    # Try to parse the entire text as JSON
    try:
        return json.loads(text)
    except:
        pass
    
    # Try to extract JSON from code blocks
    code_block = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', text, re.DOTALL)
    if code_block:
        try:
            return json.loads(code_block.group(1))
        except:
            pass
    
    return None

@router.post('/arrange-llm')
def arrange_with_mixtral(request: ArrangeLLMRequest):
    """
    Arrange playlist using LLM via Ollama for intelligent ordering and reasoning.
    This is the main AI core for SmartFlow AI, running locally for high-performance LLM processing.
    Uses the model configured in OLLAMA_MODEL or LLM_MODEL environment variable.
    """
    try:
        playlist_id = request.playlist_id
        playlist_name = request.playlist_name or 'General'
        tracks = [track.dict() for track in request.tracks]
        
        if not tracks:
            raise HTTPException(status_code=400, detail='No tracks provided')

        # Prepare track summary for Mixtral model
        track_descriptions = []
        for i, t in enumerate(tracks):
            desc = f"{i+1}. {t['name']} by {t['artist']} (ID: {t['id']}"
            if t.get('energy') is not None:
                desc += f", Energy: {t['energy']:.2f}"
            if t.get('tempo') is not None:
                desc += f", Tempo: {t['tempo']:.1f} BPM"
            if t.get('valence') is not None:
                desc += f", Valence: {t['valence']:.2f}"
            desc += ")"
            track_descriptions.append(desc)
        
        track_list_text = '\n'.join(track_descriptions)

        # Create optimized prompt for LLM
        prompt = f"""You are SmartFlow AI, a professional music curator.
Your goal is to arrange the given playlist into a natural emotional progression.
Use 'energy', 'tempo', and 'valence' to decide transitions.

Rules:
- Start moderate, peak mid-way, cool down at end.
- Avoid abrupt jumps in energy or tempo.
- Include all tracks exactly once.
- Adapt tone to playlist theme ('{playlist_name}') — gym→energetic, chill→smooth, focus→steady.

Songs:
{track_list_text}

Return JSON only with this exact structure:
{{
  "order": ["track_id_1", "track_id_2", ...],
  "reasoning": "2–3 sentences explaining the emotional flow and why this arrangement works."
}}

The "order" array must contain track IDs in the new order. Include ALL tracks exactly once. Use the exact track IDs provided above."""

        # Call LLM via Ollama
        print(f"[INFO] Using local LLM model: {LLM_MODEL}")
        
        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": LLM_MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "format": "json"
                },
                timeout=120  # Timeout for LLM processing
            )
            response.raise_for_status()
            result = response.json()
            response_text = result.get('response', '')
            
            # Extract and parse JSON from response
            parsed = extract_json_from_text(response_text)
            if not parsed:
                # Try to extract JSON from raw output if format parsing failed
                start = response_text.find('{')
                end = response_text.rfind('}') + 1
                if start >= 0 and end > start:
                    json_str = response_text[start:end]
                    try:
                        # Clean up any quote issues
                        json_str = json_str.replace("'", '"')
                        parsed = json.loads(json_str)
                    except:
                        pass
            
            if not parsed:
                raise ValueError(f"Failed to parse JSON from {LLM_MODEL} response")
            
            print(f"[OK] Successfully parsed response from {LLM_MODEL}")
            
        except requests.exceptions.RequestException as e:
            error_msg = str(e)
            print(f"[ERROR] Ollama request error for {LLM_MODEL}: {error_msg}")
            raise HTTPException(
                status_code=500,
                detail=f"Ollama API failed. Make sure Ollama is running and the model '{LLM_MODEL}' is available (try: ollama pull {LLM_MODEL}). Error: {error_msg}"
            )
        except Exception as e:
            error_msg = str(e)
            print(f"[ERROR] LLM processing error: {error_msg}")
            raise HTTPException(
                status_code=500,
                detail=f"Failed to process response from {LLM_MODEL}. Error: {error_msg}"
            )

        # Extract ordered track IDs and reasoning
        ordered_ids = parsed.get('order', [])
        reasoning = parsed.get('reasoning', 'Playlist arranged for optimal emotional flow.')
        
        if not ordered_ids:
            raise HTTPException(status_code=500, detail="LLM did not return a valid order")

        # Create a map of track IDs to track data
        track_map = {t['id']: t for t in tracks}

        # Build arranged tracks list in the order specified by LLM
        arranged_tracks = []
        used_ids = set()

        for track_id in ordered_ids:
            if track_id in track_map and track_id not in used_ids:
                arranged_tracks.append(track_map[track_id])
                used_ids.add(track_id)

        # Add any tracks that weren't in the LLM response (safety check)
        for track in tracks:
            if track['id'] not in used_ids:
                arranged_tracks.append(track)
                print(f"Warning: Track {track['name']} was not in LLM's response, adding at end")

        # Verify we have all tracks
        if len(arranged_tracks) != len(tracks):
            print(f"Warning: Track count mismatch. Expected {len(tracks)}, got {len(arranged_tracks)}")

        # Save arrangement to Convex
        arranged_ids = [t['id'] for t in arranged_tracks]
        save_arrangement_to_convex(playlist_id, arranged_ids, reasoning)

        return JSONResponse(content={
            'playlist_id': playlist_id,
            'arranged_tracks': arranged_tracks,
            'reasoning': reasoning,
            'model_used': LLM_MODEL,
            'llm_provider': f'{LLM_MODEL} (Ollama)'
        })
        
    except HTTPException:
        raise
    except Exception as e:
        print(f'[ERROR] LLM arrangement failed: {e}')
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f'LLM arrangement failed: {str(e)}')
