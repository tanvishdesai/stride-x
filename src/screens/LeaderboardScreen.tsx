import React, { useState } from "react";
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  StatusBar,
} from "react-native";
import { LinearGradient } from "expo-linear-gradient";
import { useQuery } from "convex/react";
import { api } from "../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../utils/theme";
import { formatArea, getRank } from "../utils/ranks";

type TabKey = "global" | "mohalla";

function medalColor(index: number): string {
  if (index === 0) return COLORS.gold;
  if (index === 1) return COLORS.silver;
  if (index === 2) return COLORS.bronze;
  return COLORS.textLight;
}

function GlobalLeaderboardItem({
  item,
  index,
  isCurrentUser,
}: {
  item: any;
  index: number;
  isCurrentUser: boolean;
}) {
  const rank = getRank(item.totalArea);
  const isTop3 = index < 3;

  return (
    <View
      style={[
        styles.leaderItem,
        isCurrentUser && styles.leaderItemHighlight,
      ]}
    >
      <View style={[styles.leaderRank, isTop3 && styles.leaderRankTop]}>
        <Text
          style={[
            styles.leaderRankText,
            { color: medalColor(index) },
            isTop3 && styles.leaderRankTextTop,
          ]}
        >
          {index + 1}
        </Text>
      </View>
      <View style={styles.leaderInfo}>
        <View style={styles.leaderNameRow}>
          <Text style={styles.leaderName} numberOfLines={1}>
            {item.name}
          </Text>
          <View style={[styles.rankBadge, { backgroundColor: rank.color + "20" }]}>
            <Text style={[styles.rankBadgeText, { color: rank.color }]}>
              {rank.name}
            </Text>
          </View>
        </View>
        <Text style={styles.leaderMohalla}>{item.mohallaName}</Text>
      </View>
      <View style={styles.leaderScore}>
        <Text style={styles.leaderScoreValue}>
          {formatArea(item.totalArea)}
        </Text>
        <Text style={styles.leaderScoreSub}>
          {item.totalTerritories} zones
        </Text>
      </View>
    </View>
  );
}

function MohallaLeaderboardItem({
  item,
  index,
}: {
  item: any;
  index: number;
}) {
  const isTop3 = index < 3;

  return (
    <View style={styles.leaderItem}>
      <View style={[styles.leaderRank, isTop3 && styles.leaderRankTop]}>
        <Text
          style={[
            styles.leaderRankText,
            { color: medalColor(index) },
            isTop3 && styles.leaderRankTextTop,
          ]}
        >
          {index + 1}
        </Text>
      </View>
      <View style={styles.leaderInfo}>
        <Text style={styles.leaderName} numberOfLines={1}>
          {item.name}
        </Text>
        <Text style={styles.leaderMohalla}>
          {item.city}, {item.state}
        </Text>
      </View>
      <View style={styles.leaderScore}>
        <Text style={styles.leaderScoreValue}>
          {formatArea(item.totalArea)}
        </Text>
        <Text style={styles.leaderScoreSub}>
          {item.memberCount} members
        </Text>
      </View>
    </View>
  );
}

