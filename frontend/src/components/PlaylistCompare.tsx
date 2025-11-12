import React from 'react';
import { usePlaylistCompare } from '../hooks/usePlaylistCompare';

export default function PlaylistCompare({ playlistId }: { playlistId: string }) {
  const { before, after, showAfter, toggleView, playlist } = usePlaylistCompare(playlistId);
  
  // Helper to get song info - handles both IDs and song objects
  const getSongInfo = (item: any) => {
    if (typeof item === 'string') {
      // If it's an ID, find the song in the playlist's songs array
      const song = playlist?.songs?.find((s: any) => s._id === item || s.id === item);
      return song ? { title: song.title || song.name, artist: song.artist } : null;
    }
    return { title: item.title || item.name, artist: item.artist };
  };

  return (
    <div className='p-6 text-white'>
      <div className='flex justify-between items-center mb-6'>
        <h2 className='text-2xl font-bold'>{playlist?.name || 'Playlist'}</h2>
        <button onClick={toggleView} className='px-4 py-2 rounded-lg bg-purple-600 hover:bg-purple-700 transition'>
          {showAfter ? 'Show Original' : 'Show AI Arranged'}
        </button>
      </div>
      <div className='grid grid-cols-2 gap-8'>
        <div className='bg-white/10 rounded-xl p-4'>
          <h3 className='text-xl font-semibold mb-3'>Original Order</h3>
          <ul className='space-y-2'>
            {before.map((song: any, i: number) => {
              const info = getSongInfo(song);
              if (!info) return null;
              return (
                <li key={i} className='flex justify-between bg-white/5 p-2 rounded-md'>
                  <span>{i + 1}. {info.title}</span>
                  <span className='text-gray-400'>{info.artist}</span>
                </li>
              );
            })}
          </ul>
        </div>
        <div className='bg-white/10 rounded-xl p-4'>
          <h3 className='text-xl font-semibold mb-3'>AI Arranged</h3>
          <ul className='space-y-2'>
            {after.map((song: any, i: number) => {
              const info = getSongInfo(song);
              if (!info) return null;
              return (
                <li key={i} className='flex justify-between bg-white/5 p-2 rounded-md'>
                  <span>{i + 1}. {info.title}</span>
                  <span className='text-gray-400'>{info.artist}</span>
                </li>
              );
            })}
          </ul>
        </div>
      </div>
    </div>
  );
}

