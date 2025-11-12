import { mutation, query } from './_generated/server';
import { v } from 'convex/values';

export const savePlaylist = mutation({
  args: {
    userId: v.string(),
    playlistId: v.string(),
    name: v.string(),
    tracks: v.array(v.object({
      id: v.string(),
      name: v.string(),
      artist: v.string(),
      tempo: v.optional(v.number()),
      energy: v.optional(v.number()),
      valence: v.optional(v.number()),
      danceability: v.optional(v.number())
    })),
  },
  handler: async (ctx, args) => {
    await ctx.db.insert('playlists', {
      ...args,
      arrangedTracks: [],
      reasoning: '',
      createdAt: Date.now()
    });
  }
});

export const getPlaylists = query({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db.query('playlists').filter(q => q.eq(q.field('userId'), args.userId)).collect();
  }
});

export const saveArrangement = mutation({
  args: {
    playlistId: v.string(),
    arrangedTracks: v.array(v.string()),
    reasoning: v.string(),
  },
  handler: async (ctx, args) => {
    const playlist = await ctx.db.query('playlists').filter(q => q.eq(q.field('playlistId'), args.playlistId)).first();
    if (playlist) {
      await ctx.db.patch(playlist._id, {
        arrangedTracks: args.arrangedTracks,
        reasoning: args.reasoning
      });
    }
  }
});

