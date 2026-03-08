import { query } from "./_generated/server";
import { v } from "convex/values";

export const getAllTerritory = query({
  args: {},
  handler: async (ctx) => {
    return await ctx.db.query("territory").collect();
  },
});

export const getTerritoriesByUser = query({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("territory")
      .withIndex("by_owner", (q) => q.eq("ownerId", args.userId))
      .collect();
  },
});

export const getAllTerritoryWithOwners = query({
  args: {},
  handler: async (ctx) => {
    const territories = await ctx.db.query("territory").collect();
    const ownerCache: Record<string, string> = {};
    const results = [];
    for (const t of territories) {
      if (!ownerCache[t.ownerId]) {
        const user = await ctx.db
          .query("users")
          .withIndex("by_clerkId", (q) => q.eq("clerkId", t.ownerId))
          .unique();
        ownerCache[t.ownerId] = user?.name || "Unknown";
      }
      results.push({ ...t, ownerName: ownerCache[t.ownerId] });
    }
    return results;
  },
});

export const getTerritoryStats = query({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    const territories = await ctx.db
      .query("territory")
      .withIndex("by_owner", (q) => q.eq("ownerId", args.userId))
      .collect();

    const totalArea = territories.reduce((sum, t) => sum + t.area, 0);
    return {
      count: territories.length,
      totalArea,
    };
  },
});
