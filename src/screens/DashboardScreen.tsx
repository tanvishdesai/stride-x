import React, { useMemo } from "react";
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  StatusBar,
  TouchableOpacity,
} from "react-native";
import { LinearGradient } from "expo-linear-gradient";
import { Ionicons } from "@expo/vector-icons";
import { useNavigation } from "@react-navigation/native";
import { useQuery } from "convex/react";
import { api } from "../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../utils/theme";
import { getRank, getRankProgress, getNextRank, formatArea, formatDistance } from "../utils/ranks";
import { getTodaysTip } from "../utils/wellnessTips";

function getWeekDates(): string[] {
  const dates: string[] = [];
  const now = new Date();
  for (let i = 6; i >= 0; i--) {
    const d = new Date(now);
    d.setDate(d.getDate() - i);
    dates.push(d.toISOString().split("T")[0]);
  }
  return dates;
}

function getDayLabel(dateStr: string): string {
  const d = new Date(dateStr + "T00:00:00");
  return ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][d.getDay()];
}

interface StatCardProps {
  label: string;
  value: string;
  sub?: string;
  color: string;
}

function StatCard({ label, value, sub, color }: StatCardProps) {
  return (
    <View style={styles.statCard}>
      <View style={[styles.statAccent, { backgroundColor: color }]} />
      <Text style={styles.statLabel}>{label}</Text>
      <Text style={[styles.statValue, { color }]}>{value}</Text>
      {sub && <Text style={styles.statSub}>{sub}</Text>}
    </View>
  );
}

function ProgressBar({ progress, color }: { progress: number; color: string }) {
  return (
    <View style={styles.progressBarBg}>
      <View
        style={[
          styles.progressBarFill,
          { width: `${Math.min(progress * 100, 100)}%`, backgroundColor: color },
        ]}
      />
    </View>
  );
}

function WeeklyChart({ data }: { data: { date: string; distance: number }[] }) {
  const maxVal = Math.max(...data.map((d) => d.distance), 1);
  return (
    <View style={styles.chartContainer}>
      {data.map((item, i) => {
        const isToday = i === data.length - 1;
        return (
          <View key={item.date} style={styles.chartBar}>
            <Text style={styles.chartValue}>
              {item.distance > 0 ? formatDistance(item.distance) : ""}
            </Text>
            <View style={styles.chartBarTrack}>
              <View
                style={[
                  styles.chartBarFill,
                  {
                    height: `${Math.max((item.distance / maxVal) * 100, 4)}%`,
                    backgroundColor: isToday ? COLORS.primary : COLORS.primaryDark,
                  },
                  isToday && styles.chartBarToday,
                ]}
              />
            </View>
            <Text style={[styles.chartLabel, isToday && styles.chartLabelToday]}>
              {getDayLabel(item.date)}
            </Text>
          </View>
        );
      })}
    </View>
  );
}

