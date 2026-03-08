import { mutation, query } from "./_generated/server";
import { v } from "convex/values";

export const getDailyLog = query({
  args: { userId: v.string(), date: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("dailyLogs")
      .withIndex("by_user_date", (q) =>
        q.eq("userId", args.userId).eq("date", args.date)
      )
      .unique();
  },
});

export const getWeeklyLogs = query({
  args: { userId: v.string(), dates: v.array(v.string()) },
  handler: async (ctx, args) => {
    const logs = [];
    for (const date of args.dates) {
      const log = await ctx.db
        .query("dailyLogs")
        .withIndex("by_user_date", (q) =>
          q.eq("userId", args.userId).eq("date", date)
        )
        .unique();
      logs.push(
        log || {
          date,
          distance: 0,
          duration: 0,
          caloriesBurned: 0,
          waterGlasses: 0,
          runsCompleted: 0,
          territoriesClaimed: 0,
        }
      );
    }
    return logs;
  },
});

export const addWaterGlass = mutation({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    const today = new Date().toISOString().split("T")[0];
    const existing = await ctx.db
      .query("dailyLogs")
      .withIndex("by_user_date", (q) =>
        q.eq("userId", args.userId).eq("date", today)
      )
      .unique();

    if (existing) {
      await ctx.db.patch(existing._id, {
        waterGlasses: existing.waterGlasses + 1,
      });
      return existing.waterGlasses + 1;
    }

    await ctx.db.insert("dailyLogs", {
      userId: args.userId,
      date: today,
      distance: 0,
      duration: 0,
      caloriesBurned: 0,
      waterGlasses: 1,
      runsCompleted: 0,
      territoriesClaimed: 0,
    });
    return 1;
  },
});

export const removeWaterGlass = mutation({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    const today = new Date().toISOString().split("T")[0];
    const existing = await ctx.db
      .query("dailyLogs")
      .withIndex("by_user_date", (q) =>
        q.eq("userId", args.userId).eq("date", today)
      )
      .unique();

    if (existing && existing.waterGlasses > 0) {
      await ctx.db.patch(existing._id, {
        waterGlasses: existing.waterGlasses - 1,
      });
      return existing.waterGlasses - 1;
    }
    return 0;
  },
});
