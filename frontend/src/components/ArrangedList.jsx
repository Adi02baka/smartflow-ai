import React from 'react';
import { motion } from 'framer-motion';
import { Card, CardContent } from './ui/Card';
import EnergyCurve from './EnergyCurve';

export default function ArrangedList({ arrangedTracks, energyStats }) {
  if (!arrangedTracks || arrangedTracks.length === 0) {
    return null;
  }

  return (
    <div className='w-full max-w-6xl mx-auto'>
      <Card variant="premium" className="p-8">
        <motion.h2
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className='text-4xl font-bold bg-gradient-to-r from-green-400 via-teal-400 to-cyan-400 bg-clip-text text-transparent mb-6 text-center'
        >
          Arranged Playlist ({arrangedTracks.length} tracks)
        </motion.h2>
        
        {/* Energy Curve Visualization */}
        {arrangedTracks.some(t => t.energy !== undefined) && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="mb-8"
          >
            <EnergyCurve tracks={arrangedTracks} />
          </motion.div>
        )}
        
        <div className='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 justify-items-center'>
          {arrangedTracks.map((track, idx) => (
            <motion.div
              key={track.id || idx}
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: idx * 0.03, duration: 0.3 }}
              whileHover={{ scale: 1.03, y: -4 }}
              className="w-full max-w-sm"
            >
              <Card variant="glass" className="h-full w-full hover:shadow-[0_0_15px_rgba(34,197,94,0.3)] transition-all">
                <CardContent className="p-4 flex items-center gap-4">
                  <div className='w-12 h-12 bg-gradient-to-br from-green-500/30 to-emerald-600/30 text-green-400 font-bold flex items-center justify-center rounded-full flex-shrink-0 border border-green-500/50 shadow-lg'>
                    {idx + 1}
                  </div>
                  <div className="flex-1 min-w-0">
                    <h3 className='font-semibold text-white truncate mb-1' title={track.name}>
                      {track.name}
                    </h3>
                    <p className='text-sm text-gray-400 truncate mb-2' title={track.artist}>
                      {track.artist}
                    </p>
                    {track.album && (
                      <p className='text-xs text-gray-500 truncate mb-2' title={track.album}>
                        {track.album}
                      </p>
                    )}
                    {track.energy !== undefined && (
                      <div className="mt-2 flex items-center gap-2">
                        <div className="flex-1 bg-gray-700 rounded-full h-1.5 overflow-hidden">
                          <motion.div
                            initial={{ width: 0 }}
                            animate={{ width: `${track.energy * 100}%` }}
                            transition={{ delay: idx * 0.03 + 0.2, duration: 0.5 }}
                            className="bg-gradient-to-r from-green-400 to-emerald-500 h-full rounded-full"
                          />
                        </div>
                        <span className='text-xs text-gray-400 font-semibold'>
                          {(track.energy * 100).toFixed(0)}%
                        </span>
                      </div>
                    )}
                    {track.duration_ms && (
                      <span className='text-xs text-gray-500 mt-2 block'>
                        {Math.floor(track.duration_ms / 60000)}:{(Math.floor((track.duration_ms % 60000) / 1000)).toString().padStart(2, '0')}
                      </span>
                    )}
                  </div>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </div>
      </Card>
    </div>
  );
}