export default function DashboardScreen({ userId }: { userId: string }) {
  const navigation = useNavigation<any>();
  const today = new Date().toISOString().split("T")[0];
  const weekDates = useMemo(() => getWeekDates(), []);
  const dailyLog = useQuery(api.fitness.getDailyLog, { userId, date: today });
  const weeklyLogs = useQuery(api.fitness.getWeeklyLogs, {
    userId,
    dates: weekDates,
  });
  const userStats = useQuery(api.leaderboard.getUserStats, { userId });
  const tip = getTodaysTip();

  const rank = userStats ? getRank(userStats.totalArea) : getRank(0);
  const nextRank = userStats ? getNextRank(userStats.totalArea) : getNextRank(0);
  const rankProgress = userStats ? getRankProgress(userStats.totalArea) : 0;

  const distanceGoal = 3000;
  const waterGoal = 8;
  const distanceProgress = (dailyLog?.distance || 0) / distanceGoal;
  const waterProgress = (dailyLog?.waterGlasses || 0) / waterGoal;

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
      <ScrollView
        contentContainerStyle={styles.scroll}
        showsVerticalScrollIndicator={false}
      >
        <Text style={styles.heading}>Home</Text>

        <TouchableOpacity
          activeOpacity={0.85}
          onPress={() => navigation.navigate("Territory")}
        >
          <LinearGradient
            colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
            start={{ x: 0, y: 0 }}
            end={{ x: 1, y: 1 }}
            style={styles.heroCard}
          >
            <View style={styles.heroContent}>
              <Text style={styles.heroTitle}>Ready to claim territory?</Text>
              <Text style={styles.heroSub}>Run in loops to capture zones on the map</Text>
            </View>
            <View style={styles.heroButton}>
              <Ionicons name="play" size={20} color={COLORS.primaryDark} />
              <Text style={styles.heroButtonText}>Start Run</Text>
            </View>
          </LinearGradient>
        </TouchableOpacity>

        <TouchableOpacity
          style={styles.territoryCard}
          activeOpacity={0.7}
          onPress={() => navigation.navigate("Territory")}
        >
          <View style={styles.territoryCardLeft}>
            <Ionicons name="map" size={20} color={COLORS.primary} />
            <View style={styles.territoryCardInfo}>
              <Text style={styles.territoryCardLabel}>Your Territory</Text>
              <Text style={styles.territoryCardValue}>
                {userStats ? `${userStats.totalTerritories} zones` : "0 zones"}
                <Text style={styles.territoryCardSep}>  ·  </Text>
                {formatArea(userStats?.totalArea || 0)}
              </Text>
            </View>
          </View>
          <Ionicons name="chevron-forward" size={18} color={COLORS.textLight} />
        </TouchableOpacity>

        <View style={[styles.rankCard, { borderLeftColor: rank.color }]}>
          <View style={styles.rankHeader}>
            <View>
              <Text style={styles.rankLabel}>Current Rank</Text>
              <Text style={[styles.rankName, { color: rank.color }]}>
                {rank.name}
              </Text>
            </View>
            {userStats && (
              <View style={styles.rankStats}>
                <Text style={styles.rankPosition}>
                  #{userStats.globalRank}
                </Text>
                <Text style={styles.rankTotal}>
                  of {userStats.totalUsers}
                </Text>
              </View>
            )}
          </View>
          {nextRank && (
            <View style={styles.rankProgressSection}>
              <ProgressBar progress={rankProgress} color={rank.color} />
              <Text style={styles.rankProgressText}>
                {formatArea(userStats?.totalArea || 0)} /{" "}
                {formatArea(nextRank.minArea)} to {nextRank.name}
              </Text>
            </View>
          )}
        </View>

        <View style={styles.statsRow}>
          <StatCard
            label="Distance"
            value={formatDistance(dailyLog?.distance || 0)}
            sub={`Goal: ${formatDistance(distanceGoal)}`}
            color={COLORS.primary}
          />
          <StatCard
            label="Calories"
            value={`${dailyLog?.caloriesBurned || 0}`}
            sub="kcal burned"
            color={COLORS.accent}
          />
        </View>

        <View style={styles.statsRow}>
          <StatCard
            label="Water"
            value={`${dailyLog?.waterGlasses || 0} / ${waterGoal}`}
            sub="glasses"
            color={COLORS.info}
          />
          <StatCard
            label="Streak"
            value={`${userStats?.currentStreak || 0}`}
            sub="days"
            color={COLORS.warning}
          />
        </View>

        <View style={styles.goalsSection}>
          <Text style={styles.sectionTitle}>Today's Goals</Text>
          <View style={styles.goalItem}>
            <View style={styles.goalHeader}>
              <Text style={styles.goalLabel}>Distance</Text>
              <Text style={[styles.goalPercent, { color: COLORS.primary }]}>
                {Math.round(distanceProgress * 100)}%
              </Text>
            </View>
            <ProgressBar progress={distanceProgress} color={COLORS.primary} />
          </View>
          <View style={styles.goalItem}>
            <View style={styles.goalHeader}>
              <Text style={styles.goalLabel}>Hydration</Text>
              <Text style={[styles.goalPercent, { color: COLORS.info }]}>
                {Math.round(waterProgress * 100)}%
              </Text>
            </View>
            <ProgressBar progress={waterProgress} color={COLORS.info} />
          </View>
        </View>

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>This Week</Text>
          {weeklyLogs && (
            <WeeklyChart
              data={weeklyLogs.map((l: any) => ({
                date: l.date,
                distance: l.distance || 0,
              }))}
            />
          )}
        </View>

        <LinearGradient
          colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
          start={{ x: 0, y: 0 }}
          end={{ x: 1, y: 1 }}
          style={styles.tipCard}
        >
          <Text style={styles.tipCategory}>{tip.category}</Text>
          <Text style={styles.tipText}>{tip.tip}</Text>
        </LinearGradient>

        <View style={{ height: 100 }} />
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  scroll: {
    padding: SPACING.lg,
    paddingTop: 60,
  },
  heading: {
    fontSize: FONT_SIZE.xxxl,
    fontWeight: "900",
    color: COLORS.text,
    marginBottom: SPACING.lg,
    letterSpacing: -0.5,
  },
  heroCard: {
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
  },
  heroContent: {
    flex: 1,
    marginRight: SPACING.md,
  },
  heroTitle: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "900",
    color: "#fff",
    marginBottom: 4,
  },
  heroSub: {
    fontSize: FONT_SIZE.sm,
    color: "rgba(255,255,255,0.75)",
    fontWeight: "500",
  },
  heroButton: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: "rgba(255,255,255,0.92)",
    paddingHorizontal: SPACING.md,
    paddingVertical: SPACING.sm + 2,
    borderRadius: BORDER_RADIUS.full,
    gap: 6,
  },
  heroButtonText: {
    fontSize: FONT_SIZE.md,
    fontWeight: "800",
    color: COLORS.primaryDark,
  },
  territoryCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    padding: SPACING.md,
    marginBottom: SPACING.md,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  territoryCardLeft: {
    flexDirection: "row",
    alignItems: "center",
    gap: SPACING.sm + 4,
  },
  territoryCardInfo: {
    gap: 2,
  },
  territoryCardLabel: {
    fontSize: FONT_SIZE.xs,
    fontWeight: "700",
    color: COLORS.textSecondary,
    textTransform: "uppercase",
    letterSpacing: 1,
  },
  territoryCardValue: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
    color: COLORS.text,
  },
  territoryCardSep: {
    color: COLORS.textLight,
  },
  rankCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
    borderLeftWidth: 4,
  },
  rankHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
  },
  rankLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textSecondary,
    fontWeight: "700",
    textTransform: "uppercase",
    letterSpacing: 1.5,
  },
  rankName: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "900",
    marginTop: 2,
  },
  rankStats: {
    alignItems: "center",
  },
  rankPosition: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "800",
    color: COLORS.text,
  },
  rankTotal: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
  },
  rankProgressSection: {
    marginTop: SPACING.md,
  },
  rankProgressText: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textSecondary,
    marginTop: SPACING.xs,
  },
  statsRow: {
    flexDirection: "row",
    gap: SPACING.md,
    marginBottom: SPACING.md,
  },
  statCard: {
    flex: 1,
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    padding: SPACING.md,
    paddingTop: SPACING.md + 4,
    overflow: "hidden",
  },
  statAccent: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    height: 3,
    borderTopLeftRadius: BORDER_RADIUS.md,
    borderTopRightRadius: BORDER_RADIUS.md,
  },
  statLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textSecondary,
    fontWeight: "700",
    textTransform: "uppercase",
    letterSpacing: 0.8,
  },
  statValue: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "800",
    marginTop: SPACING.xs,
  },
  statSub: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
    marginTop: 2,
  },
  goalsSection: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  sectionTitle: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
    marginBottom: SPACING.md,
  },
  goalItem: {
    marginBottom: SPACING.md,
  },
  goalHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginBottom: SPACING.xs + 2,
  },
  goalLabel: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    fontWeight: "500",
  },
  goalPercent: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
  },
  progressBarBg: {
    height: 8,
    backgroundColor: COLORS.surfaceLight,
    borderRadius: 4,
    overflow: "hidden",
  },
  progressBarFill: {
    height: "100%",
    borderRadius: 4,
  },
  section: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  chartContainer: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "flex-end",
    height: 160,
  },
  chartBar: {
    flex: 1,
    alignItems: "center",
    height: "100%",
  },
  chartValue: {
    fontSize: 8,
    color: COLORS.textLight,
    marginBottom: 4,
  },
  chartBarTrack: {
    flex: 1,
    width: 24,
    backgroundColor: COLORS.surfaceLight,
    borderRadius: 6,
    justifyContent: "flex-end",
    overflow: "hidden",
  },
  chartBarFill: {
    width: "100%",
    borderRadius: 6,
    minHeight: 4,
  },
  chartBarToday: {
    shadowColor: COLORS.primary,
    shadowOffset: { width: 0, height: 0 },
    shadowOpacity: 0.5,
    shadowRadius: 6,
  },
  chartLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
    marginTop: 6,
    fontWeight: "500",
  },
  chartLabelToday: {
    color: COLORS.primary,
    fontWeight: "700",
  },
  tipCard: {
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  tipCategory: {
    fontSize: FONT_SIZE.xs,
    color: "rgba(255,255,255,0.7)",
    fontWeight: "800",
    textTransform: "uppercase",
    letterSpacing: 1.5,
    marginBottom: SPACING.sm,
  },
  tipText: {
    fontSize: FONT_SIZE.md,
    color: "#fff",
    lineHeight: 22,
    fontWeight: "500",
  },
});
