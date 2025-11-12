import { mutation, query } from '../_generated/server';
import { v } from 'convex/values';

export const registerModel = mutation({
  args: {
    version: v.string(),
    notes: v.string(),
  },
  handler: async (ctx, args) => {
    await ctx.db.insert('models', {
      version: args.version,
      notes: args.notes,
      createdAt: Date.now(),
    });
  },
});

export const getLatestModel = query({
  args: {},
  handler: async (ctx) => {
    const models = await ctx.db.query('models').collect();
    return models.sort((a, b) => b.createdAt - a.createdAt)[0] || null;
  },
});