export default function LeaderboardScreen({ userId }: { userId: string }) {
  const [activeTab, setActiveTab] = useState<TabKey>("global");
  const globalLeaderboard = useQuery(api.leaderboard.getGlobalLeaderboard, {
    limit: 50,
  });
  const mohallaLeaderboard = useQuery(api.leaderboard.getMohallaLeaderboard, {
    limit: 50,
  });

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
      <View style={styles.headerSection}>
        <Text style={styles.heading}>Leaderboard</Text>
        <View style={styles.tabs}>
          <TouchableOpacity
            style={[styles.tab, activeTab === "global" && styles.tabActive]}
            onPress={() => setActiveTab("global")}
            activeOpacity={0.7}
          >
            {activeTab === "global" ? (
              <LinearGradient
                colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
                start={{ x: 0, y: 0 }}
                end={{ x: 1, y: 0 }}
                style={styles.tabGradient}
              >
                <Text style={styles.tabTextActive}>Global</Text>
              </LinearGradient>
            ) : (
              <Text style={styles.tabText}>Global</Text>
            )}
          </TouchableOpacity>
          <TouchableOpacity
            style={[styles.tab, activeTab === "mohalla" && styles.tabActive]}
            onPress={() => setActiveTab("mohalla")}
            activeOpacity={0.7}
          >
            {activeTab === "mohalla" ? (
              <LinearGradient
                colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
                start={{ x: 0, y: 0 }}
                end={{ x: 1, y: 0 }}
                style={styles.tabGradient}
              >
                <Text style={styles.tabTextActive}>Mohalla Wars</Text>
              </LinearGradient>
            ) : (
              <Text style={styles.tabText}>Mohalla Wars</Text>
            )}
          </TouchableOpacity>
        </View>
      </View>

      <ScrollView
        contentContainerStyle={styles.scroll}
        showsVerticalScrollIndicator={false}
      >
        {activeTab === "global" && (
          <>
            {!globalLeaderboard ? (
              <Text style={styles.emptyText}>Loading...</Text>
            ) : globalLeaderboard.length === 0 ? (
              <View style={styles.emptyContainer}>
                <Text style={styles.emptyTitle}>No Players Yet</Text>
                <Text style={styles.emptyText}>
                  Be the first to claim territory and top the leaderboard!
                </Text>
              </View>
            ) : (
              globalLeaderboard.map((item: any, index: number) => (
                <GlobalLeaderboardItem
                  key={item._id}
                  item={item}
                  index={index}
                  isCurrentUser={item.clerkId === userId}
                />
              ))
            )}
          </>
        )}

        {activeTab === "mohalla" && (
          <>
            <LinearGradient
              colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
              start={{ x: 0, y: 0 }}
              end={{ x: 1, y: 1 }}
              style={styles.mohallaHeader}
            >
              <Text style={styles.mohallaHeaderTitle}>Mohalla Wars</Text>
              <Text style={styles.mohallaHeaderSubtitle}>
                Which neighborhood dominates the map?
              </Text>
            </LinearGradient>
            {!mohallaLeaderboard ? (
              <Text style={styles.emptyText}>Loading...</Text>
            ) : mohallaLeaderboard.length === 0 ? (
              <View style={styles.emptyContainer}>
                <Text style={styles.emptyTitle}>No Mohallas Yet</Text>
                <Text style={styles.emptyText}>
                  Join a mohalla and start claiming territory for your
                  neighborhood!
                </Text>
              </View>
            ) : (
              mohallaLeaderboard.map((item: any, index: number) => (
                <MohallaLeaderboardItem
                  key={item._id}
                  item={item}
                  index={index}
                />
              ))
            )}
          </>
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
  headerSection: {
    paddingHorizontal: SPACING.lg,
    paddingTop: 60,
    backgroundColor: COLORS.background,
  },
  heading: {
    fontSize: FONT_SIZE.xxxl,
    fontWeight: "900",
    color: COLORS.text,
    marginBottom: SPACING.md,
    letterSpacing: -0.5,
  },
  tabs: {
    flexDirection: "row",
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    padding: 4,
    marginBottom: SPACING.md,
  },
  tab: {
    flex: 1,
    borderRadius: BORDER_RADIUS.sm,
    overflow: "hidden",
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: SPACING.sm + 2,
  },
  tabActive: {
    paddingVertical: 0,
  },
  tabGradient: {
    width: "100%",
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: SPACING.sm + 2,
    borderRadius: BORDER_RADIUS.sm,
  },
  tabText: {
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
    color: COLORS.textSecondary,
  },
  tabTextActive: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
    color: "#fff",
  },
  scroll: {
    padding: SPACING.lg,
    paddingTop: SPACING.sm,
  },
  leaderItem: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    padding: SPACING.md,
    marginBottom: SPACING.sm,
  },
  leaderItemHighlight: {
    borderWidth: 1,
    borderColor: "rgba(0, 230, 118, 0.4)",
    backgroundColor: "rgba(0, 230, 118, 0.06)",
  },
  leaderRank: {
    width: 40,
    height: 40,
    alignItems: "center",
    justifyContent: "center",
    borderRadius: 20,
  },
  leaderRankTop: {
    backgroundColor: COLORS.surfaceLight,
  },
  leaderRankText: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
  },
  leaderRankTextTop: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "900",
  },
  leaderInfo: {
    flex: 1,
    marginLeft: SPACING.sm,
  },
  leaderNameRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: SPACING.sm,
  },
  leaderName: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
    flexShrink: 1,
  },
  rankBadge: {
    paddingHorizontal: SPACING.sm,
    paddingVertical: 2,
    borderRadius: BORDER_RADIUS.sm,
  },
  rankBadgeText: {
    fontSize: FONT_SIZE.xs,
    fontWeight: "700",
  },
  leaderMohalla: {
    fontSize: FONT_SIZE.sm,
    color: COLORS.textSecondary,
    marginTop: 2,
  },
  leaderScore: {
    alignItems: "flex-end",
    marginLeft: SPACING.sm,
  },
  leaderScoreValue: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "800",
    color: COLORS.text,
  },
  leaderScoreSub: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
  },
  mohallaHeader: {
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  mohallaHeaderTitle: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "900",
    color: "#fff",
  },
  mohallaHeaderSubtitle: {
    fontSize: FONT_SIZE.md,
    color: "rgba(255,255,255,0.75)",
    marginTop: SPACING.xs,
  },
  emptyContainer: {
    alignItems: "center",
    paddingVertical: SPACING.xxl,
  },
  emptyTitle: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "700",
    color: COLORS.text,
    marginBottom: SPACING.sm,
  },
  emptyText: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    textAlign: "center",
  },
});
