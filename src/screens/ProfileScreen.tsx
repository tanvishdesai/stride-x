import React from "react";
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  StatusBar,
  Alert,
} from "react-native";
import { LinearGradient } from "expo-linear-gradient";
import { useQuery } from "convex/react";
import { api } from "../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../utils/theme";
import {
  getRank,
  getNextRank,
  getRankProgress,
  formatArea,
  formatDistance,
  RANKS,
} from "../utils/ranks";

function StatBox({
  label,
  value,
  color,
}: {
  label: string;
  value: string;
  color: string;
}) {
  return (
    <View style={styles.statBox}>
      <View style={[styles.statBoxAccent, { backgroundColor: color }]} />
      <Text style={[styles.statBoxValue, { color }]}>{value}</Text>
      <Text style={styles.statBoxLabel}>{label}</Text>
    </View>
  );
}

function RankBadge({ rank, size }: { rank: ReturnType<typeof getRank>; size: "sm" | "lg" }) {
  const isLg = size === "lg";
  return (
    <View
      style={[
        styles.rankBadge,
        { backgroundColor: rank.color + "18", borderColor: rank.color + "40" },
        isLg && styles.rankBadgeLg,
      ]}
    >
      <Text
        style={[
          styles.rankBadgeText,
          { color: rank.color },
          isLg && styles.rankBadgeTextLg,
        ]}
      >
        {rank.name}
      </Text>
    </View>
  );
}

function RankProgression({ currentRank }: { currentRank: string }) {
  return (
    <View style={styles.rankProgression}>
      <Text style={styles.rankProgressionTitle}>Rank Progression</Text>
      {RANKS.map((rank, i) => {
        const isCurrent = rank.name === currentRank;
        const isPast = RANKS.findIndex((r) => r.name === currentRank) >= i;
        return (
          <View
            key={rank.name}
            style={[
              styles.rankRow,
              isCurrent && styles.rankRowCurrent,
            ]}
          >
            <View
              style={[
                styles.rankDot,
                {
                  backgroundColor: isPast ? rank.color : COLORS.surfaceLight,
                },
                isCurrent && {
                  shadowColor: rank.color,
                  shadowOffset: { width: 0, height: 0 },
                  shadowOpacity: 0.6,
                  shadowRadius: 6,
                },
              ]}
            />
            {i < RANKS.length - 1 && (
              <View
                style={[
                  styles.rankLine,
                  { backgroundColor: isPast ? rank.color + "30" : COLORS.surfaceLight },
                ]}
              />
            )}
            <View style={styles.rankRowInfo}>
              <Text
                style={[
                  styles.rankRowName,
                  { color: isPast ? rank.color : COLORS.textLight },
                  isCurrent && styles.rankRowNameCurrent,
                ]}
              >
                {rank.name}
              </Text>
              <Text style={styles.rankRowArea}>
                {formatArea(rank.minArea)}+
              </Text>
            </View>
          </View>
        );
      })}
    </View>
  );
}

