/**
 * Converts latitude and longitude to a unique Grid ID.
 * Resolution is approximately 50-60 meters.
 */
export const getGridId = (lat: number, lon: number): string => {
    // 0.0005 degrees ~ 55 meters at equator.
    const precision = 0.0005;
    const latIndex = Math.floor(lat / precision);
    const lonIndex = Math.floor(lon / precision);
    return `${latIndex}_${lonIndex}`;
}

/**
 * Returns the polygon coordinates for a given grid ID.
 * Useful for rendering the grid on the map.
 */
export const getGridPolygon = (cellId: string) => {
    const [latIndex, lonIndex] = cellId.split('_').map(Number);
    const precision = 0.0005;

    const minLat = latIndex * precision;
    const minLon = lonIndex * precision;
    const maxLat = (latIndex + 1) * precision;
    const maxLon = (lonIndex + 1) * precision;

    return [
        { latitude: minLat, longitude: minLon },
        { latitude: maxLat, longitude: minLon },
        { latitude: maxLat, longitude: maxLon },
        { latitude: minLat, longitude: maxLon },
    ];
}

export const GRID_PRECISION = 0.0005;
