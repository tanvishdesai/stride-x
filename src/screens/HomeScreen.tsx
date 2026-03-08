import React, { useState, useEffect, useRef, useMemo } from "react";
import {
  StyleSheet,
  View,
  Text,
  TouchableOpacity,
  Alert,
  Switch,
  StatusBar,
  Animated,
  ScrollView,
  Platform,
} from "react-native";
import MapLibreGL from "@maplibre/maplibre-react-native";
import { LinearGradient } from "expo-linear-gradient";
import { Ionicons } from "@expo/vector-icons";
import { useLocationTracker } from "../hooks/useLocationTracker";
import {
  findClosedLoops,
  Coordinate,
  computePathDistance,
  estimateCalories,
} from "../utils/geometry";
import { useMutation, useQuery } from "convex/react";
import { api } from "../../convex/_generated/api";
import { COLORS, SPACING, FONT_SIZE, BORDER_RADIUS } from "../utils/theme";
import { formatArea, formatDistance } from "../utils/ranks";

MapLibreGL.setAccessToken(null);

const DARK_STYLE = "https://tiles.openfreemap.org/styles/dark";

function getColorForOwner(ownerId: string) {
  const idx =
    Math.abs(ownerId.split("").reduce((a, c) => a + c.charCodeAt(0), 0)) %
    COLORS.territoryColors.length;
  return {
    fill: COLORS.territoryColors[idx],
    stroke: COLORS.territoryStrokeColors[idx],
    solid: COLORS.territoryStrokeColors[idx].replace(/[\d.]+\)$/, "1)"),
  };
}

function PulsingDot() {
  const scale = useRef(new Animated.Value(1)).current;
  const opacity = useRef(new Animated.Value(1)).current;

  useEffect(() => {
    const pulse = Animated.loop(
      Animated.parallel([
        Animated.sequence([
          Animated.timing(scale, { toValue: 1.8, duration: 800, useNativeDriver: true }),
          Animated.timing(scale, { toValue: 1, duration: 800, useNativeDriver: true }),
        ]),
        Animated.sequence([
          Animated.timing(opacity, { toValue: 0.3, duration: 800, useNativeDriver: true }),
          Animated.timing(opacity, { toValue: 1, duration: 800, useNativeDriver: true }),
        ]),
      ])
    );
    pulse.start();
    return () => pulse.stop();
  }, [scale, opacity]);

  return (
    <View style={styles.liveDotContainer}>
      <Animated.View style={[styles.liveDotRing, { transform: [{ scale }], opacity }]} />
      <View style={styles.liveDotCore} />
    </View>
  );
}

interface SelectedTerritory {
  ownerName: string;
  ownerId: string;
  area: number;
  claimedAt: number;
  isOwn: boolean;
}

interface LegendEntry {
  ownerId: string;
  ownerName: string;
  totalArea: number;
  zoneCount: number;
  isOwn: boolean;
}

function toGeoJSONCoords(coords: { latitude: number; longitude: number }[]) {
  const ring = coords.map((c) => [c.longitude, c.latitude]);
  if (
    ring.length > 0 &&
    (ring[0][0] !== ring[ring.length - 1][0] || ring[0][1] !== ring[ring.length - 1][1])
  ) {
    ring.push([...ring[0]]);
  }
  return ring;
}

