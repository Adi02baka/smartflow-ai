import React from 'react';
import { motion } from 'framer-motion';
import { Card, CardContent } from './ui/Card';
import { Button } from './ui/Button';

export default function PlaylistList({ playlists, onSelect, loading }) {
  if (loading && playlists.length === 0) {
    return (
      <div className="flex justify-center items-center p-12">
        <motion.div
          animate={{ rotate: 360 }}
          transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
          className="w-12 h-12 border-4 border-green-500 border-t-transparent rounded-full"
        />
      </div>
    );
  }

  if (playlists.length === 0) {
    return (
      <div className="text-center p-12 text-gray-400">
        <p>No playlists found. Create a playlist on Spotify to get started!</p>
      </div>
    );
  }

  return (
    <div className='grid md:grid-cols-3 sm:grid-cols-2 gap-6 p-6 justify-items-center max-w-6xl mx-auto w-full'>
      {playlists.map((p, i) => (
        <motion.div
          key={p.id}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: i * 0.1, duration: 0.5 }}
          whileHover={{ scale: 1.05, y: -8 }}
          className="cursor-pointer w-full max-w-sm"
        >
          <Card variant="premium" className="h-full w-full">
            <CardContent className="p-6 flex flex-col items-center h-full">
              <h3 className='text-xl font-semibold text-white mb-2 text-center line-clamp-2'>
                {p.name}
              </h3>
              <p className='text-sm text-gray-400 mb-4'>
                {p.tracks} {p.tracks === 1 ? 'track' : 'tracks'}
              </p>
              <Button
                onClick={() => onSelect(p)}
                className="w-full"
              >
                Arrange with SmartFlow
              </Button>
            </CardContent>
          </Card>
        </motion.div>
      ))}
    </div>
  );
}
