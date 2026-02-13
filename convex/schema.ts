import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
    runs: defineTable({
        userId: v.string(),
        path: v.array(v.object({ latitude: v.number(), longitude: v.number(), timestamp: v.number() })),
        distance: v.number(),
        startTime: v.number(),
        endTime: v.number(),
    }).index("by_user", ["userId"]),
    territory: defineTable({
        // Using a simple array of points for a single polygon ring for MVP.
        // In production, might want nested arrays for Multipolygons.
        coordinates: v.array(v.object({ latitude: v.number(), longitude: v.number() })),
        center: v.object({ latitude: v.number(), longitude: v.number() }),
        area: v.number(), // approximate area in sq meters
        ownerId: v.string(),
        claimedAt: v.number(),
    }).index("by_owner", ["ownerId"]),
});
