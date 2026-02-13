import React, { useEffect, useState } from 'react';
import { StyleSheet, View, Text, TouchableOpacity, Dimensions, Alert, Switch } from 'react-native';
import MapView, { Polyline, Polygon, PROVIDER_GOOGLE, Marker } from 'react-native-maps';
import { useLocationTracker } from '../hooks/useLocationTracker';
import { findClosedLoops, Coordinate } from '../utils/geometry';
import { useMutation, useQuery } from 'convex/react';
import { api } from '../../convex/_generated/api';

export default function HomeScreen() {
    const { 
        location, path, isTracking, startTracking, stopTracking,
        mockMode, setMockMode, setManualLocation
    } = useLocationTracker();

    const [claimedPolygons, setClaimedPolygons] = useState<any[]>([]);

    // Convex hooks
    const allTerritories = useQuery(api.territory.getAllTerritory) || [];
    const saveRunMutation = useMutation(api.runs.saveRun);

    const handleStart = () => {
        setClaimedPolygons([]); 
        startTracking();
    };

    const handleStop = async () => {
        stopTracking();
        
        const simplePath: Coordinate[] = path.map(p => ({
            latitude: p.coords.latitude,
            longitude: p.coords.longitude
        }));

        const newPolygons = findClosedLoops(simplePath);
        
        if (newPolygons.length === 0) {
            Alert.alert("No Territory Claimed", "You didn't walk in a closed loop!");
        } else {
             Alert.alert("Territory Claimed!", `You captured ${newPolygons.length} zone(s).`);
             setClaimedPolygons(newPolygons);
        }

        const pathData = path.map(p => ({
            latitude: p.coords.latitude,
            longitude: p.coords.longitude,
            timestamp: p.timestamp
        }));

        try {
            await saveRunMutation({
                userId: "temp_user_id", 
                path: pathData,
                distance: 0, 
                startTime: path[0]?.timestamp || Date.now(),
                endTime: Date.now(),
                newTerritories: newPolygons
            });
        } catch (e) {
            console.error("Failed to save run:", e);
        }
    };

    const initialRegion = {
        latitude: 37.78825,
        longitude: -122.4324,
        latitudeDelta: 0.01,
        longitudeDelta: 0.01,
    };

    return (
        <View style={styles.container}>
            <MapView
                style={styles.map}
                provider={PROVIDER_GOOGLE}
                initialRegion={initialRegion}
                region={location && !mockMode ? { // Only auto-follow in real mode, or let user drag in mock
                    latitude: location.coords.latitude,
                    longitude: location.coords.longitude,
                    latitudeDelta: 0.005,
                    longitudeDelta: 0.005,
                } : undefined}
                showsUserLocation={!mockMode} // Hide system dot in mock mode
                followsUserLocation={!mockMode}
            >
                {/* Historic Territory */}
                {allTerritories.map((t, idx) => (
                    <Polygon
                        key={t._id || idx}
                        coordinates={t.coordinates}
                        fillColor={t.ownerId === "temp_user_id" ? "rgba(0, 255, 0, 0.3)" : "rgba(255, 0, 0, 0.3)"}
                        strokeColor="rgba(0,0,0,0.5)"
                        strokeWidth={1}
                    />
                ))}
                
                {/* Session Territory */}
                 {claimedPolygons.map((p, idx) => (
                    <Polygon
                        key={`session_${idx}`}
                        coordinates={p.coordinates}
                        fillColor="rgba(0, 0, 255, 0.3)"
                        strokeColor="rgba(0,0,255,0.8)"
                        strokeWidth={2}
                    />
                ))}

                {/* Path */}
                <Polyline
                    coordinates={path.map(p => p.coords)}
                    strokeColor="#0000FF"
                    strokeWidth={5}
                />

                {/* Draggable Marker for Dev Mode */}
                {mockMode && location && (
                    <Marker 
                        draggable
                        coordinate={{
                            latitude: location.coords.latitude,
                            longitude: location.coords.longitude
                        }}
                        pinColor="blue"
                        title="You (Mock)"
                        onDragEnd={(e) => {
                            const { latitude, longitude } = e.nativeEvent.coordinate;
                            setManualLocation(latitude, longitude);
                        }}
                    />
                )}
            </MapView>

            <View style={styles.controls}>
                {!isTracking ? (
                    <TouchableOpacity style={[styles.button, styles.startButton]} onPress={handleStart}>
                        <Text style={styles.buttonText}>START RUN</Text>
                    </TouchableOpacity>
                ) : (
                    <TouchableOpacity style={[styles.button, styles.stopButton]} onPress={handleStop}>
                        <Text style={styles.buttonText}>STOP RUN</Text>
                    </TouchableOpacity>
                )}
            </View>
            
            {/* Top Bar Stats */}
             <View style={styles.stats}>
                <Text style={styles.statText}>
                    {isTracking ? "Tracking..." : "Ready"} | {claimedPolygons.length} Zones
                </Text>
            </View>

            {/* Dev Mode Toggle */}
            <View style={styles.devMode}>
                <Text style={styles.devText}>Dev Mode (Drag)</Text>
                <Switch 
                    value={mockMode} 
                    onValueChange={setMockMode} 
                />
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
    },
    map: {
        width: '100%',
        height: '100%',
    },
    controls: {
        position: 'absolute',
        bottom: 50,
        left: 20,
        right: 20,
        alignItems: 'center',
    },
    button: {
        paddingVertical: 15,
        paddingHorizontal: 40,
        borderRadius: 30,
        elevation: 5,
    },
    startButton: {
        backgroundColor: '#4CAF50',
    },
    stopButton: {
        backgroundColor: '#F44336',
    },
    buttonText: {
        color: 'white',
        fontWeight: 'bold',
        fontSize: 18,
    },
    stats: {
        position: 'absolute',
        top: 50,
        left: 20,
        backgroundColor: 'rgba(255,255,255,0.9)',
        padding: 10,
        borderRadius: 10,
        elevation: 3
    },
    statText: {
        fontWeight: 'bold',
        fontSize: 16
    },
    devMode: {
        position: 'absolute',
        top: 50,
        right: 20,
        backgroundColor: 'rgba(255,255,255,0.9)',
        padding: 8,
        borderRadius: 10,
        flexDirection: 'row',
        alignItems: 'center',
        elevation: 3
    },
    devText: {
        marginRight: 5,
        fontSize: 12,
        fontWeight: 'bold'
    }
});
