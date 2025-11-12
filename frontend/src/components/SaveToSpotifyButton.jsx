import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Button } from './ui/Button';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://127.0.0.1:8000';

export default function SaveToSpotifyButton({ playlistId, arrangedTracks, onSuccess }) {
  const [saving, setSaving] = useState(false);
  const [saveMessage, setSaveMessage] = useState('');

  const saveToSpotify = async () => {
    if (!playlistId) {
      setSaveMessage('Error: No playlist ID available');
      return;
    }

    if (!arrangedTracks || arrangedTracks.length === 0) {
      setSaveMessage('Error: No arranged tracks to save');
      return;
    }

    setSaving(true);
    setSaveMessage('');

    try {
      console.log('Saving playlist to Spotify:', {
        playlistId,
        trackCount: arrangedTracks.length,
        backendUrl: BACKEND_URL
      });

      const response = await fetch(`${BACKEND_URL}/spotify/save-playlist`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          playlist_id: playlistId,
          arranged_tracks: arrangedTracks
        })
      });

      console.log('Save playlist response status:', response.status);

      let data;
      try {
        data = await response.json();
      } catch (e) {
        const text = await response.text();
        console.error('Failed to parse response as JSON:', text);
        throw new Error(`Server error: ${response.status} ${response.statusText}`);
      }

      if (!response.ok) {
        console.error('Save playlist error:', data);
        const errorMessage = data.detail || data.message || data.error || 'Failed to save playlist to Spotify';
        throw new Error(errorMessage);
      }

      setSaveMessage(`✓ Playlist successfully saved to Spotify! (${data.tracks_count || arrangedTracks.length} tracks)`);
      setTimeout(() => setSaveMessage(''), 7000);
      if (onSuccess) onSuccess();
    } catch (err) {
      console.error('Error saving playlist:', err);
      let errorMessage = 'Failed to save playlist to Spotify';
      
      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (typeof err === 'string') {
        errorMessage = err;
      }
      
      // Check for common errors
      if (errorMessage.includes('404') || errorMessage.includes('Not Found')) {
        errorMessage = 'Playlist not found. Please make sure the playlist exists and you have permission to modify it.';
      } else if (errorMessage.includes('403') || errorMessage.includes('Forbidden')) {
        errorMessage = 'Permission denied. Please log out and log back in to refresh permissions.';
      } else if (errorMessage.includes('401') || errorMessage.includes('Unauthorized')) {
        errorMessage = 'Authentication failed. Please log out and log back in.';
      }
      
      setSaveMessage(`Error: ${errorMessage}`);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="w-full flex flex-col items-center gap-4">
      <Button
        onClick={saveToSpotify}
        disabled={saving}
        className="px-8 py-4 text-lg shadow-[0_0_30px_rgba(34,197,94,0.4)]"
      >
        {saving ? (
          <span className="flex items-center gap-2">
            <motion.span
              animate={{ rotate: 360 }}
              transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
            >
              ⚡
            </motion.span>
            Saving...
          </span>
        ) : (
          '💾 Save to Spotify'
        )}
      </Button>
      
      {saveMessage && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className={`px-6 py-4 rounded-xl backdrop-blur-md shadow-lg ${
            saveMessage.includes('Error') 
              ? 'bg-red-900/70 border border-red-500/50 text-red-200' 
              : 'bg-green-900/70 border border-green-500/50 text-green-200'
          }`}
        >
          {saveMessage}
        </motion.div>
      )}
    </div>
  );
}

