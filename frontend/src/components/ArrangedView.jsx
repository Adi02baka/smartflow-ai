import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Card, CardContent } from './ui/Card';
import EnergyCurve from './EnergyCurve';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://127.0.0.1:8000';

export default function ArrangedView({ arranged, reasoning, onBack, llmProvider, playlistId, playlistName, showSaveButton = false }) {
  const [saving, setSaving] = useState(false);
  const [saveMessage, setSaveMessage] = useState('');

  const saveToSpotify = async () => {
    if (!playlistId) {
      setSaveMessage('Error: No playlist ID available');
      return;
    }

    if (!arranged || arranged.length === 0) {
      setSaveMessage('Error: No arranged tracks to save');
      return;
    }

    setSaving(true);
    setSaveMessage('');

    try {
      console.log('Saving playlist to Spotify:', {
        playlistId,
        trackCount: arranged.length,
        backendUrl: BACKEND_URL
      });

      const response = await fetch(`${BACKEND_URL}/spotify/save-playlist`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          playlist_id: playlistId,
          arranged_tracks: arranged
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

      setSaveMessage(`✓ Playlist successfully saved to Spotify! (${data.tracks_count || arranged.length} tracks)`);
      setTimeout(() => setSaveMessage(''), 7000);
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

  if (showSaveButton) {
    // Render only the save button when showSaveButton is true
    return (
      <div className="w-full flex justify-center">
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={saveToSpotify}
          disabled={saving}
          className='bg-gradient-to-r from-green-500 to-emerald-600 hover:shadow-[0_0_25px_rgba(34,197,94,0.5)] disabled:opacity-50 disabled:cursor-not-allowed text-lg px-8 py-4 rounded-xl text-white font-semibold transition shadow-lg'
        >
          {saving ? (
            <span className='flex items-center gap-2'>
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
        </motion.button>
      </div>
    );
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className='w-full max-w-5xl bg-gray-900/80 backdrop-blur-md rounded-2xl p-8 shadow-xl border border-gray-800/50 mx-auto'
    >
      {/* Header with Back and Action Buttons */}
      <div className='flex justify-between items-center mb-6'>
        <motion.button
          whileHover={{ scale: 1.05, x: -4 }}
          whileTap={{ scale: 0.95 }}
          onClick={onBack}
          className='text-sm text-gray-400 hover:text-green-400 flex items-center gap-2 transition font-semibold'
        >
          <span>&larr;</span> Back to Playlists
        </motion.button>
        
        <div className='flex gap-3 items-center'>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={saveToSpotify}
            disabled={saving}
            className='bg-gradient-to-r from-green-500 to-emerald-600 hover:shadow-[0_0_20px_rgba(34,197,94,0.5)] disabled:opacity-50 disabled:cursor-not-allowed text-sm px-6 py-3 rounded-xl text-white font-semibold transition shadow-lg'
          >
            {saving ? (
              <span className='flex items-center gap-2'>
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
          </motion.button>
        </div>
      </div>

      {/* Save Message */}
      {saveMessage && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className={`mb-4 px-4 py-3 rounded-lg ${
            saveMessage.includes('Error') 
              ? 'bg-red-900/50 border border-red-500 text-red-200' 
              : 'bg-green-900/50 border border-green-500 text-green-200'
          }`}
        >
          {saveMessage}
        </motion.div>
      )}
      
      <div className='mb-6'>
        <div className='flex items-center justify-center gap-3 mb-4'>
          <motion.h2
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            className='text-3xl font-bold text-center text-green-400'
          >
            AI-Arranged Playlist
          </motion.h2>
          {llmProvider && (
            <motion.span
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              className='text-xs bg-purple-600/80 px-3 py-1 rounded-full font-semibold'
            >
              Powered by {llmProvider}
            </motion.span>
          )}
        </div>
        
        {/* AI Reasoning Card */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className='mb-6'
        >
          <Card className='bg-gray-800/50 text-gray-200 border border-gray-700'>
            <CardContent>
              <h3 className='text-lg font-semibold text-green-300 mb-3 flex items-center gap-2'>
                <span className='text-xl'>🧠</span>
                AI Reasoning
              </h3>
              <p className='text-sm italic text-gray-300 leading-relaxed'>{reasoning}</p>
            </CardContent>
          </Card>
        </motion.div>

        {/* Energy Curve Visualization */}
        {arranged && arranged.some(t => t.energy !== undefined) && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className='mb-6'
          >
            <EnergyCurve tracks={arranged} />
          </motion.div>
        )}
      </div>

      {/* Arranged Tracks Grid */}
      <Card className='bg-gray-800/50 border border-gray-700'>
        <CardContent>
          <h3 className='text-lg font-semibold mb-4 text-gray-100'>
            Arranged Track Order ({arranged.length} tracks)
          </h3>
          <div className='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 max-h-[600px] overflow-y-auto'>
            <AnimatePresence>
              {arranged.map((t, i) => (
                <motion.div
                  key={t.id}
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0, scale: 0.9 }}
                  transition={{ delay: i * 0.03, duration: 0.3 }}
                  whileHover={{ scale: 1.02, y: -2 }}
                  className='bg-gray-700/50 rounded-lg p-4 border border-gray-600 hover:border-green-500/50 transition-all cursor-pointer'
                >
                  <div className='flex items-start gap-3'>
                    <motion.span
                      initial={{ scale: 0 }}
                      animate={{ scale: 1 }}
                      transition={{ delay: i * 0.03 + 0.1, type: "spring" }}
                      className='text-green-400 font-mono text-sm font-bold flex-shrink-0 mt-0.5'
                    >
                      {i + 1}.
                    </motion.span>
                    <div className='flex-1 min-w-0'>
                      <h4 className='font-semibold text-white text-sm truncate' title={t.name}>
                        {t.name}
                      </h4>
                      <p className='text-xs text-gray-400 mt-1 truncate' title={t.artist}>
                        {t.artist}
                      </p>
                      {t.album && (
                        <p className='text-xs text-gray-500 mt-1 truncate' title={t.album}>
                          {t.album}
                        </p>
                      )}
                      {t.energy !== undefined && (
                        <div className='flex items-center gap-2 mt-2'>
                          <div className='flex-1 bg-gray-600 rounded-full h-1.5'>
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${t.energy * 100}%` }}
                              transition={{ delay: i * 0.03 + 0.3, duration: 0.5 }}
                              className='bg-green-400 h-1.5 rounded-full'
                            />
                          </div>
                          <span className='text-xs text-gray-400'>{(t.energy * 100).toFixed(0)}%</span>
                        </div>
                      )}
                      {t.duration_ms && (
                        <span className='text-xs text-gray-500 mt-1 block'>
                          {Math.floor(t.duration_ms / 60000)}:{(Math.floor((t.duration_ms % 60000) / 1000)).toString().padStart(2, '0')}
                        </span>
                      )}
                    </div>
                  </div>
                </motion.div>
              ))}
            </AnimatePresence>
          </div>
        </CardContent>
      </Card>
    </motion.div>
  );
}
