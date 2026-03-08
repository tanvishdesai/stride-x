import { query } from "./_generated/server";
import { v } from "convex/values";

export const getGlobalLeaderboard = query({
  args: { limit: v.optional(v.number()) },
  handler: async (ctx, args) => {
    const users = await ctx.db
      .query("users")
      .withIndex("by_totalArea")
      .order("desc")
      .take(args.limit || 50);

    const results = [];
    for (const user of users) {
      let mohallaName = "No Mohalla";
      if (user.mohallaId) {
        const mohalla = await ctx.db.get(user.mohallaId);
        if (mohalla) mohallaName = mohalla.name;
      }
      results.push({ ...user, mohallaName });
    }
    return results;
  },
});

export const getMohallaLeaderboard = query({
  args: { limit: v.optional(v.number()) },
  handler: async (ctx, args) => {
    const mohallas = await ctx.db.query("mohallas").collect();

    mohallas.sort((a, b) => b.totalArea - a.totalArea);

    return mohallas.slice(0, args.limit || 50);
  },
});

export const getUserStats = query({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    const user = await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", args.userId))
      .unique();

    if (!user) return null;

    const allUsers = await ctx.db
      .query("users")
      .withIndex("by_totalArea")
      .order("desc")
      .collect();

    const globalRank = allUsers.findIndex((u) => u._id === user._id) + 1;

    let mohallaName = "No Mohalla";
    let mohallaRank = 0;
    if (user.mohallaId) {
      const mohalla = await ctx.db.get(user.mohallaId);
      if (mohalla) {
        mohallaName = mohalla.name;
        const allMohallas = await ctx.db.query("mohallas").collect();
        allMohallas.sort((a, b) => b.totalArea - a.totalArea);
        mohallaRank =
          allMohallas.findIndex((m) => m._id === user.mohallaId) + 1;
      }
    }

    return {
      ...user,
      globalRank,
      mohallaName,
      mohallaRank,
      totalUsers: allUsers.length,
    };
  },
});
