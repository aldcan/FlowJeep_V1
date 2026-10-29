/**
 * FlowJeep Dynamic Road Routing Service
 * Connects vehicles located off-corridor to the franchised transit route
 * via genuine turn-by-turn road networks (OSRM), avoiding straight-line clipping.
 */

interface RouteResult {
  coords: [number, number][];
  distanceKm: number;
  durationMinutes: number;
}

const cache = new Map<string, { result: RouteResult; timestamp: number }>();
const CACHE_TTL_MS = 60000; // 1 minute cache

function makeKey(start: [number, number], end: [number, number]): string {
  // Round to ~30 meters precision
  const sLat = start[0].toFixed(3);
  const sLng = start[1].toFixed(3);
  const eLat = end[0].toFixed(3);
  const eLng = end[1].toFixed(3);
  return `${sLat},${sLng}->${eLat},${eLng}`;
}

export async function fetchRoadApproachRoute(
  start: [number, number],
  end: [number, number]
): Promise<RouteResult | null> {
  const key = makeKey(start, end);
  const cached = cache.get(key);
  if (cached && Date.now() - cached.timestamp < CACHE_TTL_MS) {
    return cached.result;
  }

  // OSRM expects {lng},{lat};{lng},{lat}
  const url = `https://router.project-osrm.org/route/v1/driving/${start[1]},${start[0]};${end[1]},${end[0]}?overview=full&geometries=geojson`;

  try {
    const res = await fetch(url, { signal: AbortSignal.timeout(4500) });
    if (!res.ok) return null;
    const data = await res.json();
    if (data.code === 'Ok' && data.routes && data.routes.length > 0) {
      const route = data.routes[0];
      // Convert GeoJSON [lon, lat] to Leaflet [lat, lon]
      const rawCoords = route.geometry.coordinates as [number, number][];
      const coords: [number, number][] = rawCoords.map(([lng, lat]) => [lat, lng]);

      const result: RouteResult = {
        coords,
        distanceKm: route.distance / 1000,
        durationMinutes: route.duration / 60,
      };

      cache.set(key, { result, timestamp: Date.now() });
      return result;
    }
  } catch (err) {
    // Graceful fallback on network timeout
    console.warn('[roadRoutingService] OSRM approach route fetch failed:', err);
  }

  return null;
}
