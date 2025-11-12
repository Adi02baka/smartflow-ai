import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const musicEmojis = ['🎧', '🎵', '🎶', '🎼', '🎹', '🎸', '🎺', '🎷', '🎤', '🎪'];

const RotatingMusicEmoji = () => {
  const [currentIndex, setCurrentIndex] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentIndex((prevIndex) => (prevIndex + 1) % musicEmojis.length);
    }, 1500); // Change emoji every 1.5 seconds

    return () => clearInterval(interval);
  }, []);

  return (
    <span style={{ 
      display: 'inline-flex',
      alignItems: 'center',
      justifyContent: 'center',
      fontSize: '0.6em',
      lineHeight: 1,
      verticalAlign: 'baseline',
      marginLeft: '0.2em'
    }}>
      <AnimatePresence mode="wait">
        <motion.span
          key={currentIndex}
          initial={{ opacity: 0, scale: 0.5, rotate: -180 }}
          animate={{ opacity: 1, scale: 1, rotate: 0 }}
          exit={{ opacity: 0, scale: 0.5, rotate: 180 }}
          transition={{ duration: 0.4, ease: "easeInOut" }}
          style={{ 
            display: 'inline-block',
            fontSize: '1em'
          }}
        >
          {musicEmojis[currentIndex]}
        </motion.span>
      </AnimatePresence>
    </span>
  );
};

export default RotatingMusicEmoji;

