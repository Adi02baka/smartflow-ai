import { defineSchema, defineTable } from 'convex/server';
import { v } from 'convex/values';

export default defineSchema({
  users: defineTable({
    spotifyId: v.string(),
    displayName: v.optional(v.string()),
    accessToken: v.optional(v.string()),
    refreshToken: v.optional(v.string()),
    username: v.optional(v.string()),
    email: v.optional(v.string()),
    avatar_url: v.optional(v.string()),
  }),

  playlists: defineTable({
    userId: v.string(),
    playlistId: v.string(),
    name: v.string(),
    description: v.optional(v.string()),
    tracks: v.array(v.object({
      id: v.string(),
      name: v.string(),
      artist: v.string(),
      tempo: v.optional(v.number()),
      energy: v.optional(v.number()),
      valence: v.optional(v.number()),
      danceability: v.optional(v.number())
    })),
    arrangedTracks: v.optional(v.array(v.string())),
    arrangedOrder: v.optional(v.array(v.string())),
    songs: v.optional(v.array(v.string())),
    beforeOrder: v.optional(v.array(v.string())),
    afterOrder: v.optional(v.array(v.string())),
    reasoning: v.optional(v.string()),
    createdAt: v.number()
  }),

  songs: defineTable({
    title: v.string(),
    artist: v.string(),
    duration: v.number(),
    platform: v.string(),
    platform_id: v.string(),
    thumbnail_url: v.optional(v.string()),
    audio_url: v.string(),
  }),

  playback_sessions: defineTable({
    userId: v.string(),
    playlistId: v.string(),
    currentTrackId: v.string(),
    position: v.number(),
    status: v.string(),
    startedAt: v.number(),
    updatedAt: v.number(),
  }),

  feedback: defineTable({
    userId: v.string(),
    playlistId: v.string(),
    trackId: v.string(),
    event: v.string(),
    timestamp: v.number(),
    duration: v.number(),
  }),

  models: defineTable({
    version: v.string(),
    createdAt: v.number(),
    notes: v.string(),
  }),
});