export default function HomeScreen({ userId }: { userId: string }) {
  const {
    location,
    path,
    isTracking,
    startTracking,
    stopTracking,
    mockMode,
    setMockMode,
    setManualLocation,
  } = useLocationTracker();

  const [claimedPolygons, setClaimedPolygons] = useState<any[]>([]);
  const [runStats, setRunStats] = useState<{
    distance: number;
    territories: number;
  } | null>(null);
  const [selectedTerritory, setSelectedTerritory] = useState<SelectedTerritory | null>(null);
  const [legendVisible, setLegendVisible] = useState(false);

  const cameraRef = useRef<MapLibreGL.Camera>(null);
  const allTerritories = useQuery(api.territory.getAllTerritoryWithOwners) || [];
  const saveRunMutation = useMutation(api.runs.saveRun);

  const legendData = useMemo<LegendEntry[]>(() => {
    const map = new Map<string, LegendEntry>();
    for (const t of allTerritories) {
      const existing = map.get(t.ownerId);
      if (existing) {
        existing.totalArea += t.area;
        existing.zoneCount += 1;
      } else {
        map.set(t.ownerId, {
          ownerId: t.ownerId,
          ownerName: t.ownerName,
          totalArea: t.area,
          zoneCount: 1,
          isOwn: t.ownerId === userId,
        });
      }
    }
    const entries = Array.from(map.values());
    entries.sort((a, b) => {
      if (a.isOwn) return -1;
      if (b.isOwn) return 1;
      return b.totalArea - a.totalArea;
    });
    return entries;
  }, [allTerritories, userId]);

  const handleStart = () => {
    setClaimedPolygons([]);
    setRunStats(null);
    setSelectedTerritory(null);
    setLegendVisible(false);
    startTracking();
  };

  const handleStop = async () => {
    stopTracking();

    const simplePath: Coordinate[] = path.map((p) => ({
      latitude: p.coords.latitude,
      longitude: p.coords.longitude,
    }));

    const newPolygons = findClosedLoops(simplePath);
    const distance = computePathDistance(simplePath);
    const duration =
      path.length >= 2
        ? path[path.length - 1].timestamp - path[0].timestamp
        : 0;
    const calories = estimateCalories(distance);

    if (newPolygons.length === 0) {
      Alert.alert(
        "Run Complete",
        `${formatDistance(distance)} covered. No closed loops formed - try running in a loop to claim territory!`
      );
    } else {
      const totalArea = newPolygons.reduce(
        (sum: number, p: any) => sum + p.area,
        0
      );
      Alert.alert(
        "Territory Claimed!",
        `${newPolygons.length} zone(s) captured!\n${formatArea(totalArea)} of new territory\n${formatDistance(distance)} covered`
      );
      setClaimedPolygons(newPolygons);
    }

    setRunStats({ distance, territories: newPolygons.length });

    const pathData = path.map((p) => ({
      latitude: p.coords.latitude,
      longitude: p.coords.longitude,
      timestamp: p.timestamp,
    }));

    try {
      await saveRunMutation({
        userId,
        path: pathData,
        distance,
        duration,
        caloriesBurned: calories,
        startTime: path[0]?.timestamp || Date.now(),
        endTime: Date.now(),
        newTerritories: newPolygons,
      });
    } catch (e) {
      console.error("Failed to save run:", e);
    }
  };

  const handleTerritoryTap = (territory: typeof allTerritories[number]) => {
    setLegendVisible(false);
    setSelectedTerritory({
      ownerName: territory.ownerName,
      ownerId: territory.ownerId,
      area: territory.area,
      claimedAt: territory.claimedAt,
      isOwn: territory.ownerId === userId,
    });
  };

  useEffect(() => {
    if (location && !mockMode && cameraRef.current) {
      cameraRef.current.setCamera({
        centerCoordinate: [location.coords.longitude, location.coords.latitude],
        zoomLevel: 16,
        animationDuration: 500,
      });
    }
  }, [location, mockMode]);

  const defaultCenter: [number, number] = [
    location?.coords.longitude || 72.6369,
    location?.coords.latitude || 23.2156,
  ];

  const liveDistance =
    isTracking && path.length >= 2
      ? computePathDistance(
          path.map((p) => ({
            latitude: p.coords.latitude,
            longitude: p.coords.longitude,
          }))
        )
      : 0;

  const territoriesGeoJSON = useMemo(() => {
    const features = allTerritories.map((t, idx) => {
      const isOwn = t.ownerId === userId;
      const colors = getColorForOwner(t.ownerId);
      return {
        type: "Feature" as const,
        id: idx,
        properties: {
          territoryIndex: idx,
          ownerId: t.ownerId,
          fillColor: isOwn ? "rgba(0, 230, 118, 0.30)" : colors.fill,
          strokeColor: isOwn ? "rgba(0, 230, 118, 0.75)" : colors.stroke,
        },
        geometry: {
          type: "Polygon" as const,
          coordinates: [toGeoJSONCoords(t.coordinates)],
        },
      };
    });
    return { type: "FeatureCollection" as const, features };
  }, [allTerritories, userId]);

  const sessionGeoJSON = useMemo(() => {
    const features = claimedPolygons.map((p, idx) => ({
      type: "Feature" as const,
      properties: { idx },
      geometry: {
        type: "Polygon" as const,
        coordinates: [toGeoJSONCoords(p.coordinates)],
      },
    }));
    return { type: "FeatureCollection" as const, features };
  }, [claimedPolygons]);

  const pathGeoJSON = useMemo(() => {
    if (path.length < 2) return null;
    return {
      type: "Feature" as const,
      properties: {},
      geometry: {
        type: "LineString" as const,
        coordinates: path.map((p) => [p.coords.longitude, p.coords.latitude]),
      },
    };
  }, [path]);

  const handleMapPress = (feature: any) => {
    setSelectedTerritory(null);
    setLegendVisible(false);
  };

  const handleTerritoryPress = (e: any) => {
    const feature = e?.features?.[0];
    if (!feature) return;
    const idx = feature.properties?.territoryIndex;
    if (idx != null && allTerritories[idx]) {
      handleTerritoryTap(allTerritories[idx]);
    }
  };

  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" backgroundColor="transparent" translucent />

      <MapLibreGL.MapView
        style={styles.map}
        mapStyle={DARK_STYLE}
        attributionEnabled={false}
        logoEnabled={false}
        onPress={handleMapPress}
      >
        <MapLibreGL.Camera
          ref={cameraRef}
          defaultSettings={{
            centerCoordinate: defaultCenter,
            zoomLevel: 15,
          }}
        />

        {/* Existing territories */}
        {territoriesGeoJSON.features.length > 0 &&
          territoriesGeoJSON.features.map((feature, idx) => (
            <MapLibreGL.ShapeSource
              key={`territory_${idx}`}
              id={`territory_source_${idx}`}
              shape={feature as any}
              onPress={() => {
                if (allTerritories[idx]) handleTerritoryTap(allTerritories[idx]);
              }}
            >
              <MapLibreGL.FillLayer
                id={`territory_fill_${idx}`}
                style={{
                  fillColor: feature.properties.fillColor,
                  fillOpacity: 1,
                }}
              />
              <MapLibreGL.LineLayer
                id={`territory_stroke_${idx}`}
                style={{
                  lineColor: feature.properties.strokeColor,
                  lineWidth: 1,
                }}
              />
            </MapLibreGL.ShapeSource>
          ))}

        {/* Session-claimed polygons */}
        {sessionGeoJSON.features.length > 0 && (
          <MapLibreGL.ShapeSource
            id="session_source"
            shape={sessionGeoJSON as any}
          >
            <MapLibreGL.FillLayer
              id="session_fill"
              style={{
                fillColor: "rgba(68, 138, 255, 0.35)",
                fillOpacity: 1,
              }}
            />
            <MapLibreGL.LineLayer
              id="session_stroke"
              style={{
                lineColor: "rgba(68, 138, 255, 0.85)",
                lineWidth: 2,
              }}
            />
          </MapLibreGL.ShapeSource>
        )}

        {/* Running path */}
        {pathGeoJSON && (
          <MapLibreGL.ShapeSource id="path_source" shape={pathGeoJSON as any}>
            <MapLibreGL.LineLayer
              id="path_line"
              style={{
                lineColor: COLORS.primary,
                lineWidth: 4,
                lineCap: "round",
                lineJoin: "round",
              }}
            />
          </MapLibreGL.ShapeSource>
        )}

        {/* Mock mode draggable marker */}
        {mockMode && location && (
          <MapLibreGL.PointAnnotation
            id="mock_marker"
            coordinate={[location.coords.longitude, location.coords.latitude]}
            draggable
            title="You (Dev Mode)"
            onDragEnd={(e: any) => {
              const coords = e?.geometry?.coordinates;
              if (coords) {
                setManualLocation(coords[1], coords[0]);
              }
            }}
          >
            <View style={styles.mockMarker}>
              <View style={styles.mockMarkerInner} />
            </View>
          </MapLibreGL.PointAnnotation>
        )}

        {/* User location indicator (non-mock mode) */}
        {!mockMode && <MapLibreGL.UserLocation visible animated />}
      </MapLibreGL.MapView>

      {/* Top bar */}
      <View style={styles.topBar}>
        <View style={styles.statsChip}>
          {isTracking ? (
            <>
              <PulsingDot />
              <Text style={styles.statsText}>
                {formatDistance(liveDistance)} | {path.length} pts
              </Text>
            </>
          ) : runStats ? (
            <Text style={styles.statsText}>
              {formatDistance(runStats.distance)} | {runStats.territories} zones
            </Text>
          ) : (
            <Text style={styles.statsText}>Territory</Text>
          )}
        </View>

        <View style={styles.topBarRight}>
          <TouchableOpacity
            style={styles.legendToggle}
            onPress={() => {
              setLegendVisible(!legendVisible);
              setSelectedTerritory(null);
            }}
            activeOpacity={0.7}
          >
            <Ionicons
              name={legendVisible ? "close" : "layers-outline"}
              size={18}
              color={legendVisible ? COLORS.primary : COLORS.text}
            />
          </TouchableOpacity>

          <View style={styles.devChip}>
            <Text style={styles.devText}>DEV</Text>
            <Switch
              value={mockMode}
              onValueChange={setMockMode}
              trackColor={{ false: COLORS.border, true: "rgba(0,230,118,0.3)" }}
              thumbColor={mockMode ? COLORS.primary : "#565D72"}
            />
          </View>
        </View>
      </View>

      {/* Legend panel */}
      {legendVisible && legendData.length > 0 && (
        <View style={styles.legendPanel}>
          <Text style={styles.legendTitle}>Territory Owners</Text>
          <ScrollView style={styles.legendScroll} showsVerticalScrollIndicator={false}>
            {legendData.map((entry) => {
              const colors = entry.isOwn
                ? { solid: "rgba(0, 230, 118, 1)" }
                : getColorForOwner(entry.ownerId);
              return (
                <View key={entry.ownerId} style={styles.legendRow}>
                  <View style={[styles.legendSwatch, { backgroundColor: colors.solid }]} />
                  <View style={styles.legendInfo}>
                    <Text style={styles.legendName} numberOfLines={1}>
                      {entry.isOwn ? "You" : entry.ownerName}
                    </Text>
                    <Text style={styles.legendStats}>
                      {entry.zoneCount} {entry.zoneCount === 1 ? "zone" : "zones"} · {formatArea(entry.totalArea)}
                    </Text>
                  </View>
                </View>
              );
            })}
          </ScrollView>
        </View>
      )}

      {/* Selected territory info panel */}
      {selectedTerritory && !isTracking && (
        <View style={styles.infoPanel}>
          <View style={styles.infoPanelHeader}>
            <View style={styles.infoPanelOwner}>
              <View
                style={[
                  styles.infoPanelSwatch,
                  {
                    backgroundColor: selectedTerritory.isOwn
                      ? "rgba(0, 230, 118, 1)"
                      : getColorForOwner(selectedTerritory.ownerId).solid,
                  },
                ]}
              />
              <Text style={styles.infoPanelName}>
                {selectedTerritory.isOwn ? "You" : selectedTerritory.ownerName}
              </Text>
            </View>
            <TouchableOpacity
              onPress={() => setSelectedTerritory(null)}
              hitSlop={{ top: 10, bottom: 10, left: 10, right: 10 }}
            >
              <Ionicons name="close" size={20} color={COLORS.textSecondary} />
            </TouchableOpacity>
          </View>
          <View style={styles.infoPanelDetails}>
            <View style={styles.infoPanelStat}>
              <Text style={styles.infoPanelStatLabel}>Area</Text>
              <Text style={styles.infoPanelStatValue}>{formatArea(selectedTerritory.area)}</Text>
            </View>
            <View style={styles.infoPanelDivider} />
            <View style={styles.infoPanelStat}>
              <Text style={styles.infoPanelStatLabel}>Claimed</Text>
              <Text style={styles.infoPanelStatValue}>
                {new Date(selectedTerritory.claimedAt).toLocaleDateString()}
              </Text>
            </View>
          </View>
        </View>
      )}

      {/* Run controls */}
      <View style={styles.controls}>
        {!isTracking ? (
          <TouchableOpacity onPress={handleStart} activeOpacity={0.85}>
            <LinearGradient
              colors={COLORS.gradientGreen as unknown as [string, string, ...string[]]}
              start={{ x: 0, y: 0 }}
              end={{ x: 1, y: 0 }}
              style={styles.gradientButton}
            >
              <Text style={styles.buttonText}>START RUN</Text>
            </LinearGradient>
          </TouchableOpacity>
        ) : (
          <TouchableOpacity onPress={handleStop} activeOpacity={0.85}>
            <LinearGradient
              colors={COLORS.gradientRed as unknown as [string, string, ...string[]]}
              start={{ x: 0, y: 0 }}
              end={{ x: 1, y: 0 }}
              style={styles.gradientButton}
            >
              <Text style={styles.buttonText}>STOP RUN</Text>
            </LinearGradient>
          </TouchableOpacity>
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
  map: {
    width: "100%",
    height: "100%",
  },
  topBar: {
    position: "absolute",
    top: 50,
    left: SPACING.md,
    right: SPACING.md,
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
  },
  topBarRight: {
    flexDirection: "row",
    alignItems: "center",
    gap: SPACING.sm,
  },
  statsChip: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: "rgba(15, 17, 23, 0.88)",
    paddingHorizontal: SPACING.md,
    paddingVertical: SPACING.sm + 4,
    borderRadius: BORDER_RADIUS.full,
    borderWidth: 1,
    borderColor: "rgba(0, 230, 118, 0.2)",
  },
  liveDotContainer: {
    width: 18,
    height: 18,
    alignItems: "center",
    justifyContent: "center",
    marginRight: SPACING.sm,
  },
  liveDotRing: {
    position: "absolute",
    width: 16,
    height: 16,
    borderRadius: 8,
    backgroundColor: "rgba(255, 82, 82, 0.3)",
  },
  liveDotCore: {
    width: 8,
    height: 8,
    borderRadius: 4,
    backgroundColor: COLORS.error,
  },
  statsText: {
    fontWeight: "800",
    fontSize: FONT_SIZE.md,
    color: COLORS.text,
    letterSpacing: 0.3,
  },
  legendToggle: {
    width: 38,
    height: 38,
    borderRadius: 19,
    backgroundColor: "rgba(15, 17, 23, 0.88)",
    alignItems: "center",
    justifyContent: "center",
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  devChip: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: "rgba(15, 17, 23, 0.88)",
    paddingHorizontal: SPACING.sm + 2,
    paddingVertical: SPACING.xs,
    borderRadius: BORDER_RADIUS.full,
    borderWidth: 1,
    borderColor: COLORS.border,
    gap: SPACING.xs,
  },
  devText: {
    fontSize: FONT_SIZE.xs,
    fontWeight: "800",
    color: COLORS.textSecondary,
    letterSpacing: 1,
  },
  legendPanel: {
    position: "absolute",
    top: 100,
    right: SPACING.md,
    width: 220,
    maxHeight: 280,
    backgroundColor: "rgba(15, 17, 23, 0.94)",
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.md,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  legendTitle: {
    fontSize: FONT_SIZE.xs,
    fontWeight: "800",
    color: COLORS.textSecondary,
    textTransform: "uppercase",
    letterSpacing: 1.5,
    marginBottom: SPACING.sm,
  },
  legendScroll: {
    maxHeight: 230,
  },
  legendRow: {
    flexDirection: "row",
    alignItems: "center",
    paddingVertical: 6,
    gap: SPACING.sm,
  },
  legendSwatch: {
    width: 12,
    height: 12,
    borderRadius: 3,
  },
  legendInfo: {
    flex: 1,
  },
  legendName: {
    fontSize: FONT_SIZE.sm,
    fontWeight: "700",
    color: COLORS.text,
  },
  legendStats: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
    marginTop: 1,
  },
  infoPanel: {
    position: "absolute",
    bottom: 170,
    left: SPACING.md,
    right: SPACING.md,
    backgroundColor: "rgba(15, 17, 23, 0.94)",
    borderRadius: BORDER_RADIUS.lg,
    padding: SPACING.md,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  infoPanelHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: SPACING.sm,
  },
  infoPanelOwner: {
    flexDirection: "row",
    alignItems: "center",
    gap: SPACING.sm,
  },
  infoPanelSwatch: {
    width: 14,
    height: 14,
    borderRadius: 4,
  },
  infoPanelName: {
    fontSize: FONT_SIZE.lg,
    fontWeight: "800",
    color: COLORS.text,
  },
  infoPanelDetails: {
    flexDirection: "row",
    alignItems: "center",
  },
  infoPanelStat: {
    flex: 1,
  },
  infoPanelStatLabel: {
    fontSize: FONT_SIZE.xs,
    color: COLORS.textLight,
    fontWeight: "600",
    textTransform: "uppercase",
    letterSpacing: 0.8,
  },
  infoPanelStatValue: {
    fontSize: FONT_SIZE.md,
    fontWeight: "700",
    color: COLORS.text,
    marginTop: 2,
  },
  infoPanelDivider: {
    width: 1,
    height: 30,
    backgroundColor: COLORS.border,
    marginHorizontal: SPACING.md,
  },
  controls: {
    position: "absolute",
    bottom: 100,
    left: SPACING.lg,
    right: SPACING.lg,
    alignItems: "center",
  },
  gradientButton: {
    paddingVertical: SPACING.md + 4,
    paddingHorizontal: SPACING.xxl + 16,
    borderRadius: BORDER_RADIUS.full,
  },
  buttonText: {
    color: "#fff",
    fontWeight: "900",
    fontSize: FONT_SIZE.xl,
    letterSpacing: 2,
    textAlign: "center",
  },
  mockMarker: {
    width: 24,
    height: 24,
    borderRadius: 12,
    backgroundColor: "rgba(0, 230, 118, 0.3)",
    alignItems: "center",
    justifyContent: "center",
  },
  mockMarkerInner: {
    width: 12,
    height: 12,
    borderRadius: 6,
    backgroundColor: COLORS.primary,
  },
});
