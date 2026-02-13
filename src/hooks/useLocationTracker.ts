import * as Location from 'expo-location';
import { useState, useRef, useEffect } from 'react';
import { Alert } from 'react-native';
import { smoothPath, Coordinate } from '../utils/geometry';

export const useLocationTracker = () => {
    const [location, setLocation] = useState<Location.LocationObject | null>(null);
    const [path, setPath] = useState<Location.LocationObject[]>([]);
    const [isTracking, setIsTracking] = useState(false);
    const [mockMode, setMockMode] = useState(false); // Toggle for Dev Mode
    const subscriptionRef = useRef<Location.LocationSubscription | null>(null);

    const requestPermissions = async () => {
        const { status } = await Location.requestForegroundPermissionsAsync();
        if (status !== 'granted') {
            Alert.alert('Permission Denied', 'Allow location access to track runs.');
            return false;
        }
        return true;
    };

    // Allows manual location injection (for drag-and-drop testing)
    const setManualLocation = (lat: number, lon: number) => {
        if (!mockMode) return;

        const timestamp = Date.now();
        const newLocation: Location.LocationObject = {
            coords: {
                latitude: lat,
                longitude: lon,
                altitude: 0,
                accuracy: 5,
                altitudeAccuracy: 5,
                heading: 0,
                speed: 0
            },
            timestamp
        };

        setLocation(newLocation);

        if (isTracking) {
            setPath((prev) => [...prev, newLocation]);
        }
    };

    const startTracking = async () => {
        if (!mockMode) {
            const hasPermission = await requestPermissions();
            if (!hasPermission) return;
        }

        setIsTracking(true);
        setPath([]);

        // If real GPS, start subscription
        if (!mockMode) {
            const current = await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.High });
            setLocation(current);
            setPath([current]);

            subscriptionRef.current = await Location.watchPositionAsync(
                {
                    accuracy: Location.Accuracy.High,
                    timeInterval: 1000,
                    distanceInterval: 2,
                },
                (newLocation) => {
                    setLocation(newLocation);

                    setPath((prev) => {
                        const lastParams = prev.length > 0 ? prev[prev.length - 1] : null;
                        if (lastParams) {
                            const latDiff = Math.abs(newLocation.coords.latitude - lastParams.coords.latitude);
                            const lonDiff = Math.abs(newLocation.coords.longitude - lastParams.coords.longitude);
                            if (latDiff < 0.00003 && lonDiff < 0.00003) {
                                return prev;
                            }
                        }
                        return [...prev, newLocation];
                    });
                }
            );
        } else {
            // In Mock Mode, just set tracking true. 
            // Location is updated via setManualLocation externally.
            if (!location) {
                // Initialize with a default if null
                const defaultLoc: Location.LocationObject = {
                    coords: { latitude: 37.78825, longitude: -122.4324, altitude: 0, accuracy: 0, altitudeAccuracy: 0, heading: 0, speed: 0 },
                    timestamp: Date.now()
                };
                setLocation(defaultLoc);
                setPath([defaultLoc]);
            } else {
                setPath([location]);
            }
        }
    };

    const stopTracking = () => {
        if (subscriptionRef.current) {
            subscriptionRef.current.remove();
            subscriptionRef.current = null;
        }
        setIsTracking(false);
    };

    return {
        location,
        path,
        isTracking,
        startTracking,
        stopTracking,
        setPath,
        mockMode,
        setMockMode,
        setManualLocation
    };
};
