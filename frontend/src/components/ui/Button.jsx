import React from 'react';
import { motion } from 'framer-motion';

export function Button({ children, className = '', onClick, disabled, ...props }) {
  return (
    <motion.button
      whileHover={!disabled ? { scale: 1.05 } : {}}
      whileTap={!disabled ? { scale: 0.95 } : {}}
      onClick={onClick}
      disabled={disabled}
      className={`
        px-6 py-3 rounded-xl font-semibold text-white
        bg-gradient-to-r from-green-500 to-emerald-600
        hover:shadow-[0_0_20px_rgba(34,197,94,0.5)]
        active:shadow-[0_0_10px_rgba(34,197,94,0.3)]
        transition-all duration-300
        disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:shadow-none
        ${className}
      `}
      {...props}
    >
      {children}
    </motion.button>
  );
}

