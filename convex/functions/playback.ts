import { mutation, query } from '../_generated/server';
import { v } from 'convex/values';

export const startPlaybackSession = mutation({
  args: {
    userId: v.string(),
    playlistId: v.string(),
    trackId: v.string(),
  },
  handler: async (ctx, args) => {
    return await ctx.db.insert('playback_sessions', {
      userId: args.userId,
      playlistId: args.playlistId,
      currentTrackId: args.trackId,
      position: 0,
      status: 'playing',
      startedAt: Date.now(),
      updatedAt: Date.now(),
    });
  },
});

export const updatePlaybackStatus = mutation({
  args: {
    sessionId: v.id('playback_sessions'),
    position: v.number(),
    status: v.string(),
  },
  handler: async (ctx, args) => {
    await ctx.db.patch(args.sessionId, {
      position: args.position,
      status: args.status,
      updatedAt: Date.now(),
    });
  },
});

export const getPlaylistWithSongs = query({
  args: { playlistId: v.string() },
  handler: async (ctx, args) => {
    const playlist = await ctx.db
      .query('playlists')
      .filter((q) => q.eq(q.field('playlistId'), args.playlistId))
      .first();
    
    if (!playlist) {
      return null;
    }

    // If playlist has arrangedOrder, use that; otherwise use arrangedTracks or tracks
    const songIds = playlist.arrangedOrder || playlist.arrangedTracks || playlist.songs || [];
    
    // If we have song IDs, fetch them from the songs table
    if (songIds.length > 0 && typeof songIds[0] === 'string') {
      const songs = await Promise.all(
        songIds.map((id) => {
          try {
            return ctx.db.get(id as any);
          } catch {
            return null;
          }
        })
      );
      return { ...playlist, songs: songs.filter(Boolean) };
    }

    // Otherwise, return tracks from the playlist
    return { ...playlist, songs: playlist.tracks || [] };
  },
});

