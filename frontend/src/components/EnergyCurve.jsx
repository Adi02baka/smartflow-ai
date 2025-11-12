import React from 'react';
import { motion } from 'framer-motion';

export default function EnergyCurve({ tracks = [] }) {
  if (!tracks || tracks.length === 0) {
    return null;
  }

  // Extract energy values, defaulting to 0.5 if not available
  const energyValues = tracks.map(track => track.energy ?? 0.5);
  const maxEnergy = Math.max(...energyValues, 1);
  const minEnergy = Math.min(...energyValues, 0);

  // Normalize to 0-1 range for visualization
  const normalized = energyValues.map(energy => 
    maxEnergy !== minEnergy 
      ? (energy - minEnergy) / (maxEnergy - minEnergy)
      : 0.5
  );

  // Calculate points for smooth curve
  const width = 100; // percentage
  const height = 60; // percentage
  const pointSpacing = normalized.length > 1 ? width / (normalized.length - 1) : 0;

  // Create SVG path for smooth curve (optimized for performance)
  const pathPoints = normalized.length > 1
    ? normalized.map((value, index) => {
        const x = index * pointSpacing;
        const y = height - (value * height);
        return `${index === 0 ? 'M' : 'L'} ${x} ${y}`;
      }).join(' ')
    : `M 0 ${height} L ${width} ${height}`;

  // Create area under curve
  const areaPath = normalized.length > 1
    ? `${pathPoints} L ${width} ${height} L 0 ${height} Z`
    : `M 0 ${height} L ${width} ${height} L ${width} ${height} L 0 ${height} Z`;

  return (
    <div className="w-full bg-gradient-to-br from-gray-800/60 to-gray-900/60 backdrop-blur-md rounded-xl p-6 border border-gray-700/50 shadow-lg">
      <h4 className="text-lg font-semibold text-gray-200 mb-4 flex items-center gap-2">
        <motion.span
          animate={{ scale: [1, 1.2, 1] }}
          transition={{ duration: 2, repeat: Infinity }}
          className="w-3 h-3 bg-green-400 rounded-full"
        />
        <span className="bg-gradient-to-r from-green-400 to-teal-400 bg-clip-text text-transparent">
          Energy Flow Curve
        </span>
      </h4>
      <div className="relative w-full bg-gray-900/30 rounded-lg p-2" style={{ height: '140px' }}>
        <svg
          viewBox={`0 0 ${width} ${height}`}
          preserveAspectRatio="none"
          className="w-full h-full"
        >
          {/* Grid lines */}
          {[0, 25, 50, 75, 100].map(y => (
            <line
              key={y}
              x1="0"
              y1={y * height / 100}
              x2={width}
              y2={y * height / 100}
              stroke="rgba(75, 85, 99, 0.3)"
              strokeWidth="0.5"
            />
          ))}
          
          {/* Area under curve */}
          <motion.path
            d={areaPath}
            fill="url(#energyGradient)"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 1 }}
          />
          
          {/* Energy curve line */}
          <motion.path
            d={pathPoints}
            fill="none"
            stroke="#10b981"
            strokeWidth="1.5"
            strokeLinecap="round"
            strokeLinejoin="round"
            initial={{ pathLength: 0 }}
            animate={{ pathLength: 1 }}
            transition={{ duration: 1.5, ease: "easeInOut" }}
          />
          
          {/* Gradient definition */}
          <defs>
            <linearGradient id="energyGradient" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="rgba(16, 185, 129, 0.3)" />
              <stop offset="100%" stopColor="rgba(16, 185, 129, 0.05)" />
            </linearGradient>
          </defs>
          
          {/* Data points */}
          {normalized.map((value, index) => {
            const x = index * pointSpacing;
            const y = height - (value * height);
            return (
              <motion.circle
                key={index}
                cx={x}
                cy={y}
                r="1.5"
                fill="#10b981"
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                transition={{ delay: index * 0.05, duration: 0.3 }}
              />
            );
          })}
        </svg>
        
        {/* Labels */}
        <div className="absolute bottom-2 left-0 right-0 flex justify-between text-xs text-gray-400 px-2">
          <span className="font-semibold">Start</span>
          <span className="font-semibold">Mid</span>
          <span className="font-semibold">End</span>
        </div>
      </div>
      
      {/* Stats */}
      <div className="flex justify-between items-center mt-4 pt-4 border-t border-gray-700/50">
        <div className="text-center flex-1">
          <p className="text-xs text-gray-400 mb-1">Peak Energy</p>
          <p className="text-lg font-bold text-green-400">{(maxEnergy * 100).toFixed(0)}%</p>
        </div>
        <div className="text-center flex-1 border-l border-r border-gray-700/50">
          <p className="text-xs text-gray-400 mb-1">Average</p>
          <p className="text-lg font-bold text-teal-400">
            {((energyValues.reduce((a, b) => a + b, 0) / energyValues.length) * 100).toFixed(0)}%
          </p>
        </div>
        <div className="text-center flex-1">
          <p className="text-xs text-gray-400 mb-1">Low</p>
          <p className="text-lg font-bold text-cyan-400">{(minEnergy * 100).toFixed(0)}%</p>
        </div>
      </div>
    </div>
  );
}

