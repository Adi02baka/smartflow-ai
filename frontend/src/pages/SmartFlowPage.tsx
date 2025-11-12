import { useSmartFlow } from '../hooks/useSmartFlow';
import ReactPlayer from 'react-player';
import PlaylistCompare from '../components/PlaylistCompare';

export default function SmartFlowPage() {
  const userId = 'demo-user';
  const playlistId = 'demo-playlist';
  const { playlist, currentTrack, isPlaying, playTrack, handlePause, handleSkip, handleLike } = useSmartFlow(playlistId, userId);

  return (
    <div className='flex min-h-screen bg-gradient-to-br from-black via-zinc-900 to-purple-900 text-white'>
      <aside className='w-64 p-6 border-r border-white/10'>
        <h1 className='text-3xl font-bold mb-8'>SmartFlow AI</h1>
        <nav className='flex flex-col gap-4'>
          <button>🏠 Home</button>
          <button>🎵 Playlists</button>
          <button>⚙️ Settings</button>
        </nav>
      </aside>
      <main className='flex-1 p-8 overflow-y-auto'>
        <h2 className='text-2xl font-semibold mb-4'>{playlist?.name || 'Loading...'}</h2>
        {playlist?.songs?.map((track: any, i: number) => (
          <div key={i} onClick={() => playTrack(track)} className='flex justify-between items-center bg-white/10 rounded-xl p-4 mb-3 cursor-pointer hover:bg-white/20 transition'>
            <div>
              <h3 className='text-lg font-medium'>{track.title || track.name}</h3>
              <p className='text-sm text-gray-400'>{track.artist}</p>
            </div>
            <span>▶️</span>
          </div>
        ))}
        {currentTrack && (
          <div className='mt-10 bg-white/10 backdrop-blur-lg p-6 rounded-2xl'>
            <h3 className='text-xl mb-2'>Now Playing: {currentTrack.title || currentTrack.name}</h3>
            <ReactPlayer url={currentTrack.audio_url} playing={isPlaying} controls onPause={() => handlePause(0)} onEnded={() => handleSkip(0)} />
            <div className='mt-4 flex gap-3'>
              <button onClick={handleLike}>❤️ Like</button>
              <button onClick={() => handleSkip(0)}>⏭️ Skip</button>
            </div>
          </div>
        )}
        <div className='mt-12'>
          <PlaylistCompare playlistId={playlistId} />
        </div>
      </main>
    </div>
  );
}

