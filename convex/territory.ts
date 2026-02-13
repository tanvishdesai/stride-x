import { query } from "./_generated/server";
// import { v } from "convex/values";

export const getAllTerritory = query({
    args: {},
    handler: async (ctx) => {
        // MVP: Return all territory cells.
        return await ctx.db.query("territory").collect();
    }
});
