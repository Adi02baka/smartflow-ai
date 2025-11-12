import { mutation, query } from '../_generated/server';
import { v } from 'convex/values';

export const logFeedback = mutation({
  args: {
    userId: v.string(),
    playlistId: v.string(),
    trackId: v.string(),
    event: v.string(),
    duration: v.number(),
  },
  handler: async (ctx, args) => {
    await ctx.db.insert('feedback', {
      userId: args.userId,
      playlistId: args.playlistId,
      trackId: args.trackId,
      event: args.event,
      duration: args.duration,
      timestamp: Date.now(),
    });
  },
});

export const getAllFeedback = query({
  args: {},
  handler: async (ctx) => {
    return await ctx.db.query('feedback').collect();
  },
});

