import { mutation, query } from "./_generated/server";
import { v } from "convex/values";

const RANK_THRESHOLDS = [
  { min: 2_000_000, rank: "Maharaja" },
  { min: 500_000, rank: "Raja" },
  { min: 100_000, rank: "Zamindar" },
  { min: 25_000, rank: "Trailblazer" },
  { min: 5_000, rank: "Strider" },
  { min: 0, rank: "Pathfinder" },
];

function computeRank(totalArea: number): string {
  for (const t of RANK_THRESHOLDS) {
    if (totalArea >= t.min) return t.rank;
  }
  return "Pathfinder";
}

export const saveRun = mutation({
  args: {
    userId: v.string(),
    path: v.array(
      v.object({
        latitude: v.number(),
        longitude: v.number(),
        timestamp: v.number(),
      })
    ),
    distance: v.number(),
    duration: v.optional(v.number()),
    caloriesBurned: v.optional(v.number()),
    startTime: v.number(),
    endTime: v.number(),
    newTerritories: v.array(
      v.object({
        coordinates: v.array(
          v.object({ latitude: v.number(), longitude: v.number() })
        ),
        center: v.object({ latitude: v.number(), longitude: v.number() }),
        area: v.number(),
      })
    ),
  },
  handler: async (ctx, args) => {
    await ctx.db.insert("runs", {
      userId: args.userId,
      path: args.path,
      distance: args.distance,
      duration: args.duration,
      caloriesBurned: args.caloriesBurned,
      startTime: args.startTime,
      endTime: args.endTime,
    });

    const now = Date.now();
    let totalNewArea = 0;
    for (const t of args.newTerritories) {
      await ctx.db.insert("territory", {
        coordinates: t.coordinates,
        center: t.center,
        area: t.area,
        ownerId: args.userId,
        claimedAt: now,
      });
      totalNewArea += t.area;
    }

    const user = await ctx.db
      .query("users")
      .withIndex("by_clerkId", (q) => q.eq("clerkId", args.userId))
      .unique();

    if (user) {
      const today = new Date().toISOString().split("T")[0];
      const newTotalArea = user.totalArea + totalNewArea;
      const newTotalDistance = user.totalDistance + args.distance;

      let newStreak = user.currentStreak;
      if (user.lastRunDate !== today) {
        const yesterday = new Date();
        yesterday.setDate(yesterday.getDate() - 1);
        const yesterdayStr = yesterday.toISOString().split("T")[0];
        newStreak =
          user.lastRunDate === yesterdayStr ? user.currentStreak + 1 : 1;
      }

      await ctx.db.patch(user._id, {
        totalArea: newTotalArea,
        totalDistance: newTotalDistance,
        totalTerritories: user.totalTerritories + args.newTerritories.length,
        totalRuns: user.totalRuns + 1,
        currentStreak: newStreak,
        lastRunDate: today,
        rank: computeRank(newTotalArea),
      });

      if (user.mohallaId) {
        const mohalla = await ctx.db.get(user.mohallaId);
        if (mohalla) {
          await ctx.db.patch(user.mohallaId, {
            totalArea: mohalla.totalArea + totalNewArea,
            totalRuns: mohalla.totalRuns + 1,
          });
        }
      }

      const existingLog = await ctx.db
        .query("dailyLogs")
        .withIndex("by_user_date", (q) =>
          q.eq("userId", args.userId).eq("date", today)
        )
        .unique();

      if (existingLog) {
        await ctx.db.patch(existingLog._id, {
          distance: existingLog.distance + args.distance,
          duration: existingLog.duration + (args.duration || 0),
          caloriesBurned:
            existingLog.caloriesBurned + (args.caloriesBurned || 0),
          runsCompleted: existingLog.runsCompleted + 1,
          territoriesClaimed:
            existingLog.territoriesClaimed + args.newTerritories.length,
        });
      } else {
        await ctx.db.insert("dailyLogs", {
          userId: args.userId,
          date: today,
          distance: args.distance,
          duration: args.duration || 0,
          caloriesBurned: args.caloriesBurned || 0,
          waterGlasses: 0,
          runsCompleted: 1,
          territoriesClaimed: args.newTerritories.length,
        });
      }
    }
  },
});

export const getMyRuns = query({
  args: { userId: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("runs")
      .withIndex("by_user", (q) => q.eq("userId", args.userId))
      .order("desc")
      .collect();
  },
});
