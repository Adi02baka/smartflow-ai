import { mutation } from './_generated/server';
import { v } from 'convex/values';

export const arrangePlaylist = mutation({
  args: {
    playlistId: v.string(),
    arrangedOrder: v.array(v.string()),
  },
  handler: async (ctx, args) => {
    const playlist = await ctx.db
      .query('playlists')
      .filter((q) => q.eq(q.field('playlistId'), args.playlistId))
      .first();
    
    if (!playlist) {
      throw new Error('Playlist not found');
    }

    // Store the current order as beforeOrder (use songs if no beforeOrder exists), and the new order as afterOrder
    const beforeOrder = playlist.beforeOrder || playlist.songs || [];
    
    await ctx.db.patch(playlist._id, {
      beforeOrder: beforeOrder,
      afterOrder: args.arrangedOrder,
      arrangedOrder: args.arrangedOrder,
    });

    return {
      message: 'Playlist arranged',
      before: beforeOrder,
      after: args.arrangedOrder,
    };
  },
});

