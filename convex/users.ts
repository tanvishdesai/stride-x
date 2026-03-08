import { mutation, query } from "./_generated/server";
import { v } from "convex/values";

export const getCurrentUser = query({
  handler: async (ctx) => {
    const identity = await ctx.auth.getUserIdentity();
    if (!identity) return null;

    return await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", identity.subject))
      .unique();
  },
});

export const createUser = mutation({
  args: {
    name: v.string(),
    email: v.string(),
    avatarUrl: v.optional(v.string()),
    mohallaId: v.optional(v.id("mohallas")),
  },
  handler: async (ctx, args) => {
    const identity = await ctx.auth.getUserIdentity();
    if (!identity) throw new Error("Not authenticated");

    const existing = await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", identity.subject))
      .unique();

    if (existing) return existing._id;

    const userId = await ctx.db.insert("users", {
      clerkId: identity.subject,
      name: args.name,
      email: args.email,
      avatarUrl: args.avatarUrl,
      mohallaId: args.mohallaId,
      totalArea: 0,
      totalDistance: 0,
      totalTerritories: 0,
      totalRuns: 0,
      currentStreak: 0,
      rank: "Pathfinder",
      joinedAt: Date.now(),
    });

    if (args.mohallaId) {
      const mohalla = await ctx.db.get(args.mohallaId);
      if (mohalla) {
        await ctx.db.patch(args.mohallaId, {
          memberCount: mohalla.memberCount + 1,
        });
      }
    }

    return userId;
  },
});

export const updateUser = mutation({
  args: {
    mohallaId: v.optional(v.id("mohallas")),
    name: v.optional(v.string()),
    avatarUrl: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    const identity = await ctx.auth.getUserIdentity();
    if (!identity) throw new Error("Not authenticated");

    const user = await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", identity.subject))
      .unique();

    if (!user) throw new Error("User not found");

    const updates: Record<string, any> = {};
    if (args.mohallaId !== undefined) updates.mohallaId = args.mohallaId;
    if (args.name !== undefined) updates.name = args.name;
    if (args.avatarUrl !== undefined) updates.avatarUrl = args.avatarUrl;

    await ctx.db.patch(user._id, updates);
  },
});

export const getUserById = query({
  args: { clerkId: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", args.clerkId))
      .unique();
  },
});

export const getDevUser = query({
  handler: async (ctx) => {
    return await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", "dev_user"))
      .unique();
  },
});

export const ensureDevUser = mutation({
  handler: async (ctx) => {
    const existing = await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", "dev_user"))
      .unique();

    if (existing) return existing._id;

    return await ctx.db.insert("users", {
      clerkId: "dev_user",
      name: "Dev User",
      email: "dev@stridex.app",
      totalArea: 0,
      totalDistance: 0,
      totalTerritories: 0,
      totalRuns: 0,
      currentStreak: 0,
      rank: "Pathfinder",
      joinedAt: Date.now(),
    });
  },
});
