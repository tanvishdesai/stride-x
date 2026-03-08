import React, { useState, useEffect } from "react";
import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  StyleSheet,
  Alert,
  ActivityIndicator,
  StatusBar,
} from "react-native";
import { LinearGradient } from "expo-linear-gradient";
import * as Location from "expo-location";
import { useUser } from "@clerk/clerk-expo";
import { useMutation } from "convex/react";
import { api } from "../../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../../utils/theme";

interface DetectedLocation {
  locality: string;
  city: string;
  state: string;
}

export default function MohallaSelectScreen() {
  const { user: clerkUser } = useUser();
  const createUser = useMutation(api.users.createUser);
  const getOrCreateMohalla = useMutation(api.mohallas.getOrCreateMohalla);

  const [detecting, setDetecting] = useState(true);
  const [detectedLocation, setDetectedLocation] =
    useState<DetectedLocation | null>(null);
  const [customMohalla, setCustomMohalla] = useState("");
  const [customCity, setCustomCity] = useState("");
  const [customState, setCustomState] = useState("");
  const [useCustom, setUseCustom] = useState(false);
  const [saving, setSaving] = useState(false);
  const [focusedField, setFocusedField] = useState<string | null>(null);

  useEffect(() => {
    detectLocation();
  }, []);

  const detectLocation = async () => {
    setDetecting(true);
    try {
      const { status } = await Location.requestForegroundPermissionsAsync();
      if (status !== "granted") {
        setUseCustom(true);
        setDetecting(false);
        return;
      }

      const loc = await Location.getCurrentPositionAsync({
        accuracy: Location.Accuracy.Balanced,
      });

      const [geocode] = await Location.reverseGeocodeAsync({
        latitude: loc.coords.latitude,
        longitude: loc.coords.longitude,
      });

      if (geocode) {
        setDetectedLocation({
          locality: geocode.subregion || geocode.district || geocode.city || "Unknown",
          city: geocode.city || geocode.region || "Unknown",
          state: geocode.region || "Unknown",
        });
      } else {
        setUseCustom(true);
      }
    } catch (e) {
      console.error("Location detection error:", e);
      setUseCustom(true);
    } finally {
      setDetecting(false);
    }
  };

  const handleConfirm = async (
    mohallaName: string,
    city: string,
    state: string
  ) => {
    if (!mohallaName.trim() || !city.trim() || !state.trim()) {
      Alert.alert("Error", "Please fill in all location fields");
      return;
    }

    setSaving(true);
    try {
      const mohallaId = await getOrCreateMohalla({
        name: mohallaName.trim(),
        city: city.trim(),
        state: state.trim(),
      });

      await createUser({
        name:
          clerkUser?.fullName ||
          clerkUser?.firstName ||
          "StrideX Runner",
        email:
          clerkUser?.primaryEmailAddress?.emailAddress || "user@stridex.app",
        avatarUrl: clerkUser?.imageUrl,
        mohallaId,
      });
    } catch (e) {
      console.error("Failed to save:", e);
      Alert.alert("Error", "Failed to save profile. Please try again.");
    } finally {
      setSaving(false);
    }
  };

  if (detecting) {
    return (
      <View style={[styles.container, styles.centered]}>
        <StatusBar
          barStyle="light-content"
          backgroundColor={COLORS.background}
        />
        <ActivityIndicator size="large" color={COLORS.primary} />
        <Text style={styles.detectingText}>Detecting your location...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
      <View style={styles.content}>
        <View style={styles.header}>
          <Text style={styles.title}>Choose Your Mohalla</Text>
          <Text style={styles.subtitle}>
            Your territory claims will represent your mohalla in the Mohalla
            Wars leaderboard
          </Text>
        </View>

        {detectedLocation && !useCustom && (
          <View style={styles.detectedCard}>
            <Text style={styles.detectedLabel}>Detected Location</Text>
            <Text style={styles.detectedName}>
              {detectedLocation.locality}
            </Text>
            <Text style={styles.detectedCity}>
              {detectedLocation.city}, {detectedLocation.state}
            </Text>

            <TouchableOpacity
              onPress={() =>
                handleConfirm(
                  detectedLocation.locality,
                  detectedLocation.city,
                  detectedLocation.state
                )
              }
              disabled={saving}
              activeOpacity={0.85}
            >
              <LinearGradient
                colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
                start={{ x: 0, y: 0 }}
                end={{ x: 1, y: 0 }}
                style={styles.primaryButton}
              >
                {saving ? (
                  <ActivityIndicator color="#fff" />
                ) : (
                  <Text style={styles.buttonText}>
                    Join {detectedLocation.locality}
                  </Text>
                )}
              </LinearGradient>
            </TouchableOpacity>

            <TouchableOpacity
              style={styles.customToggle}
              onPress={() => {
                setUseCustom(true);
                setCustomMohalla(detectedLocation.locality);
                setCustomCity(detectedLocation.city);
                setCustomState(detectedLocation.state);
              }}
            >
              <Text style={styles.customToggleText}>
                Not right? Enter manually
              </Text>
            </TouchableOpacity>
          </View>
        )}

        {useCustom && (
          <View style={styles.form}>
            <Text style={styles.inputLabel}>Mohalla / Ward / Locality</Text>
            <TextInput
              style={[
                styles.input,
                focusedField === "mohalla" && styles.inputFocused,
              ]}
              placeholder="e.g. Sector 7, Memnagar, Navrangpura"
              placeholderTextColor={COLORS.textLight}
              value={customMohalla}
              onChangeText={setCustomMohalla}
              onFocus={() => setFocusedField("mohalla")}
              onBlur={() => setFocusedField(null)}
            />

            <Text style={styles.inputLabel}>City</Text>
            <TextInput
              style={[
                styles.input,
                focusedField === "city" && styles.inputFocused,
              ]}
              placeholder="e.g. Gandhinagar, Ahmedabad"
              placeholderTextColor={COLORS.textLight}
              value={customCity}
              onChangeText={setCustomCity}
              onFocus={() => setFocusedField("city")}
              onBlur={() => setFocusedField(null)}
            />

            <Text style={styles.inputLabel}>State</Text>
            <TextInput
              style={[
                styles.input,
                focusedField === "state" && styles.inputFocused,
              ]}
              placeholder="e.g. Gujarat"
              placeholderTextColor={COLORS.textLight}
              value={customState}
              onChangeText={setCustomState}
              onFocus={() => setFocusedField("state")}
              onBlur={() => setFocusedField(null)}
            />

            <TouchableOpacity
              onPress={() =>
                handleConfirm(customMohalla, customCity, customState)
              }
              disabled={saving}
              activeOpacity={0.85}
              style={{ marginTop: SPACING.md }}
            >
              <LinearGradient
                colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
                start={{ x: 0, y: 0 }}
                end={{ x: 1, y: 0 }}
                style={styles.primaryButton}
              >
                {saving ? (
                  <ActivityIndicator color="#fff" />
                ) : (
                  <Text style={styles.buttonText}>Join Mohalla</Text>
                )}
              </LinearGradient>
            </TouchableOpacity>

            {detectedLocation && (
              <TouchableOpacity
                style={styles.customToggle}
                onPress={() => setUseCustom(false)}
              >
                <Text style={styles.customToggleText}>
                  Use detected location instead
                </Text>
              </TouchableOpacity>
            )}
          </View>
        )}
      </View>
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
  content: {
    flex: 1,
    paddingHorizontal: SPACING.xl,
    paddingTop: 80,
  },
  header: {
    marginBottom: SPACING.xl,
  },
  title: {
    fontSize: FONT_SIZE.xxxl,
    fontWeight: "900",
    color: COLORS.text,
    letterSpacing: -0.5,
  },
  subtitle: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    marginTop: SPACING.sm,
    lineHeight: 22,
  },
  detectingText: {
    marginTop: SPACING.md,
    fontSize: FONT_SIZE.lg,
    color: COLORS.textSecondary,
  },
  detectedCard: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.lg,
    borderWidth: 1,
    borderColor: "rgba(0, 230, 118, 0.3)",
  },
  detectedLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.primary,
    fontWeight: "700",
    textTransform: "uppercase",
    letterSpacing: 1.5,
    marginBottom: SPACING.sm,
  },
  detectedName: {
    fontSize: FONT_SIZE.xxl,
    fontWeight: "800",
    color: COLORS.text,
  },
  detectedCity: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    marginBottom: SPACING.lg,
  },
  primaryButton: {
    borderRadius: BORDER_RADIUS.md,
    paddingVertical: SPACING.md + 4,
    alignItems: "center",
    justifyContent: "center",
  },
  buttonText: {
    color: "#fff",
    fontSize: FONT_SIZE.lg,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  customToggle: {
    alignItems: "center",
    marginTop: SPACING.md,
  },
  customToggleText: {
    color: COLORS.primary,
    fontSize: FONT_SIZE.md,
    fontWeight: "600",
  },
  form: {
    gap: SPACING.sm,
  },
  inputLabel: {
    fontSize: FONT_SIZE.sm,
    color: COLORS.textSecondary,
    fontWeight: "700",
    marginTop: SPACING.sm,
    textTransform: "uppercase",
    letterSpacing: 0.5,
  },
  input: {
    backgroundColor: COLORS.surface,
    borderRadius: BORDER_RADIUS.md,
    paddingHorizontal: SPACING.lg,
    paddingVertical: SPACING.md,
    fontSize: FONT_SIZE.lg,
    color: COLORS.text,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  inputFocused: {
    borderColor: COLORS.primary,
    backgroundColor: COLORS.surfaceElevated,
  },
});
