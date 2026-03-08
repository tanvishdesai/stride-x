import * as turf from '@turf/turf';

export interface Coordinate {
    latitude: number;
    longitude: number;
}

/**
 * Validates and converts a list of coordinates to a Turf LineString.
 */
const toLineString = (path: Coordinate[]) => {
    if (path.length < 2) return null;
    const coords = path.map(p => [p.longitude, p.latitude]);
    return turf.lineString(coords);
};

/**
 * Detects self-intersections and extracts closed loops (Polygons).
 * Returns an array of Polygons.
 */
export const findClosedLoops = (path: Coordinate[]) => {
    if (path.length < 3) return [];

    const loops: { coordinates: Coordinate[]; center: Coordinate; area: number }[] = [];

    // Naive approach: efficient for small paths (runs < 1-2 hours).
    // iterate through lines and find intersections.
    // However, turf.polygonize is the standard way to turn a self-intersecting line into polygons.

    try {
        const line = toLineString(path);
        if (!line) return [];

        // turf.polygonize requires a full graph or node structure, but `turf.unkinkPolygon` 
        // or just treating it as a polygon and fixing it might work.
        // Better: Explicitly close the loop if start~=end, or use polygonize on the union of lines.

        // Let's try `turf.lineToPolygon` conceptually but that just closes start/end.
        // We need sub-loops.

        // Alternative: Check for self-intersections.
        const kinks = turf.kinks(line);

        // If kinks found, split the line at intersections and polygonize?
        // Actually, `turf.polygonize` works on a FeatureCollection of LineStrings.

        // Let's try to construct a polygon directly. If it has self-intersections, `cleanCoords` or `unkink` might separate them.

        // NOTE: For a running app, a "loop" is formed when you cross your own path.
        // So we can treat the entire path as a potential set of polygons.

        // 1. Close the path (connect end to start).
        const closedPath = [...path, path[0]];
        const closedLineCoords = closedPath.map(p => [p.longitude, p.latitude]);
        const poly = turf.polygon([closedLineCoords]);

        // 2. Unkink
        const unkinked = turf.unkinkPolygon(poly);

        // 3. Filter valid polygons (filtering out tiny artifacts)
        const validFeatures = unkinked.features.filter(f => {
            const area = turf.area(f);
            return area > 50; // Filter tiny loops (< 50 sq meters)
        });

        return validFeatures.map(f => {
            const coords = f.geometry.coordinates[0].map(p => ({
                latitude: p[1],
                longitude: p[0]
            }));
            const center = turf.center(f);
            const area = turf.area(f);
            return {
                coordinates: coords,
                center: { latitude: center.geometry.coordinates[1], longitude: center.geometry.coordinates[0] },
                area
            };
        });

    } catch (e) {
        console.warn("Error finding loops:", e);
        return [];
    }
};

/**
 * Simplifies path by removing points that are too close (noise filtering).
 */
export const smoothPath = (path: Coordinate[], distanceThresholdMeters: number = 5): Coordinate[] => {
    if (path.length < 2) return path;

    const smoothed: Coordinate[] = [path[0]];
    let lastPoint = path[0];

    for (let i = 1; i < path.length; i++) {
        const current = path[i];
        const from = turf.point([lastPoint.longitude, lastPoint.latitude]);
        const to = turf.point([current.longitude, current.latitude]);
        const dist = turf.distance(from, to, { units: 'meters' });

        if (dist >= distanceThresholdMeters) {
            smoothed.push(current);
            lastPoint = current;
        }
    }
    return smoothed;
};

/**
 * Computes total distance along a path in meters using Turf.js.
 */
export const computePathDistance = (path: Coordinate[]): number => {
    if (path.length < 2) return 0;
    const coords = path.map(p => [p.longitude, p.latitude]);
    const line = turf.lineString(coords);
    return turf.length(line, { units: 'meters' });
};

/**
 * Estimates calories burned based on distance and duration.
 * Rough estimate: ~60 calories per km for a 70kg person.
 */
export const estimateCalories = (distanceMeters: number): number => {
    const km = distanceMeters / 1000;
    return Math.round(km * 60);
};
