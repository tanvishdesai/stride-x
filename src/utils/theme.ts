export const COLORS = {
  primary: "#00E676",
  primaryLight: "#69F0AE",
  primaryDark: "#00C853",
  accent: "#FF6D00",
  accentLight: "#FFAB40",

  background: "#0F1117",
  surface: "#1A1D27",
  surfaceElevated: "#222633",
  surfaceLight: "#2A2E3B",

  text: "#E8ECF4",
  textSecondary: "#8B92A5",
  textLight: "#565D72",

  success: "#00E676",
  warning: "#FFAB40",
  error: "#FF5252",
  info: "#448AFF",

  territoryColors: [
    "rgba(0, 230, 118, 0.30)",
    "rgba(68, 138, 255, 0.30)",
    "rgba(255, 171, 64, 0.30)",
    "rgba(186, 104, 200, 0.30)",
    "rgba(255, 82, 82, 0.30)",
    "rgba(0, 229, 255, 0.30)",
    "rgba(255, 234, 0, 0.30)",
    "rgba(161, 136, 127, 0.30)",
  ],

  territoryStrokeColors: [
    "rgba(0, 230, 118, 0.75)",
    "rgba(68, 138, 255, 0.75)",
    "rgba(255, 171, 64, 0.75)",
    "rgba(186, 104, 200, 0.75)",
    "rgba(255, 82, 82, 0.75)",
    "rgba(0, 229, 255, 0.75)",
    "rgba(255, 234, 0, 0.75)",
    "rgba(161, 136, 127, 0.75)",
  ],

  rankColors: {
    Pathfinder: "#78909C",
    Strider: "#00E676",
    Trailblazer: "#FFAB40",
    Zamindar: "#CE93D8",
    Raja: "#FF5252",
    Maharaja: "#FFD740",
  } as Record<string, string>,

  border: "#2A2E3B",
  borderLight: "#363B4A",
  shadow: "#000000",

  tabBar: "#12141C",
  tabBarActive: "#00E676",
  tabBarInactive: "#4A4E5A",

  gold: "#FFD740",
  silver: "#B0BEC5",
  bronze: "#CD7F32",

  gradientGreen: ["#00E676", "#00C853"] as readonly string[],
  gradientRed: ["#FF5252", "#D32F2F"] as readonly string[],
  gradientAmber: ["#FFAB40", "#FF6D00"] as readonly string[],
  gradientSurface: ["#1A1D27", "#222633"] as readonly string[],
};

export const SPACING = {
  xs: 4,
  sm: 8,
  md: 16,
  lg: 24,
  xl: 32,
  xxl: 48,
};

export const FONT_SIZE = {
  xs: 10,
  sm: 12,
  md: 14,
  lg: 16,
  xl: 20,
  xxl: 24,
  xxxl: 32,
  display: 40,
};

export const BORDER_RADIUS = {
  sm: 8,
  md: 12,
  lg: 16,
  xl: 24,
  full: 9999,
};

export const SHADOWS = {
  sm: {
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.25,
    shadowRadius: 4,
    elevation: 2,
  },
  md: {
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.3,
    shadowRadius: 8,
    elevation: 4,
  },
  lg: {
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 6 },
    shadowOpacity: 0.35,
    shadowRadius: 12,
    elevation: 8,
  },
  glow: (color: string) => ({
    shadowColor: color,
    shadowOffset: { width: 0, height: 0 },
    shadowOpacity: 0.4,
    shadowRadius: 12,
    elevation: 6,
  }),
};
