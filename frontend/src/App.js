import React, { useState, useEffect } from 'react';
import { Card, CardContent } from './components/ui/Card';
import { Button } from './components/ui/Button';
import { ButtonsCard } from './components/ui/ButtonsCard';
import EnergyCurve from './components/EnergyCurve';
import PlaylistList from './components/PlaylistList';
import ArrangedList from './components/ArrangedList';
import SaveToSpotifyButton from './components/SaveToSpotifyButton';
import DecryptedText from './components/DecryptedText';
import { TextRevealCard, TextRevealCardDescription } from './components/ui/text-reveal-card';
import LiquidEther from './components/LiquidEther';
import { IconUserBolt, IconSettings, IconArrowLeft } from '@tabler/icons-react';
import './index.css';

// Backend URL - use environment variable or default to port 8000
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://127.0.0.1:8000';

function App() {
  const [token, setToken] = useState(null);
  const [error, setError] = useState(null);
  const [playlists, setPlaylists] = useState([]);
  const [selectedPlaylist, setSelectedPlaylist] = useState(null);
  const [tracks, setTracks] = useState([]);
  const [arrangedTracks, setArrangedTracks] = useState(null);
  const [reasoning, setReasoning] = useState('');
  const [loading, setLoading] = useState(false);
  const [arranging, setArranging] = useState(false);
  const [showToken, setShowToken] = useState(false);
  const [llmProvider, setLlmProvider] = useState(null);

  useEffect(() => {
    // Check for token or error in URL parameters after OAuth callback
    const urlParams = new URLSearchParams(window.location.search);
    const tokenParam = urlParams.get('token');
    const expiresInParam = urlParams.get('expires_in');
    const errorParam = urlParams.get('error');

    if (tokenParam) {
      setToken(tokenParam);
      // Store token in localStorage with expiration
      const expiresIn = expiresInParam ? parseInt(expiresInParam) : 3600; // Default 1 hour
      const expirationTime = Date.now() + (expiresIn * 1000);
      localStorage.setItem('spotify_token', tokenParam);
      localStorage.setItem('spotify_token_expires', expirationTime.toString());
      // Clean up URL
      window.history.replaceState({}, document.title, window.location.pathname);
      // Automatically fetch playlists after login
      fetchPlaylists(tokenParam);
    } else if (errorParam) {
      setError(`Login failed: ${errorParam}`);
      // Clean up URL
      window.history.replaceState({}, document.title, window.location.pathname);
    } else {
      // Check if token exists in localStorage and is not expired
      const storedToken = localStorage.getItem('spotify_token');
      const expirationTime = localStorage.getItem('spotify_token_expires');
      
      if (storedToken) {
        // Check if token is expired
        if (expirationTime && Date.now() > parseInt(expirationTime)) {
          // Token expired, clear it and prompt re-login
          localStorage.removeItem('spotify_token');
          localStorage.removeItem('spotify_token_expires');
          setError('Your session has expired. Please log in again.');
        } else {
          setToken(storedToken);
          fetchPlaylists(storedToken);
        }
      }
    }
  }, []);

  const fetchPlaylists = async (accessToken) => {
    setLoading(true);
    try {
      const response = await fetch(`${BACKEND_URL}/spotify/playlists?token=${accessToken}`);
      if (!response.ok) {
        // Check for 401/403 errors (token expired or invalid)
        if (response.status === 401 || response.status === 403) {
          // Clear invalid token and prompt re-login
          localStorage.removeItem('spotify_token');
          setToken(null);
          setError('Your session has expired. Please log in again.');
          return;
        }
        throw new Error('Failed to fetch playlists');
      }
      const data = await response.json();
      setPlaylists(data.playlists || []);
    } catch (err) {
      setError(`Error fetching playlists: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const fetchPlaylistTracks = async (playlistId) => {
    setLoading(true);
    setSelectedPlaylist(playlistId);
    setArrangedTracks(null);
    setReasoning('');
    try {
      // Token is optional - backend will use stored token and auto-refresh if needed
      const url = token 
        ? `${BACKEND_URL}/spotify/playlist/${playlistId}?token=${token}`
        : `${BACKEND_URL}/spotify/playlist/${playlistId}`;
      const response = await fetch(url);
      if (!response.ok) {
        throw new Error('Failed to fetch tracks');
      }
      const data = await response.json();
      setTracks(data.tracks || []);
    } catch (err) {
      setError(`Error fetching tracks: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const arrangePlaylist = async () => {
    if (!selectedPlaylist || !tracks.length) {
      setError('Please select a playlist with tracks first');
      return;
    }

    setArranging(true);
    setError(null);

    try {
      // First, validate the token before proceeding
      const validateResponse = await fetch(`${BACKEND_URL}/auth/validate?token=${encodeURIComponent(token)}`);
      if (validateResponse.ok) {
        const validateData = await validateResponse.json();
        if (!validateData.valid) {
          // Token is invalid, clear it and prompt re-login
          localStorage.removeItem('spotify_token');
          localStorage.removeItem('spotify_token_expires');
          setToken(null);
          setError(`Token validation failed: ${validateData.error}. Please log out and log back in.`);
          setArranging(false);
          return;
        }
      }

      // Filter out tracks without IDs
      const validTracks = tracks.filter(t => t.id);
      
      if (validTracks.length === 0) {
        throw new Error('No valid tracks found in playlist');
      }

      // First, get audio features for all tracks
      // Backend uses server-side stored token and auto-refreshes if needed
      const trackIds = validTracks.map(t => t.id).join(',');
      console.log(`Fetching audio features for ${validTracks.length} tracks...`);
      
      // Don't pass token - backend will use stored token and refresh automatically
      const featuresUrl = `${BACKEND_URL}/spotify/audio-features?ids=${encodeURIComponent(trackIds)}`;
      let featuresMap = {};
      
      // Try to fetch audio features, but continue even if it fails
      try {
        const featuresResponse = await fetch(featuresUrl);
        
        if (featuresResponse.ok) {
          const featuresData = await featuresResponse.json();
          if (featuresData.features) {
            featuresData.features.forEach(f => {
              if (f && f.id) {
                featuresMap[f.id] = f;
              }
            });
            console.log(`[OK] Fetched audio features for ${Object.keys(featuresMap).length} tracks`);
          }
        } else {
          // Audio features failed, but we can still proceed
          console.warn(`[WARNING] Failed to fetch audio features (${featuresResponse.status}) - continuing without them`);
          console.warn('LLM will arrange playlist based on track names and artists');
        }
      } catch (featuresError) {
        // Audio features failed, but we can still proceed
        console.warn('[WARNING] Error fetching audio features - continuing without them:', featuresError);
        console.warn('LLM will arrange playlist based on track names and artists');
      }

      // Merge tracks with their audio features
      const enrichedTracks = validTracks.map(track => {
        const features = featuresMap[track.id] || {};
        return {
          id: track.id,
          name: track.name,
          artist: track.artist,
          album: track.album,
          duration_ms: track.duration_ms,
          energy: features.energy,
          tempo: features.tempo,
          valence: features.valence,
          danceability: features.danceability
        };
      });

      // Call LLM arrangement endpoint
      const arrangeResponse = await fetch(`${BACKEND_URL}/ai/arrange-llm`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          playlist_id: selectedPlaylist,
          tracks: enrichedTracks
        })
      });

      if (!arrangeResponse.ok) {
        let errorMessage = 'Failed to arrange playlist';
        try {
          const errorData = await arrangeResponse.json();
          // Handle different error response formats
          if (typeof errorData === 'string') {
            errorMessage = errorData;
          } else if (errorData.detail) {
            errorMessage = typeof errorData.detail === 'string' 
              ? errorData.detail 
              : JSON.stringify(errorData.detail);
          } else if (errorData.error) {
            errorMessage = typeof errorData.error === 'string'
              ? errorData.error
              : JSON.stringify(errorData.error);
          } else if (errorData.message) {
            errorMessage = errorData.message;
          } else {
            errorMessage = JSON.stringify(errorData);
          }
        } catch (e) {
          errorMessage = `${errorMessage} (Status: ${arrangeResponse.status})`;
        }
        throw new Error(errorMessage);
      }

      const arrangeData = await arrangeResponse.json();
      setArrangedTracks(arrangeData.arranged_tracks);
      setReasoning(arrangeData.reasoning);
      setLlmProvider(arrangeData.llm_provider || 'Mixtral');
      
      // Log which LLM provider was used
      if (arrangeData.llm_provider) {
        console.log(`[OK] Playlist arranged using ${arrangeData.llm_provider}`);
      }
      
      // Note: Arrangement data is stored in state and will be available for comparison
      // The PlaylistCompare component will handle fetching from Convex if needed
    } catch (err) {
      // Extract error message properly
      let errorMessage = 'Unknown error occurred';
      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (typeof err === 'string') {
        errorMessage = err;
      } else if (err && typeof err === 'object') {
        errorMessage = err.message || err.error || JSON.stringify(err);
      }
      
      // Check if it's a 403 error and provide helpful message
      if (errorMessage.includes('403') || errorMessage.includes('forbidden')) {
        errorMessage = `${errorMessage}. Please try logging out and logging back in to refresh your token.`;
      }
      
      setError(`Error arranging playlist: ${errorMessage}`);
      console.error('Arrangement error:', err);
    } finally {
      setArranging(false);
    }
  };

  const handleLogin = () => {
    // Redirect user to FastAPI backend for Spotify OAuth login
    window.location.href = `${BACKEND_URL}/auth/login`;
  };

  const handleLogout = () => {
    localStorage.removeItem('spotify_token');
    localStorage.removeItem('spotify_token_expires');
    setToken(null);
    setError(null);
    setPlaylists([]);
    setSelectedPlaylist(null);
    setTracks([]);
    setArrangedTracks(null);
    setReasoning('');
    setLlmProvider(null);
  };

  // Show arranged view if arrangement is complete
  if (arrangedTracks && reasoning) {
    const selectedPlaylistData = playlists.find(p => p.id === selectedPlaylist);
    
    // Calculate energy stats for AIInsightCard
    const energyValues = arrangedTracks
      .map(t => t.energy)
      .filter(e => e !== undefined && e !== null);
    
    const energyStats = energyValues.length > 0 ? {
      peak: Math.round(Math.max(...energyValues) * 100),
      avg: Math.round((energyValues.reduce((a, b) => a + b, 0) / energyValues.length) * 100),
      low: Math.round(Math.min(...energyValues) * 100)
    } : { peak: 0, avg: 0, low: 0 };
    
    return (
      <div className='min-h-screen text-gray-100 relative overflow-hidden bg-black'>
        {/* Background */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none opacity-0">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-green-500 rounded-full blur-3xl" />
        </div>

        {/* Title in left corner */}
        <div className="absolute top-4 left-4 z-20">
          <div
            className="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
            style={{
              fontSize: 'clamp(2rem, 5vw, 4rem)',
              fontFamily: '"Times New Roman", Times, serif',
              fontWeight: 900,
            }}
          >
            <DecryptedText
              text="SmartFlow AI"
              speed={150}
              maxIterations={15}
              animateOn="view"
              sequential={true}
              revealDirection="start"
              className="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
              encryptedClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent opacity-50"
              parentClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
              style={{
                fontFamily: '"Times New Roman", Times, serif',
                fontWeight: 900,
                fontSize: 'inherit'
              }}
            />
          </div>
        </div>

        {/* Profile, Settings, Logout buttons in top-right corner */}
        <div className="absolute top-4 right-4 z-20 flex items-center gap-3">
          <button
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-neutral-700/80 text-neutral-200 hover:text-white transition-colors"
            title="Profile"
          >
            <IconUserBolt className="h-5 w-5" />
          </button>
          <button
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-neutral-700/80 text-neutral-200 hover:text-white transition-colors"
            title="Settings"
          >
            <IconSettings className="h-5 w-5" />
          </button>
          <button
            onClick={handleLogout}
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-red-600/80 text-neutral-200 hover:text-white transition-colors"
            title="Logout"
          >
            <IconArrowLeft className="h-5 w-5" />
          </button>
        </div>

        {/* Main Content Area */}
        <div className='flex-1 overflow-y-auto pt-8'>
          <div className='max-w-7xl mx-auto p-8 relative z-10 w-full'>
            <div className="flex gap-3 justify-center mt-4 mb-8">
              <Button
                onClick={() => {
                  setArrangedTracks(null);
                  setReasoning('');
                  setLlmProvider(null);
                }}
                className="bg-gray-700 hover:bg-gray-600"
              >
                ← Back
              </Button>
            </div>
          
          {/* Before/After Playlist Comparison */}
          <div className="mt-8">
            <div className='p-6 text-white'>
              <h2 className='text-2xl font-bold mb-6 text-center'>{selectedPlaylistData?.name || 'Playlist Comparison'}</h2>
              <div className='grid grid-cols-2 gap-8'>
                <div className='bg-white/10 rounded-xl p-4'>
                  <h3 className='text-xl font-semibold mb-3'>Original Order</h3>
                  <ul className='space-y-2'>
                    {tracks.map((track, i) => (
                      <li key={track.id || i} className='flex justify-between bg-white/5 p-2 rounded-md'>
                        <span>{i + 1}. {track.name}</span>
                        <span className='text-gray-400'>{track.artist}</span>
                      </li>
                    ))}
                  </ul>
                </div>
                <div className='bg-white/10 rounded-xl p-4'>
                  <h3 className='text-xl font-semibold mb-3'>AI Arranged</h3>
                  <ul className='space-y-2'>
                    {arrangedTracks.map((track, i) => (
                      <li key={track.id || i} className='flex justify-between bg-white/5 p-2 rounded-md'>
                        <span>{i + 1}. {track.name}</span>
                        <span className='text-gray-400'>{track.artist}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          </div>
          
          {/* Save to Spotify button */}
          <div className="mt-8 flex justify-center">
            <SaveToSpotifyButton 
              playlistId={selectedPlaylist}
              arrangedTracks={arrangedTracks}
              onSuccess={() => {}}
            />
          </div>
        </div>
        </div>
      </div>
    );
  }

  if (token) {
    const selectedPlaylistData = playlists.find(p => p.id === selectedPlaylist);
    
    return (
      <div className='min-h-screen text-gray-100 relative overflow-hidden bg-black'>
        {/* Background elements */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none opacity-0">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-green-500 rounded-full blur-3xl" />
          <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-emerald-500 rounded-full blur-3xl" />
        </div>

        {/* Title in left corner */}
        <div className="absolute top-4 left-4 z-20">
          <div
            className="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
            style={{
              fontSize: 'clamp(2rem, 5vw, 4rem)',
              fontFamily: '"Times New Roman", Times, serif',
              fontWeight: 900,
            }}
          >
            <DecryptedText
              text="SmartFlow AI"
              speed={150}
              maxIterations={15}
              animateOn="view"
              sequential={true}
              revealDirection="start"
              className="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
              encryptedClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent opacity-50"
              parentClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
              style={{
                fontFamily: '"Times New Roman", Times, serif',
                fontWeight: 900,
                fontSize: 'inherit'
              }}
            />
          </div>
        </div>

        {/* Profile, Settings, Logout buttons in top-right corner */}
        <div className="absolute top-4 right-4 z-20 flex items-center gap-3">
          <button
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-neutral-700/80 text-neutral-200 hover:text-white transition-colors"
            title="Profile"
          >
            <IconUserBolt className="h-5 w-5" />
          </button>
          <button
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-neutral-700/80 text-neutral-200 hover:text-white transition-colors"
            title="Settings"
          >
            <IconSettings className="h-5 w-5" />
          </button>
          <button
            onClick={handleLogout}
            className="p-2 rounded-lg bg-neutral-800/80 hover:bg-red-600/80 text-neutral-200 hover:text-white transition-colors"
            title="Logout"
          >
            <IconArrowLeft className="h-5 w-5" />
          </button>
        </div>

        {/* Main Content Area */}
        <div className='flex-1 overflow-y-auto pt-8'>
          <div className='max-w-7xl mx-auto p-8 relative z-10 w-full'>

          {/* Error Display */}
          {error && (
            <div className='bg-red-900/70 border border-red-500/50 text-red-200 px-6 py-4 rounded-xl mb-6 backdrop-blur-md shadow-lg max-w-2xl mx-auto w-full'>
              <div className="flex items-center justify-center gap-2">
                <span className="text-xl">⚠️</span>
                <span>{error}</span>
              </div>
            </div>
          )}

          {/* Main Content */}
          <div className='w-full flex flex-col items-center'>
            {/* Header with Refresh Button */}
            <div className='flex flex-col items-center mb-8 w-full'>
              <h2 className='text-4xl font-bold bg-gradient-to-r from-green-400 to-teal-400 bg-clip-text text-transparent mb-4 text-center'>
                Your Playlists
              </h2>
              <Button
                onClick={() => fetchPlaylists(token)}
                disabled={loading}
                className="px-4 py-2 text-sm"
              >
                {loading ? (
                  <span className="flex items-center gap-2">
                    <span className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    Loading...
                  </span>
                ) : (
                  'Refresh'
                )}
              </Button>
            </div>

            {/* Playlists Grid */}
            <PlaylistList
              playlists={playlists}
              onSelect={(playlist) => fetchPlaylistTracks(playlist.id)}
              loading={loading && playlists.length === 0}
            />
          </div>
          
          {/* Tracks Section - Show when playlist is selected */}
          {selectedPlaylist && (
            <div className='mt-12 w-full max-w-6xl mx-auto'>
              <Card variant="premium" className="p-8">
                <div className='flex flex-col items-center mb-6 text-center'>
                  <h2 className='text-3xl font-bold text-gray-100 mb-4'>
                    {selectedPlaylistData ? selectedPlaylistData.name : 'Tracks'}
                  </h2>
                  {tracks.length > 0 && (
                    <Button
                      onClick={arrangePlaylist}
                      disabled={arranging}
                      className="px-6 py-3"
                    >
                      {arranging ? (
                        <span className="flex items-center gap-2">
                          <span className="animate-spin">⚡</span>
                          Arranging...
                        </span>
                      ) : (
                        '🧠 Arrange with AI'
                      )}
                    </Button>
                  )}
                </div>
                {loading && !tracks.length ? (
                  <div className="flex justify-center items-center p-12">
                    <div className="w-12 h-12 border-4 border-green-500 border-t-transparent rounded-full animate-spin" />
                  </div>
                ) : tracks.length === 0 ? (
                  <p className='text-gray-400 text-center py-12'>Select a playlist to view tracks</p>
                ) : (
                  <>
                    {/* Energy Curve Visualization */}
                    {tracks.some(t => t.energy !== undefined) && (
                      <div className='mb-6'>
                        <EnergyCurve tracks={tracks} />
                      </div>
                    )}
                    
                    {/* Tracks Grid */}
                    <div className='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 max-h-[600px] overflow-y-auto justify-items-center'>
                        {tracks.map((track, index) => (
                          <div
                            key={track.id}
                            className="w-full max-w-sm"
                          >
                            <Card variant="glass" className="h-full w-full">
                              <CardContent className="p-4 flex items-start gap-3">
                                <span className='text-green-400 font-mono text-sm font-bold flex-shrink-0 mt-0.5'>
                                  {index + 1}.
                                </span>
                                <div className='flex-1 min-w-0'>
                                  <h4 className='font-semibold text-white text-sm truncate' title={track.name}>
                                    {track.name}
                                  </h4>
                                  <p className='text-xs text-gray-400 truncate' title={track.artist}>
                                    {track.artist}
                                  </p>
                                  {track.energy !== undefined && (
                                    <div className='flex items-center gap-2 mt-2'>
                                      <div className='flex-1 bg-gray-700 rounded-full h-1.5'>
                                        <div
                                          style={{ width: `${track.energy * 100}%` }}
                                          className='bg-gradient-to-r from-green-400 to-emerald-500 h-1.5 rounded-full'
                                        />
                                      </div>
                                      <span className='text-xs text-gray-400'>{(track.energy * 100).toFixed(0)}%</span>
                                    </div>
                                  )}
                                  {track.duration_ms && (
                                    <span className='text-xs text-gray-500 mt-1 block'>
                                      {Math.floor(track.duration_ms / 60000)}:{(Math.floor((track.duration_ms % 60000) / 1000)).toString().padStart(2, '0')}
                                    </span>
                                  )}
                                </div>
                              </CardContent>
                            </Card>
                          </div>
                        ))}
                    </div>
                  </>
                )}
              </Card>
            </div>
          )}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="h-screen w-screen relative bg-black overflow-hidden">
      <div style={{ width: '100%', height: '100%', position: 'absolute', top: 0, left: 0, zIndex: 0 }}>
        <LiquidEther
          colors={['#22C55E', '#10B981', '#14B8A6']}
          mouseForce={20}
          cursorSize={100}
          isViscous={false}
          viscous={30}
          iterationsViscous={32}
          iterationsPoisson={32}
          resolution={0.5}
          isBounce={false}
          autoDemo={true}
          autoSpeed={0.5}
          autoIntensity={2.2}
          takeoverDuration={0.25}
          autoResumeDelay={3000}
          autoRampDuration={0.6}
          style={{ width: '100%', height: '100%' }}
        />
      </div>
      {/* Content - Centered with button near footer */}
      <div
        style={{ 
          position: 'absolute',
          top: 0,
          left: 0,
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'flex-start',
          justifyContent: 'center',
          flexDirection: 'column',
          zIndex: 10,
          pointerEvents: 'none',
          paddingTop: 'clamp(8vh, 15vh, 20vh)',
          paddingBottom: 'clamp(4vh, 8vh, 12vh)'
        }}
      >
        {/* Container for Title and Subtitle - Aligned */}
        <div
          style={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            width: '100%',
            pointerEvents: 'none',
            position: 'relative'
          }}
        >
          {/* Shared width container for alignment */}
          <div
            style={{
              width: '100%',
              maxWidth: 'clamp(28rem, 95vw, 70rem)',
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              position: 'relative'
            }}
          >
            {/* SmartFlow AI Title - Centered */}
            <div
              className="text-center bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent relative z-20 leading-tight tracking-tight whitespace-nowrap"
              style={{ 
                margin: 0,
                padding: 0,
                pointerEvents: 'auto',
                fontSize: 'clamp(4rem, 12vw, 10rem)',
                fontFamily: '"Times New Roman", Times, serif',
                fontWeight: 900,
                fontStyle: 'normal',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                gap: '0.3em',
                width: '100%'
              }}
            >
              <DecryptedText
                text="SmartFlow AI"
                speed={150}
                maxIterations={15}
                animateOn="view"
                sequential={true}
                revealDirection="start"
                className="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
                encryptedClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent opacity-50"
                parentClassName="bg-gradient-to-r from-blue-400 via-cyan-400 to-white bg-clip-text text-transparent"
                style={{
                  fontFamily: '"Times New Roman", Times, serif',
                  fontWeight: 900,
                  fontSize: 'inherit'
                }}
              />
            </div>

            {/* Subtitle - Aligned to title's right edge, moved slightly left */}
            <div
              className='mt-6'
              style={{ 
                pointerEvents: 'auto',
                zIndex: 20,
                display: 'flex',
                justifyContent: 'flex-end',
                width: '100%',
                paddingRight: 'clamp(2rem, 4vw, 3rem)'
              }}
            >
              <TextRevealCard
                text="AI-powered playlist arranger for your Spotify"
                revealText="AI-powered playlist arranger for your Spotify"
                className="bg-transparent border-none p-2 w-auto"
              />
            </div>
          </div>
        </div>

        {/* Error Message */}
        {error && (
            <div
              className='bg-red-900/70 border border-red-500/50 text-red-200 px-6 py-4 rounded-xl backdrop-blur-md shadow-lg text-center mt-4'
              style={{ 
                pointerEvents: 'auto',
                zIndex: 20
              }}
            >
              {error}
            </div>
          )}

        {/* Login Button - Positioned closer to footer */}
        <div
          className="flex justify-center items-center"
          style={{ 
            pointerEvents: 'auto',
            zIndex: 20,
            width: '100%',
            display: 'flex',
            justifyContent: 'center',
            marginTop: 'auto',
            paddingTop: 'clamp(2rem, 6vh, 4rem)'
          }}
        >
          <button
            onClick={handleLogin}
            className="spotify-login-button"
            style={{
              padding: '16px 48px',
              borderRadius: '9999px',
              backgroundColor: '#1ED760',
              color: 'white',
              fontWeight: 'bold',
              letterSpacing: '0.1em',
              textTransform: 'uppercase',
              border: 'none',
              cursor: 'pointer',
              transition: 'all 0.2s ease',
              fontSize: '14px',
              minWidth: '200px',
              display: 'inline-block',
              textAlign: 'center'
            }}
          >
            Spotify
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;
