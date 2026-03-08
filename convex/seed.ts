import { mutation } from "./_generated/server";

const MOHALLAS = [
  { name: "Sector 7", city: "Gandhinagar", state: "Gujarat" },
  { name: "Sector 21", city: "Gandhinagar", state: "Gujarat" },
  { name: "Infocity", city: "Gandhinagar", state: "Gujarat" },
  { name: "Kudasan", city: "Gandhinagar", state: "Gujarat" },
  { name: "Memnagar", city: "Ahmedabad", state: "Gujarat" },
  { name: "Navrangpura", city: "Ahmedabad", state: "Gujarat" },
  { name: "Satellite", city: "Ahmedabad", state: "Gujarat" },
  { name: "Vastrapur", city: "Ahmedabad", state: "Gujarat" },
];

const DEMO_USERS = [
  { name: "Arjun Patel", email: "arjun@demo.com", mohalla: 0, area: 185000, distance: 42000, territories: 23, runs: 15, streak: 7 },
  { name: "Priya Shah", email: "priya@demo.com", mohalla: 1, area: 142000, distance: 35000, territories: 18, runs: 12, streak: 5 },
  { name: "Rohan Desai", email: "rohan@demo.com", mohalla: 2, area: 98000, distance: 28000, territories: 14, runs: 10, streak: 3 },
  { name: "Ananya Joshi", email: "ananya@demo.com", mohalla: 3, area: 76000, distance: 22000, territories: 11, runs: 8, streak: 4 },
  { name: "Vikram Singh", email: "vikram@demo.com", mohalla: 4, area: 210000, distance: 55000, territories: 28, runs: 20, streak: 12 },
  { name: "Sneha Mehta", email: "sneha@demo.com", mohalla: 5, area: 63000, distance: 18000, territories: 9, runs: 7, streak: 2 },
  { name: "Karan Sharma", email: "karan@demo.com", mohalla: 6, area: 120000, distance: 32000, territories: 16, runs: 11, streak: 6 },
  { name: "Diya Reddy", email: "diya@demo.com", mohalla: 7, area: 45000, distance: 15000, territories: 7, runs: 6, streak: 1 },
  { name: "Aditya Gupta", email: "aditya@demo.com", mohalla: 0, area: 88000, distance: 25000, territories: 12, runs: 9, streak: 3 },
  { name: "Meera Nair", email: "meera@demo.com", mohalla: 1, area: 55000, distance: 16000, territories: 8, runs: 5, streak: 2 },
  { name: "Rahul Verma", email: "rahul@demo.com", mohalla: 2, area: 155000, distance: 40000, territories: 20, runs: 14, streak: 8 },
  { name: "Ishita Kapoor", email: "ishita@demo.com", mohalla: 4, area: 72000, distance: 20000, territories: 10, runs: 7, streak: 4 },
];

function computeRank(totalArea: number): string {
  if (totalArea >= 2_000_000) return "Maharaja";
  if (totalArea >= 500_000) return "Raja";
  if (totalArea >= 100_000) return "Zamindar";
  if (totalArea >= 25_000) return "Trailblazer";
  if (totalArea >= 5_000) return "Strider";
  return "Pathfinder";
}

function generateTerritory(
  centerLat: number,
  centerLng: number,
  sizeFactor: number
) {
  const offset = 0.001 * sizeFactor;
  const jitter = () => (Math.random() - 0.5) * offset * 0.3;
  return {
    coordinates: [
      { latitude: centerLat - offset + jitter(), longitude: centerLng - offset + jitter() },
      { latitude: centerLat - offset + jitter(), longitude: centerLng + offset + jitter() },
      { latitude: centerLat + offset + jitter(), longitude: centerLng + offset + jitter() },
      { latitude: centerLat + offset + jitter(), longitude: centerLng - offset + jitter() },
      { latitude: centerLat - offset + jitter(), longitude: centerLng - offset + jitter() },
    ],
    center: { latitude: centerLat, longitude: centerLng },
    area: sizeFactor * sizeFactor * 12000 + Math.random() * 5000,
  };
}

