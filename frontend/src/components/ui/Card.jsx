import React from 'react';
import { motion } from 'framer-motion';

export function Card({ children, className = '', variant = 'default', ...props }) {
  const baseClasses = 'rounded-2xl shadow-lg overflow-hidden backdrop-blur-md border transition-all duration-300';
  
  const variants = {
    default: 'bg-gray-800/60 border-gray-700 hover:border-green-500/50',
    glass: 'card-glass bg-gray-800/40 border-gray-700/50 hover:border-green-500/30 shadow-xl',
    gradient: 'bg-gradient-to-br from-gray-800/80 to-gray-900/80 border-gray-700 hover:border-green-500/50',
    premium: 'bg-gray-900/80 border-gray-700/50 hover:border-green-500/50 shadow-xl'
  };
  
  return (
    <motion.div
      className={`${baseClasses} ${variants[variant] || variants.default} ${className}`}
      whileHover={{ y: -4 }}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
      {...props}
    >
      {children}
    </motion.div>
  );
}

export function CardContent({ children, className = '', ...props }) {
  return (
    <div className={`p-6 ${className}`} {...props}>
      {children}
    </div>
  );
}

export function CardHeader({ children, className = '', ...props }) {
  return (
    <div className={`p-6 pb-4 ${className}`} {...props}>
      {children}
    </div>
  );
}

export function CardTitle({ children, className = '', ...props }) {
  return (
    <h3 className={`text-2xl font-bold text-white ${className}`} {...props}>
      {children}
    </h3>
  );
}

export function CardDescription({ children, className = '', ...props }) {
  return (
    <p className={`text-gray-400 mt-2 ${className}`} {...props}>
      {children}
    </p>
  );
}

