import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
  users: defineTable({
    clerkId: v.string(),
    name: v.string(),
    email: v.string(),
    avatarUrl: v.optional(v.string()),
    mohallaId: v.optional(v.id("mohallas")),
    totalArea: v.number(),
    totalDistance: v.number(),
    totalTerritories: v.number(),
    totalRuns: v.number(),
    currentStreak: v.number(),
    lastRunDate: v.optional(v.string()),
    rank: v.string(),
    joinedAt: v.number(),
  })
    .index("by_clerkId", ["clerkId"])
    .index("by_mohalla", ["mohallaId"])
    .index("by_totalArea", ["totalArea"]),

  mohallas: defineTable({
    name: v.string(),
    city: v.string(),
    state: v.string(),
    memberCount: v.number(),
    totalArea: v.number(),
    totalRuns: v.number(),
  })
    .index("by_city", ["city"])
    .index("by_totalArea", ["totalArea"]),

  runs: defineTable({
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
  }).index("by_user", ["userId"]),

  territory: defineTable({
    coordinates: v.array(
      v.object({ latitude: v.number(), longitude: v.number() })
    ),
    center: v.object({ latitude: v.number(), longitude: v.number() }),
    area: v.number(),
    ownerId: v.string(),
    claimedAt: v.number(),
  }).index("by_owner", ["ownerId"]),

  dailyLogs: defineTable({
    userId: v.string(),
    date: v.string(),
    distance: v.number(),
    duration: v.number(),
    caloriesBurned: v.number(),
    waterGlasses: v.number(),
    runsCompleted: v.number(),
    territoriesClaimed: v.number(),
  }).index("by_user_date", ["userId", "date"]),
});