const LOCATION_CENTERS: Record<string, { lat: number; lng: number }> = {
  "Sector 7": { lat: 23.2156, lng: 72.6369 },
  "Sector 21": { lat: 23.2050, lng: 72.6450 },
  "Infocity": { lat: 23.1920, lng: 72.6280 },
  "Kudasan": { lat: 23.1850, lng: 72.6200 },
  "Memnagar": { lat: 23.0450, lng: 72.5460 },
  "Navrangpura": { lat: 23.0370, lng: 72.5600 },
  "Satellite": { lat: 23.0150, lng: 72.5250 },
  "Vastrapur": { lat: 23.0300, lng: 72.5150 },
};

export const seedDemoData = mutation({
  handler: async (ctx) => {
    const existingUsers = await ctx.db.query("users").collect();
    if (existingUsers.length > 2) {
      return { status: "skipped", message: "Database already has data. Clear it first to re-seed." };
    }

    const mohallaIds = [];
    for (const m of MOHALLAS) {
      const id = await ctx.db.insert("mohallas", {
        name: m.name,
        city: m.city,
        state: m.state,
        memberCount: 0,
        totalArea: 0,
        totalRuns: 0,
      });
      mohallaIds.push(id);
    }

    const mohallaTotals: Record<string, { area: number; runs: number; members: number }> = {};
    for (let i = 0; i < mohallaIds.length; i++) {
      mohallaTotals[mohallaIds[i]] = { area: 0, runs: 0, members: 0 };
    }

    for (const user of DEMO_USERS) {
      const mohallaId = mohallaIds[user.mohalla];
      const clerkId = `demo_${user.email.split("@")[0]}`;

      await ctx.db.insert("users", {
        clerkId,
        name: user.name,
        email: user.email,
        mohallaId,
        totalArea: user.area,
        totalDistance: user.distance,
        totalTerritories: user.territories,
        totalRuns: user.runs,
        currentStreak: user.streak,
        lastRunDate: new Date().toISOString().split("T")[0],
        rank: computeRank(user.area),
        joinedAt: Date.now() - Math.random() * 30 * 86400000,
      });

      mohallaTotals[mohallaId].area += user.area;
      mohallaTotals[mohallaId].runs += user.runs;
      mohallaTotals[mohallaId].members += 1;

      const mohallaName = MOHALLAS[user.mohalla].name;
      const center = LOCATION_CENTERS[mohallaName];
      if (center) {
        const numTerritories = Math.min(user.territories, 5);
        for (let t = 0; t < numTerritories; t++) {
          const offsetLat = (Math.random() - 0.5) * 0.01;
          const offsetLng = (Math.random() - 0.5) * 0.01;
          const territory = generateTerritory(
            center.lat + offsetLat,
            center.lng + offsetLng,
            1 + Math.random() * 2
          );
          await ctx.db.insert("territory", {
            coordinates: territory.coordinates,
            center: territory.center,
            area: territory.area,
            ownerId: clerkId,
            claimedAt: Date.now() - Math.random() * 14 * 86400000,
          });
        }
      }

      const today = new Date().toISOString().split("T")[0];
      await ctx.db.insert("dailyLogs", {
        userId: clerkId,
        date: today,
        distance: user.distance / user.runs + Math.random() * 1000,
        duration: 1800 + Math.random() * 3600,
        caloriesBurned: Math.round((user.distance / user.runs / 1000) * 60),
        waterGlasses: Math.floor(Math.random() * 8) + 1,
        runsCompleted: 1,
        territoriesClaimed: Math.floor(Math.random() * 3) + 1,
      });
    }

    for (const [mohallaId, totals] of Object.entries(mohallaTotals)) {
      await ctx.db.patch(mohallaId as any, {
        totalArea: totals.area,
        totalRuns: totals.runs,
        memberCount: totals.members,
      });
    }

    return {
      status: "success",
      message: `Seeded ${MOHALLAS.length} mohallas and ${DEMO_USERS.length} demo users with territories.`,
    };
  },
});

export const clearAllData = mutation({
  handler: async (ctx) => {
    const tables = ["users", "mohallas", "runs", "territory", "dailyLogs"] as const;
    let totalDeleted = 0;

    for (const table of tables) {
      const docs = await ctx.db.query(table).collect();
      for (const doc of docs) {
        await ctx.db.delete(doc._id);
        totalDeleted++;
      }
    }

    return { status: "success", message: `Deleted ${totalDeleted} documents.` };
  },
});
