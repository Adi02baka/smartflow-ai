import { useState } from 'react';
import { useQuery, useMutation } from 'convex/react';
import { api } from '../../../convex/_generated/api';

export const useSmartFlow = (playlistId: string, userId: string) => {
  const [currentTrack, setCurrentTrack] = useState<any>(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);

  const playlist = useQuery(api.playback.getPlaylistWithSongs, { playlistId });
  const startSession = useMutation(api.playback.startPlaybackSession);
  const updateSession = useMutation(api.playback.updatePlaybackStatus);
  const logFeedback = useMutation(api.feedback.logFeedback);

  const playTrack = async (track: any) => {
    setCurrentTrack(track);
    setIsPlaying(true);
    const res = await startSession({ userId, playlistId, trackId: track._id || track.id });
    setSessionId(res?._id || null);
    await logFeedback({ userId, playlistId, trackId: track._id || track.id, event: 'play', duration: 0 });
  };

  const handlePause = async (position: number) => {
    setIsPlaying(false);
    if (sessionId) await updateSession({ sessionId, position, status: 'paused' });
    await logFeedback({ userId, playlistId, trackId: currentTrack?._id || currentTrack?.id, event: 'pause', duration: position });
  };

  const handleSkip = async (position: number) => {
    await logFeedback({ userId, playlistId, trackId: currentTrack?._id || currentTrack?.id, event: 'skip', duration: position });
  };

  const handleLike = async () => {
    await logFeedback({ userId, playlistId, trackId: currentTrack?._id || currentTrack?.id, event: 'like', duration: 0 });
  };

  return { playlist, currentTrack, isPlaying, playTrack, handlePause, handleSkip, handleLike };
};