export default function ProfileScreen({
  userId,
  onSignOut,
}: {
  userId: string;
  onSignOut?: () => void;
}) {
  const userStats = useQuery(api.leaderboard.getUserStats, { userId });
  const myRuns = useQuery(api.runs.getMyRuns, { userId });

  if (!userStats) {
    return (
      <View style={[styles.container, styles.centered]}>
        <Text style={styles.loadingText}>Loading profile...</Text>
      </View>
    );
  }

  const rank = getRank(userStats.totalArea);
  const nextRank = getNextRank(userStats.totalArea);
  const progress = getRankProgress(userStats.totalArea);

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
      <ScrollView
        contentContainerStyle={styles.scroll}
        showsVerticalScrollIndicator={false}
      >
        <View style={styles.profileHeader}>
          <LinearGradient
            colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
            style={styles.avatarContainer}
          >
            <Text style={styles.avatarText}>
              {userStats.name?.charAt(0)?.toUpperCase() || "S"}
            </Text>
          </LinearGradient>
          <Text style={styles.name}>{userStats.name}</Text>
          <Text style={styles.email}>{userStats.email}</Text>
          <RankBadge rank={rank} size="lg" />
          <Text style={styles.mohallaText}>
            {userStats.mohallaName}
          </Text>
        </View>

        <View style={styles.statsGrid}>
          <StatBox
            label="Total Area"
            value={formatArea(userStats.totalArea)}
            color={COLORS.primary}
          />
          <StatBox
            label="Distance"
            value={formatDistance(userStats.totalDistance)}
            color={COLORS.info}
          />
          <StatBox
            label="Territories"
            value={`${userStats.totalTerritories}`}
            color={COLORS.accent}
          />
          <StatBox
            label="Runs"
            value={`${userStats.totalRuns}`}
            color={COLORS.warning}
          />
        </View>

        <View style={styles.rankingsCard}>
          <Text style={styles.sectionTitle}>Rankings</Text>
          <View style={styles.rankingRow}>
            <Text style={styles.rankingLabel}>Global Rank</Text>
            <Text style={styles.rankingValue}>
              #{userStats.globalRank}{" "}
              <Text style={styles.rankingSub}>
                of {userStats.totalUsers}
              </Text>
            </Text>
          </View>
          {userStats.mohallaRank > 0 && (
            <View style={styles.rankingRow}>
              <Text style={styles.rankingLabel}>Mohalla Rank</Text>
              <Text style={styles.rankingValue}>
                #{userStats.mohallaRank}
              </Text>
            </View>
          )}
          <View style={[styles.rankingRow, { borderBottomWidth: 0 }]}>
            <Text style={styles.rankingLabel}>Streak</Text>
            <Text style={styles.rankingValue}>
              {userStats.currentStreak} days
            </Text>
          </View>
        </View>

        {nextRank && (
          <View style={styles.progressCard}>
            <Text style={styles.sectionTitle}>Next Rank</Text>
            <View style={styles.progressHeader}>
              <Text style={[styles.progressRankName, { color: nextRank.color }]}>
                {nextRank.name}
              </Text>
              <Text style={styles.progressPercent}>
                {Math.round(progress * 100)}%
              </Text>
            </View>
            <View style={styles.progressBarBg}>
              <View
                style={[
                  styles.progressBarFill,
                  {
                    width: `${progress * 100}%`,
                    backgroundColor: rank.color,
                  },
                ]}
              />
            </View>
            <Text style={styles.progressText}>
              {formatArea(userStats.totalArea)} / {formatArea(nextRank.minArea)}
            </Text>
          </View>
        )}

        <RankProgression currentRank={rank.name} />

        <View style={styles.runsSection}>
          <Text style={styles.sectionTitle}>Recent Runs</Text>
          {(!myRuns || myRuns.length === 0) ? (
            <Text style={styles.emptyText}>
              No runs yet. Start your first run!
            </Text>
          ) : (
            myRuns.slice(0, 5).map((run: any, i: number) => (
              <View key={run._id || i} style={[styles.runItem, i === Math.min(myRuns.length - 1, 4) && { borderBottomWidth: 0 }]}>
                <View style={styles.runInfo}>
                  <Text style={styles.runDate}>
                    {new Date(run.startTime).toLocaleDateString()}
                  </Text>
                  <Text style={styles.runDetails}>
                    {formatDistance(run.distance)} | {Math.round((run.duration || (run.endTime - run.startTime)) / 60000)} min
                  </Text>
                </View>
                <Text style={styles.runCalories}>
                  {run.caloriesBurned || Math.round(run.distance / 1000 * 60)} cal
                </Text>
              </View>
            ))
          )}
        </View>

        {onSignOut && (
          <TouchableOpacity
            style={styles.signOutBtn}
            onPress={() => {
              Alert.alert("Sign Out", "Are you sure?", [
                { text: "Cancel", style: "cancel" },
                { text: "Sign Out", style: "destructive", onPress: onSignOut },
              ]);
            }}
            activeOpacity={0.7}
          >
            <Text style={styles.signOutText}>Sign Out</Text>
          </TouchableOpacity>
        )}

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
  centered: {
    justifyContent: "center",
    alignItems: "center",
  },
  loadingText: {
    fontSize: FONT_SIZE.lg,
    color: COLORS.textSecondary,
  },
  scroll: {
    padding: SPACING.lg,
    paddingTop: 60,
  },
  profileHeader: {
    alignItems: "center",
    marginBottom: SPACING.lg,
  },
  avatarContainer: {
    width: 88,
    height: 88,
    borderRadius: 44,
    alignItems: "center",
    justifyContent: "center",
    marginBottom: SPACING.md,
  },
  avatarText: {
    fontSize: FONT_SIZE.xxxl,
    fontWeight: "900",
    color: "#fff",
  },
  name: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "900",
    color: COLORS.text,
    letterSpacing: -0.3,
  },
  email: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    marginBottom: SPACING.sm,
  },
  mohallaText: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    marginTop: SPACING.xs,
  },
  rankBadge: {
    paddingHorizontal: SPACING.md,
    paddingVertical: SPACING.xs,
    borderRadius: BORDER_RADIUS.full,
    borderWidth: 1,
  },
  rankBadgeLg: {
    paddingHorizontal: SPACING.lg,
    paddingVertical: SPACING.sm,
  },
  rankBadgeText: {
    fontWeight: "800",
    fontSize: FONT_SIZE.sm,
  },
  rankBadgeTextLg: {
    fontSize: FONT_SIZE.lg,
  },
  statsGrid: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: SPACING.sm,
    marginBottom: SPACING.md,
  },
  statBox: {
    width: "48%",
    flexGrow: 1,
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    padding: SPACING.md,
    paddingTop: SPACING.md + 4,
    alignItems: "center",
    overflow: "hidden",
  },
  statBoxAccent: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    height: 3,
    borderTopLeftRadius: BORDER_RADIUS.md,
    borderTopRightRadius: BORDER_RADIUS.md,
  },
  statBoxValue: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "900",
  },
  statBoxLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textSecondary,
    fontWeight: "700",
    textTransform: "uppercase",
    letterSpacing: 0.8,
    marginTop: SPACING.xs,
  },
  rankingsCard: {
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
  rankingRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    paddingVertical: SPACING.sm,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  rankingLabel: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
  },
  rankingValue: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
    color: COLORS.text,
  },
  rankingSub: {
    color: COLORS.textLight,
    fontWeight: "400",
  },
  progressCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  progressHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginBottom: SPACING.sm,
  },
  progressRankName: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "800",
  },
  progressPercent: {
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
    color: COLORS.textSecondary,
  },
  progressBarBg: {
    height: 10,
    backgroundColor: COLORS.surfaceLight,
    borderRadius: 5,
    overflow: "hidden",
  },
  progressBarFill: {
    height: "100%",
    borderRadius: 5,
  },
  progressText: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textSecondary,
    marginTop: SPACING.xs,
  },
  rankProgression: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  rankProgressionTitle: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
    marginBottom: SPACING.md,
  },
  rankRow: {
    flexDirection: "row",
    alignItems: "center",
    paddingVertical: SPACING.sm,
    paddingHorizontal: SPACING.sm,
    borderRadius: BORDER_RADIUS.sm,
  },
  rankRowCurrent: {
    backgroundColor: COLORS.surfaceElevated,
  },
  rankDot: {
    width: 14,
    height: 14,
    borderRadius: 7,
  },
  rankLine: {
    position: "absolute",
    left: SPACING.sm + 6,
    top: 36,
    width: 2,
    height: 20,
  },
  rankRowInfo: {
    marginLeft: SPACING.md,
    flex: 1,
    flexDirection: "row",
    justifyContent: "space-between",
  },
  rankRowName: {
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
  },
  rankRowNameCurrent: {
    fontWeight: "800",
  },
  rankRowArea: {
    fontSize: FONT_SIZE.sm,
    color: COLORS.textLight,
  },
  runsSection: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  emptyText: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    textAlign: "center",
    paddingVertical: SPACING.lg,
  },
  runItem: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    paddingVertical: SPACING.sm,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  runInfo: {
    flex: 1,
  },
  runDate: {
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
    color: COLORS.text,
  },
  runDetails: {
    fontSize: FONT_SIZE.sm,
    color: COLORS.textSecondary,
    marginTop: 2,
  },
  runCalories: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
    color: COLORS.accent,
  },
  signOutBtn: {
    backgroundColor: "transparent",
    borderRadius: BORDER_RADIUS.md,
    paddingVertical: SPACING.md,
    alignItems: "center",
    borderWidth: 1,
    borderColor: COLORS.error,
    marginBottom: SPACING.md,
  },
  signOutText: {
    color: COLORS.error,
    fontSize: FONT_SIZE.lg,
    fontWeight: "600",
  },
});
