import { httpRouter } from "convex/server";
import { httpAction } from "./_generated/server";
import { api } from "./_generated/api";
import { v } from "convex/values";

const http = httpRouter();

// HTTP endpoint for saving playlists from FastAPI backend
http.route({
  path: "/api/savePlaylist",
  method: "POST",
  handler: httpAction(async (ctx, request) => {
    const body = await request.json();
    
    await ctx.runMutation(api.storePlaylist.savePlaylist, {
      userId: body.userId,
      playlistId: body.playlistId,
      name: body.name,
      tracks: body.tracks,
    });
    
    return new Response(JSON.stringify({ success: true }), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  }),
});

// HTTP endpoint for saving arrangements from FastAPI backend
http.route({
  path: "/api/saveArrangement",
  method: "POST",
  handler: httpAction(async (ctx, request) => {
    const body = await request.json();
    
    await ctx.runMutation(api.storePlaylist.saveArrangement, {
      playlistId: body.playlistId,
      arrangedTracks: body.arrangedTracks,
      reasoning: body.reasoning,
    });
    
    return new Response(JSON.stringify({ success: true }), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  }),
});

export default http;

