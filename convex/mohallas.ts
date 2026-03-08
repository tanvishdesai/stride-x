import { mutation, query } from "./_generated/server";
import { v } from "convex/values";

export const getOrCreateMohalla = mutation({
  args: {
    name: v.string(),
    city: v.string(),
    state: v.string(),
  },
  handler: async (ctx, args) => {
    const existing = await ctx.db
      .query("mohallas")
      .withIndex("by_city", (q) => q.eq("city", args.city))
      .filter((q) => q.eq(q.field("name"), args.name))
      .unique();

    if (existing) return existing._id;

    return await ctx.db.insert("mohallas", {
      name: args.name,
      city: args.city,
      state: args.state,
      memberCount: 0,
      totalArea: 0,
      totalRuns: 0,
    });
  },
});

export const getMohallasByCity = query({
  args: { city: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("mohallas")
      .withIndex("by_city", (q) => q.eq("city", args.city))
      .collect();
  },
});

export const getAllMohallas = query({
  handler: async (ctx) => {
    return await ctx.db.query("mohallas").collect();
  },
});

export const getMohallaById = query({
  args: { id: v.id("mohallas") },
  handler: async (ctx, args) => {
    return await ctx.db.get(args.id);
  },
});
