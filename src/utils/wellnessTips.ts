export const WELLNESS_TIPS = [
  {
    category: "Hydration",
    tip: "Drinking water before a run helps maintain your body temperature and lubricates joints.",
  },
  {
    category: "Recovery",
    tip: "Take at least one rest day per week. Your muscles grow stronger during recovery, not during exercise.",
  },
  {
    category: "Mental Health",
    tip: "Running outdoors reduces cortisol levels. Even a 20-minute walk can significantly lower stress.",
  },
  {
    category: "Nutrition",
    tip: "Eat a small carb-rich snack 30-60 minutes before running for sustained energy.",
  },
  {
    category: "Hydration",
    tip: "Aim for 8 glasses of water daily. Increase intake on running days by 2-3 additional glasses.",
  },
  {
    category: "Stretching",
    tip: "Dynamic stretches before a run and static stretches after help prevent injuries.",
  },
  {
    category: "Mental Health",
    tip: "Practice deep breathing for 5 minutes before running. It improves oxygen flow and calms the mind.",
  },
  {
    category: "Sleep",
    tip: "7-9 hours of sleep is essential for muscle recovery. Avoid intense exercise 2 hours before bedtime.",
  },
  {
    category: "Hydration",
    tip: "Monitor your urine color. Pale yellow means well-hydrated. Dark yellow means drink more water.",
  },
  {
    category: "Motivation",
    tip: "Set small, achievable goals each week. Consistency matters more than intensity.",
  },
  {
    category: "Nutrition",
    tip: "Include protein within 30 minutes after your run to support muscle repair.",
  },
  {
    category: "Mental Health",
    tip: "Running with friends or in your mohalla group can boost motivation and reduce feelings of isolation.",
  },
  {
    category: "Recovery",
    tip: "Light walking on rest days promotes blood flow and speeds recovery without straining muscles.",
  },
  {
    category: "Stretching",
    tip: "Pay special attention to hip flexors and calves - the most common tight areas for runners.",
  },
  {
    category: "Hydration",
    tip: "Coconut water is an excellent natural electrolyte drink for post-run recovery.",
  },
  {
    category: "Mental Health",
    tip: "Celebrate every territory you claim. Positive reinforcement builds lasting exercise habits.",
  },
  {
    category: "Nutrition",
    tip: "Bananas are a runner's best friend. They're rich in potassium and quick-release carbs.",
  },
  {
    category: "Sleep",
    tip: "Maintain a consistent sleep schedule. Regular sleep patterns improve running performance by up to 9%.",
  },
  {
    category: "Motivation",
    tip: "Track your progress weekly. Seeing your territory grow on the map is the best motivation.",
  },
  {
    category: "Recovery",
    tip: "A warm bath with Epsom salts after a long run helps reduce muscle soreness and inflammation.",
  },
];

export function getTodaysTip(): { category: string; tip: string } {
  const dayOfYear = Math.floor(
    (Date.now() - new Date(new Date().getFullYear(), 0, 0).getTime()) /
      (1000 * 60 * 60 * 24)
  );
  return WELLNESS_TIPS[dayOfYear % WELLNESS_TIPS.length];
}

export function getCategoryIcon(category: string): string {
  const icons: Record<string, string> = {
    Hydration: "water",
    Recovery: "bed",
    "Mental Health": "head-heart",
    Nutrition: "food-apple",
    Stretching: "human-handsup",
    Sleep: "weather-night",
    Motivation: "lightning-bolt",
  };
  return icons[category] || "lightbulb";
}
