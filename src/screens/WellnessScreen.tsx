import React, { useState, useEffect, useCallback } from "react";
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
import { useQuery, useMutation } from "convex/react";
import { api } from "../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../utils/theme";
import { getTodaysTip, getCategoryIcon } from "../utils/wellnessTips";

function MathGame() {
  const [score, setScore] = useState(0);
  const [timeLeft, setTimeLeft] = useState(60);
  const [playing, setPlaying] = useState(false);
  const [problem, setProblem] = useState({ a: 0, b: 0, op: "+", answer: 0 });
  const [options, setOptions] = useState<number[]>([]);
  const [highScore, setHighScore] = useState(0);

  const generateProblem = useCallback(() => {
    const ops = ["+", "-", "x"] as const;
    const op = ops[Math.floor(Math.random() * ops.length)];
    let a: number, b: number, answer: number;

    if (op === "x") {
      a = Math.floor(Math.random() * 12) + 2;
      b = Math.floor(Math.random() * 12) + 2;
      answer = a * b;
    } else if (op === "-") {
      a = Math.floor(Math.random() * 50) + 20;
      b = Math.floor(Math.random() * a);
      answer = a - b;
    } else {
      a = Math.floor(Math.random() * 50) + 10;
      b = Math.floor(Math.random() * 50) + 10;
      answer = a + b;
    }

    const wrongAnswers = new Set<number>();
    while (wrongAnswers.size < 3) {
      const offset = Math.floor(Math.random() * 10) - 5;
      const wrong = answer + (offset === 0 ? 1 : offset);
      if (wrong !== answer && wrong >= 0) wrongAnswers.add(wrong);
    }

    const allOptions = [answer, ...wrongAnswers];
    allOptions.sort(() => Math.random() - 0.5);

    setProblem({ a, b, op, answer });
    setOptions(allOptions);
  }, []);

  useEffect(() => {
    if (!playing || timeLeft <= 0) return;
    const timer = setTimeout(() => setTimeLeft((t) => t - 1), 1000);
    return () => clearTimeout(timer);
  }, [playing, timeLeft]);

  useEffect(() => {
    if (timeLeft <= 0 && playing) {
      setPlaying(false);
      if (score > highScore) setHighScore(score);
      Alert.alert("Time's Up!", `Your score: ${score}`);
    }
  }, [timeLeft, playing, score, highScore]);

  const startGame = () => {
    setScore(0);
    setTimeLeft(60);
    setPlaying(true);
    generateProblem();
  };

  const handleAnswer = (selected: number) => {
    if (selected === problem.answer) {
      setScore((s) => s + 1);
    }
    generateProblem();
  };

  if (!playing) {
    return (
      <View style={styles.gameCard}>
        <Text style={styles.gameTitle}>Mind Math</Text>
        <Text style={styles.gameDescription}>
          Quick arithmetic to keep your mind sharp between runs
        </Text>
        {highScore > 0 && (
          <Text style={styles.gameHighScore}>Best: {highScore}</Text>
        )}
        <TouchableOpacity onPress={startGame} activeOpacity={0.85}>
          <LinearGradient
            colors={COLORS.gradientAmber as unknown as [string, string, ...string[]]}
            start={{ x: 0, y: 0 }}
            end={{ x: 1, y: 0 }}
            style={styles.gameStartBtn}
          >
            <Text style={styles.gameStartBtnText}>Start (60s)</Text>
          </LinearGradient>
        </TouchableOpacity>
      </View>
    );
  }

  return (
    <View style={styles.gameCard}>
      <View style={styles.gameHeader}>
        <Text style={styles.gameScore}>Score: {score}</Text>
        <Text
          style={[
            styles.gameTimer,
            timeLeft <= 10 && { color: COLORS.error },
          ]}
        >
          {timeLeft}s
        </Text>
      </View>
      <Text style={styles.gameProblem}>
        {problem.a} {problem.op} {problem.b}
      </Text>
      <View style={styles.gameOptions}>
        {options.map((opt, i) => (
          <TouchableOpacity
            key={i}
            style={styles.gameOptionBtn}
            onPress={() => handleAnswer(opt)}
            activeOpacity={0.7}
          >
            <Text style={styles.gameOptionText}>{opt}</Text>
          </TouchableOpacity>
        ))}
      </View>
    </View>
  );
}

