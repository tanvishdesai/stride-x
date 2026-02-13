import { mutation, query } from "./_generated/server";
import { v } from "convex/values";

export const saveRun = mutation({
    args: {
        userId: v.string(),
        path: v.array(v.object({ latitude: v.number(), longitude: v.number(), timestamp: v.number() })),
        distance: v.number(),
        startTime: v.number(),
        endTime: v.number(),
        // New territories found in this run
        newTerritories: v.array(v.object({
            coordinates: v.array(v.object({ latitude: v.number(), longitude: v.number() })),
            center: v.object({ latitude: v.number(), longitude: v.number() }),
            area: v.number()
        }))
    },
    handler: async (ctx, args) => {
        // Save run
        await ctx.db.insert("runs", {
            userId: args.userId,
            path: args.path,
            distance: args.distance,
            startTime: args.startTime,
            endTime: args.endTime,
        });

        // Save territories
        const now = Date.now();
        for (const t of args.newTerritories) {
            await ctx.db.insert("territory", {
                coordinates: t.coordinates,
                center: t.center,
                area: t.area,
                ownerId: args.userId,
                claimedAt: now
            });
        }
    },
});

export const getMyRuns = query({
    args: { userId: v.string() },
    handler: async (ctx, args) => {
        return await ctx.db.query("runs").withIndex("by_user", q => q.eq("userId", args.userId)).order("desc").collect();
    }
});
