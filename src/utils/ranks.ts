export interface RankInfo {
  name: string;
  minArea: number;
  color: string;
  icon: string;
}

export const RANKS: RankInfo[] = [
  { name: "Pathfinder", minArea: 0, color: "#78909C", icon: "shoe-print" },
  { name: "Strider", minArea: 5_000, color: "#4CAF50", icon: "run" },
  { name: "Trailblazer", minArea: 25_000, color: "#FF9800", icon: "fire" },
  { name: "Zamindar", minArea: 100_000, color: "#9C27B0", icon: "home-city" },
  { name: "Raja", minArea: 500_000, color: "#F44336", icon: "crown" },
  {
    name: "Maharaja",
    minArea: 2_000_000,
    color: "#FFD700",
    icon: "crown-outline",
  },
];

export function getRank(totalArea: number): RankInfo {
  for (let i = RANKS.length - 1; i >= 0; i--) {
    if (totalArea >= RANKS[i].minArea) return RANKS[i];
  }
  return RANKS[0];
}

export function getNextRank(totalArea: number): RankInfo | null {
  const current = getRank(totalArea);
  const idx = RANKS.findIndex((r) => r.name === current.name);
  return idx < RANKS.length - 1 ? RANKS[idx + 1] : null;
}

export function getRankProgress(totalArea: number): number {
  const current = getRank(totalArea);
  const next = getNextRank(totalArea);
  if (!next) return 1;
  return (totalArea - current.minArea) / (next.minArea - current.minArea);
}

export function formatArea(areaSqM: number): string {
  if (areaSqM >= 1_000_000) return `${(areaSqM / 1_000_000).toFixed(1)} km²`;
  if (areaSqM >= 1_000) return `${(areaSqM / 1_000).toFixed(1)}k m²`;
  return `${Math.round(areaSqM)} m²`;
}

export function formatDistance(meters: number): string {
  if (meters >= 1_000) return `${(meters / 1_000).toFixed(1)} km`;
  return `${Math.round(meters)} m`;
}