function WaterTracker({ userId }: { userId: string }) {
  const today = new Date().toISOString().split("T")[0];
  const dailyLog = useQuery(api.fitness.getDailyLog, { userId, date: today });
  const addWater = useMutation(api.fitness.addWaterGlass);
  const removeWater = useMutation(api.fitness.removeWaterGlass);

  const glasses = dailyLog?.waterGlasses || 0;
  const goal = 8;
  const progress = glasses / goal;

  return (
    <View style={styles.waterCard}>
      <Text style={styles.waterTitle}>Hydration Tracker</Text>
      <View style={styles.waterVisual}>
        {Array.from({ length: goal }).map((_, i) => (
          <View
            key={i}
            style={[
              styles.waterGlass,
              i < glasses && styles.waterGlassFilled,
            ]}
          />
        ))}
      </View>
      <Text style={styles.waterCount}>
        {glasses} / {goal} glasses
      </Text>
      <View style={styles.waterProgressBg}>
        <View
          style={[
            styles.waterProgressFill,
            { width: `${Math.min(progress * 100, 100)}%` },
          ]}
        />
      </View>
      <View style={styles.waterButtons}>
        <TouchableOpacity
          style={styles.waterBtnMinus}
          onPress={() => removeWater({ userId })}
          disabled={glasses <= 0}
          activeOpacity={0.7}
        >
          <Text style={styles.waterBtnText}>-</Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={styles.waterBtnPlus}
          onPress={() => addWater({ userId })}
          activeOpacity={0.7}
        >
          <Text style={styles.waterBtnPlusText}>+ Add Glass</Text>
        </TouchableOpacity>
      </View>
    </View>
  );
}

