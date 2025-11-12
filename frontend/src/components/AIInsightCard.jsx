import React from 'react';
import { motion } from 'framer-motion';

export default function AIInsightCard({ reasoning, energyStats, llmProvider }) {
  if (!reasoning) return null;

  // Calculate energy stats from tracks if not provided
  const stats = energyStats || {
    peak: 0,
    avg: 0,
    low: 0
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
      className='bg-gradient-to-r from-green-500/10 via-emerald-600/10 to-teal-500/10 border border-green-500/30 backdrop-blur-md rounded-2xl p-8 mt-8 shadow-[0_0_30px_rgba(34,197,94,0.15)] hover:shadow-[0_0_40px_rgba(34,197,94,0.25)] transition-all duration-300 max-w-4xl mx-auto w-full'
    >
      <div className="flex flex-col items-center gap-3 mb-4 text-center">
        <motion.div
          animate={{ rotate: [0, 10, -10, 0] }}
          transition={{ duration: 2, repeat: Infinity, repeatDelay: 3 }}
          className="text-3xl"
        >
          🧠
        </motion.div>
        <div>
          <h3 className='text-2xl font-semibold text-green-400 mb-1'>
            AI Reasoning
          </h3>
          {llmProvider && (
            <p className='text-xs text-gray-400'>
              Powered by {llmProvider}
            </p>
          )}
        </div>
      </div>
      
      <p className='text-gray-200 leading-relaxed text-lg text-center'>
        {reasoning}
      </p>
    </motion.div>
  );
}

