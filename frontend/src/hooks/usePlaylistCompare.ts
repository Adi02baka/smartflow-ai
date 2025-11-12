import { useState } from 'react';
import { useQuery } from 'convex/react';
import { api } from '../../../convex/_generated/api';

export const usePlaylistCompare = (playlistId: string) => {
  const [showAfter, setShowAfter] = useState(false);
  const playlist = useQuery(api.playback.getPlaylistWithSongs, { playlistId });
  const toggleView = () => setShowAfter((p) => !p);
  const before = playlist?.beforeOrder || playlist?.songs || [];
  const after = playlist?.afterOrder || [];
  return { before, after, showAfter, toggleView, playlist };
};