export default function WellnessScreen({ userId }: { userId: string }) {
  const tip = getTodaysTip();

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
      <ScrollView
        contentContainerStyle={styles.scroll}
        showsVerticalScrollIndicator={false}
      >
        <Text style={styles.heading}>Wellness</Text>

        <LinearGradient
          colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
          start={{ x: 0, y: 0 }}
          end={{ x: 1, y: 1 }}
          style={styles.tipCard}
        >
          <View style={styles.tipHeader}>
            <Text style={styles.tipLabel}>Tip of the Day</Text>
            <View style={styles.tipCategoryBadge}>
              <Text style={styles.tipCategoryText}>{tip.category}</Text>
            </View>
          </View>
          <Text style={styles.tipText}>{tip.tip}</Text>
        </LinearGradient>

        <WaterTracker userId={userId} />

        <MathGame />

        <View style={styles.reminderCard}>
          <Text style={styles.reminderTitle}>Reminders</Text>
          <View style={styles.reminderItem}>
            <View style={styles.reminderDot} />
            <View style={styles.reminderContent}>
              <Text style={styles.reminderLabel}>Workout Reminder</Text>
              <Text style={styles.reminderTime}>Every day at 7:00 AM</Text>
            </View>
          </View>
          <View style={styles.reminderItem}>
            <View
              style={[styles.reminderDot, { backgroundColor: COLORS.info }]}
            />
            <View style={styles.reminderContent}>
              <Text style={styles.reminderLabel}>Hydration Reminder</Text>
              <Text style={styles.reminderTime}>Every 2 hours (9 AM - 9 PM)</Text>
            </View>
          </View>
          <Text style={styles.reminderNote}>
            Enable notifications in your device settings to receive reminders
          </Text>
        </View>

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
  tipCard: {
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  tipHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: SPACING.sm,
  },
  tipLabel: {
    fontSize: FONT_SIZE.xs,
    color: "rgba(255,255,255,0.7)",
    fontWeight: "700",
    textTransform: "uppercase",
    letterSpacing: 1.5,
  },
  tipCategoryBadge: {
    backgroundColor: "rgba(255,255,255,0.2)",
    paddingHorizontal: SPACING.sm,
    paddingVertical: 2,
    borderRadius: BORDER_RADIUS.sm,
  },
  tipCategoryText: {
    fontSize: FONT_SIZE.xs,
    color: "#fff",
    fontWeight: "700",
  },
  tipText: {
    fontSize: FONT_SIZE.lg,
    color: "#fff",
    lineHeight: 26,
    fontWeight: "500",
  },
  waterCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  waterTitle: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
    marginBottom: SPACING.md,
  },
  waterVisual: {
    flexDirection: "row",
    justifyContent: "center",
    gap: SPACING.sm,
    marginBottom: SPACING.md,
  },
  waterGlass: {
    width: 28,
    height: 36,
    borderRadius: 6,
    backgroundColor: COLORS.surfaceLight,
    borderWidth: 1.5,
    borderColor: COLORS.border,
  },
  waterGlassFilled: {
    backgroundColor: COLORS.info,
    borderColor: COLORS.info,
  },
  waterCount: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "800",
    color: COLORS.text,
    textAlign: "center",
    marginBottom: SPACING.sm,
  },
  waterProgressBg: {
    height: 8,
    backgroundColor: COLORS.surfaceLight,
    borderRadius: 4,
    overflow: "hidden",
    marginBottom: SPACING.md,
  },
  waterProgressFill: {
    height: "100%",
    backgroundColor: COLORS.info,
    borderRadius: 4,
  },
  waterButtons: {
    flexDirection: "row",
    gap: SPACING.sm,
  },
  waterBtnMinus: {
    width: 48,
    height: 48,
    borderRadius: BORDER_RADIUS.md,
    backgroundColor: COLORS.surfaceLight,
    alignItems: "center",
    justifyContent: "center",
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  waterBtnText: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "700",
    color: COLORS.textSecondary,
  },
  waterBtnPlus: {
    flex: 1,
    height: 48,
    borderRadius: BORDER_RADIUS.md,
    backgroundColor: COLORS.info,
    alignItems: "center",
    justifyContent: "center",
  },
  waterBtnPlusText: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: "#fff",
  },
  gameCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  gameTitle: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
  },
  gameDescription: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    marginTop: SPACING.xs,
    marginBottom: SPACING.md,
  },
  gameHighScore: {
    fontSize: FONT_SIZE.md,
    color: COLORS.warning,
    fontWeight: "700",
    marginBottom: SPACING.md,
  },
  gameStartBtn: {
    borderRadius: BORDER_RADIUS.md,
    paddingVertical: SPACING.md,
    alignItems: "center",
  },
  gameStartBtnText: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: "#fff",
  },
  gameHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginBottom: SPACING.md,
  },
  gameScore: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "800",
    color: COLORS.primary,
  },
  gameTimer: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "800",
    color: COLORS.text,
  },
  gameProblem: {
    fontSize: 48,
    fontWeight: "900",
    color: COLORS.text,
    textAlign: "center",
    marginBottom: SPACING.lg,
  },
  gameOptions: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: SPACING.sm,
  },
  gameOptionBtn: {
    flex: 1,
    minWidth: "45%",
    backgroundColor: COLORS.surfaceLight,
    borderRadius: BORDER_RADIUS.md,
    paddingVertical: SPACING.md,
    alignItems: "center",
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  gameOptionText: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "700",
    color: COLORS.text,
  },
  reminderCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    marginBottom: SPACING.md,
  },
  reminderTitle: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "700",
    color: COLORS.text,
    marginBottom: SPACING.md,
  },
  reminderItem: {
    flexDirection: "row",
    alignItems: "center",
    marginBottom: SPACING.md,
  },
  reminderDot: {
    width: 10,
    height: 10,
    borderRadius: 5,
    backgroundColor: COLORS.primaryLight,
    marginRight: SPACING.md,
  },
  reminderContent: {
    flex: 1,
  },
  reminderLabel: {
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
    color: COLORS.text,
  },
  reminderTime: {
    fontSize: FONT_SIZE.sm,
    color: COLORS.textSecondary,
    marginTop: 2,
  },
  reminderNote: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
    fontStyle: "italic",
    marginTop: SPACING.sm,
  },
});
