import React, { useEffect, useRef, useState, useMemo } from 'react';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import {
  MapPin,
  ChevronDown,
  ChevronUp,
  Crosshair,
  Plus,
  Minus,
  Navigation,
  User,
  Users,
  Radio,
  Clock,
  Sparkles,
} from 'lucide-react';
import { AuthUser } from '../../types/auth';
import {
  subscribeAssignedJeepney,
  subscribeLiveTelemetry,
  subscribeWaitingCommuters,
  DriverAssignedVehicleBundle,
} from '../../services/databaseService';
import { WaitingCommuterRecord, LiveTelemetryRecord } from '../../types/database';
import { PRIMARY_JEEPNEY_CORRIDORS } from '../../utils/jeepneyCorridors';
import { ROUTE_NV_ROAD_PATH } from '../../utils/routeNvPath';
import { fetchRoadApproachRoute } from '../../utils/roadRoutingService';


// Authentic Philippine Traditional Modern Jeepney Vector Icon
const traditionalJeepIconSvg = `
  <svg viewBox="0 0 44 40" width="36" height="32" fill="none" xmlns="http://www.w3.org/2000/svg">
    <ellipse cx="22" cy="37" rx="16" ry="2.5" fill="#000000" fill-opacity="0.28" />
    <rect x="5" y="27" width="5.5" height="10" rx="2" fill="#1E293B" />
    <rect x="33.5" y="27" width="5.5" height="10" rx="2" fill="#1E293B" />
    <path d="M7 17C7 15 8.5 13.5 10.5 13.5H33.5C35.5 13.5 37 15 37 17V29C37 30 36 31 35 31H9C8 31 7 30 7 29V17Z" fill="#800020" />
    <path d="M5 11C5 9.5 7 8.5 9 8.5H35C37 8.5 39 9.5 39 11V14.5H5V11Z" fill="#E2E8F0" stroke="#94A3B8" stroke-width="0.8" />
    <path d="M8 8.5C8 7 10 6 12 6H32C34 6 36 7 36 8.5H8Z" fill="#800020" />
    <circle cx="22" cy="4.5" r="1.5" fill="#F59E0B" />
    <path d="M21.5 6V4.5H22.5V6H21.5Z" fill="#D97706" />
    <path d="M4.5 13.5H39.5L37.5 16H6.5L4.5 13.5Z" fill="#CBD5E1" stroke="#64748B" stroke-width="0.6" />
    <rect x="9.5" y="15.5" width="11" height="7.5" rx="1.2" fill="#38BDF8" fill-opacity="0.85" stroke="#334155" stroke-width="0.8" />
    <rect x="23.5" y="15.5" width="11" height="7.5" rx="1.2" fill="#38BDF8" fill-opacity="0.85" stroke="#334155" stroke-width="0.8" />
    <path d="M11 16.5L16 16.5L13 22H11V16.5Z" fill="white" fill-opacity="0.45" />
    <path d="M25 16.5L30 16.5L27 22H25V16.5Z" fill="white" fill-opacity="0.45" />
    <path d="M10.5 23H33.5V29C33.5 30 32.5 30.5 31.5 30.5H12.5C11.5 30.5 10.5 30 10.5 29V23Z" fill="#F8FAFC" stroke="#94A3B8" stroke-width="0.8" />
    <line x1="16.5" y1="24.5" x2="16.5" y2="29" stroke="#64748B" stroke-width="1.2" stroke-linecap="round" />
    <line x1="22" y1="24.5" x2="22" y2="29" stroke="#64748B" stroke-width="1.5" stroke-linecap="round" />
    <line x1="27.5" y1="24.5" x2="27.5" y2="29" stroke="#64748B" stroke-width="1.2" stroke-linecap="round" />
    <circle cx="8.5" cy="25" r="2.5" fill="#FEF08A" stroke="#CBD5E1" stroke-width="0.9" />
    <circle cx="35.5" cy="25" r="2.5" fill="#FEF08A" stroke="#CBD5E1" stroke-width="0.9" />
    <circle cx="6.5" cy="22.5" r="1.3" fill="#F59E0B" />
    <circle cx="37.5" cy="22.5" r="1.3" fill="#F59E0B" />
    <rect x="6" y="30" width="32" height="3" rx="1.5" fill="#E2E8F0" stroke="#64748B" stroke-width="0.9" />
  </svg>
`;

interface DriverMapScreenProps {
  user: AuthUser | null;
  onSelectTab?: (tab: 'dashboard' | 'map' | 'forecast' | 'profile') => void;
}

// Distance in meters between two lat/lng coordinates (Haversine formula)
function getDistanceMeters(lat1: number, lon1: number, lat2: number, lon2: number): number {
  const R = 6371e3; // meters
  const phi1 = (lat1 * Math.PI) / 180;
  const phi2 = (lat2 * Math.PI) / 180;
  const deltaPhi = ((lat2 - lat1) * Math.PI) / 180;
  const deltaLambda = ((lon2 - lon1) * Math.PI) / 180;

  const a =
    Math.sin(deltaPhi / 2) * Math.sin(deltaPhi / 2) +
    Math.cos(phi1) * Math.cos(phi2) * Math.sin(deltaLambda / 2) * Math.sin(deltaLambda / 2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));

  return Math.round(R * c);
}

function formatDistanceText(meters: number): string {
  if (meters < 1000) {
    return `≈ ${meters} m from your location`;
  }
  return `≈ ${(meters / 1000).toFixed(1)} km from your location`;
}

function formatRelativeTime(timestamp: number): string {
  const diffSec = Math.floor((Date.now() - timestamp) / 1000);
  if (diffSec < 45) return 'Just now';
  const diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return `${diffMin} min ago`;
  const diffHour = Math.floor(diffMin / 60);
  return `${diffHour}h ago`;
}

export const DriverMapScreen: React.FC<DriverMapScreenProps> = ({ user }) => {
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const driverMarkerRef = useRef<L.Marker | null>(null);
  const commuterMarkersRef = useRef<Map<string, L.Marker>>(new Map());
  const otherVehiclesMarkersRef = useRef<Map<string, L.Marker>>(new Map());
  const corridorLayerRef = useRef<L.Polyline | null>(null);
  const isInitialCenteredRef = useRef<boolean>(false);

  // Real-time Database State
  const [bundle, setBundle] = useState<DriverAssignedVehicleBundle>({
    jeepney: null,
    telemetry: null,
    device: null,
    route: null,
  });
  const [liveTelemetries, setLiveTelemetries] = useState<LiveTelemetryRecord[]>([]);
  const [waitingCommuters, setWaitingCommuters] = useState<WaitingCommuterRecord[]>([]);
  const [deviceGpsCoords, setDeviceGpsCoords] = useState<[number, number] | null>(null);

  // UI Interactive State
  const [isDrawerMinimized, setIsDrawerMinimized] = useState(false);
  const [showAllPassengers, setShowAllPassengers] = useState(false);
  const isDriverFocused = typeof window !== 'undefined' && new URLSearchParams(window.location.search).get('focused') === '1';
  const isRouteDropdownOpen = typeof window !== 'undefined' && new URLSearchParams(window.location.search).get('dropdown') === '1';
  const [showRouteDropdown, setShowRouteDropdown] = useState(isRouteDropdownOpen);
  const [selectedCommuterId, setSelectedCommuterId] = useState<string | null>(null);
  const [isAutoFollow, setIsAutoFollow] = useState<boolean>(true);
  const autoFollowTimerRef = useRef<NodeJS.Timeout | null>(null);
  const isRecenteringRef = useRef<boolean>(false);
  const isZoomingRef = useRef<boolean>(false);

  const driverUid = user?.uid || '';

  // 1. Subscribe to Driver's assigned Jeepney & Telemetry (always active with fallback to primary fleet)
  useEffect(() => {
    const unsub = subscribeAssignedJeepney(
      driverUid,
      (updatedBundle) => {
        setBundle(updatedBundle);
      },
      {
        email: user?.email,
        driverId: user?.driverId,
        assignedJeepneyId: user?.assignedJeepneyId || 'JEEP-NCR-0482',
        assignedPlate: user?.assignedPlate || 'NDL-8421',
      }
    );
    return () => unsub();
  }, [driverUid, user?.email, user?.driverId, user?.assignedJeepneyId, user?.assignedPlate]);

  // 2. Subscribe to Fleet Live Telemetry (real vehicles from RTDB)
  useEffect(() => {
    const unsub = subscribeLiveTelemetry((records) => {
      setLiveTelemetries(records);
    });
    return () => unsub();
  }, []);

  // 3. Subscribe to Real Waiting Commuters from RTDB
  useEffect(() => {
    const unsub = subscribeWaitingCommuters((pings) => {
      // Filter for active waiting pings only (not expired or cancelled)
      const activePings = pings.filter(
        (p) => p.status === 'waiting' && p.pickupCoords?.lat && p.pickupCoords?.lng
      );
      setWaitingCommuters(activePings);
    });
    return () => unsub();
  }, []);

  // 4. Device GPS Geolocation
  useEffect(() => {
    if (!navigator.geolocation) return;

    const watchId = navigator.geolocation.watchPosition(
      (pos) => {
        setDeviceGpsCoords([pos.coords.latitude, pos.coords.longitude]);
      },
      () => {},
      { enableHighAccuracy: true, maximumAge: 10000, timeout: 15000 }
    );

    return () => {
      navigator.geolocation.clearWatch(watchId);
    };
  }, []);

  const targetJeepneyId = bundle.jeepney?.id || user?.assignedJeepneyId || 'JEEP-NCR-0482';
  const targetPlate = bundle.jeepney?.plateNumber || user?.assignedPlate || 'NDL-8421';

  // 1. Live synchronized telemetry for the driver's vehicle (prioritizing continuous RTDB updates)
  const activeDriverTelemetry = useMemo(() => {
    const foundInLive = liveTelemetries.find(
      (t) => t.jeepneyId === targetJeepneyId || t.plateNumber === targetPlate || t.jeepneyId === 'JEEP-NCR-0482'
    );
    if (foundInLive && foundInLive.currentCoord && foundInLive.currentCoord.length === 2) {
      return foundInLive;
    }
    if (bundle.telemetry && bundle.telemetry.currentCoord && bundle.telemetry.currentCoord.length === 2) {
      return bundle.telemetry;
    }
    return null;
  }, [liveTelemetries, targetJeepneyId, targetPlate, bundle.telemetry]);

  // 2. Real-time driver vehicle coordinates on Route NV (validated against NaN/null)
  const driverCoordinates: [number, number] = useMemo(() => {
    const raw = activeDriverTelemetry?.currentCoord;
    if (
      Array.isArray(raw) &&
      raw.length === 2 &&
      typeof raw[0] === 'number' &&
      !isNaN(raw[0]) &&
      typeof raw[1] === 'number' &&
      !isNaN(raw[1])
    ) {
      return [raw[0], raw[1]];
    }
    // Default to Route NV starting waypoint (Malinta Central Terminal)
    return [14.693004, 120.966322];
  }, [activeDriverTelemetry]);

  // Active Road Corridor: Matched from PRIMARY_JEEPNEY_CORRIDORS (same geometry as passenger-facing)
  const activeCorridor = useMemo(() => {
    const routeId = bundle.jeepney?.assignedRouteId || user?.assignedRouteId || 'route-1';
    // Match corridor or fallback to first transit corridor
    return (
      PRIMARY_JEEPNEY_CORRIDORS.find((c) => c.id === routeId) || PRIMARY_JEEPNEY_CORRIDORS.find((c) => c.id === 'route-novaliches-valenzuela') ||
      PRIMARY_JEEPNEY_CORRIDORS[0]
    );
  }, [bundle.jeepney?.assignedRouteId, user?.assignedRouteId]);

  // Initialize Map using the same OpenStreetMap tiles as passenger-facing
  useEffect(() => {
    if (!mapContainerRef.current) return;

    if (mapInstanceRef.current) {
      mapInstanceRef.current.remove();
      mapInstanceRef.current = null;
    }

    const map = L.map(mapContainerRef.current, {
      center: driverCoordinates,
      zoom: 15,
      zoomControl: false,
      attributionControl: true,
    });
    mapInstanceRef.current = map;

    // Use OpenStreetMap tiles (Identical to passenger-facing app)
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);

    // Listen for manual user dragging to pause auto-follow without aggressive timeouts
    map.on('dragstart', () => {
      setIsAutoFollow(false);
      if (autoFollowTimerRef.current) clearTimeout(autoFollowTimerRef.current);
    });
    map.on('zoomstart', () => {
      isZoomingRef.current = true;
    });
    map.on('zoomend', () => {
      isZoomingRef.current = false;
    });

    // Subsample waypoints every 3rd point so SVG segments are long enough to render clear, distinct dashed lines
    const rawCoords =
      ROUTE_NV_ROAD_PATH && ROUTE_NV_ROAD_PATH.length > 0
        ? (ROUTE_NV_ROAD_PATH as [number, number][])
        : (activeCorridor?.coords as [number, number][] || []);

    const corridorCoords: [number, number][] = [];
    if (rawCoords.length > 40) {
      for (let i = 0; i < rawCoords.length; i += 3) {
        corridorCoords.push(rawCoords[i]);
      }
      if (corridorCoords[corridorCoords.length - 1] !== rawCoords[rawCoords.length - 1]) {
        corridorCoords.push(rawCoords[rawCoords.length - 1]);
      }
    } else {
      corridorCoords.push(...rawCoords);
    }

    // Dynamic corridor route line is managed reactively starting directly from the vehicle

    // Invalidate size on mount & staggered intervals to prevent blank canvas
    map.invalidateSize();
    const t1 = setTimeout(() => map.invalidateSize(), 100);
    const t2 = setTimeout(() => map.invalidateSize(), 300);
    const t3 = setTimeout(() => map.invalidateSize(), 700);

    return () => {
      clearTimeout(t1); clearTimeout(t2); clearTimeout(t3);
      if (autoFollowTimerRef.current) clearTimeout(autoFollowTimerRef.current);
      if (mapInstanceRef.current) {
        mapInstanceRef.current.remove();
        mapInstanceRef.current = null;
      }
      driverMarkerRef.current = null;
      commuterMarkersRef.current.clear();
      otherVehiclesMarkersRef.current.clear();
      corridorLayerRef.current = null;
    };
  }, []);

  // Dynamic Route Visualization: ALWAYS starts directly from the vehicle in the map
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !driverCoordinates || driverCoordinates.length !== 2) return;

    const rawCoords =
      ROUTE_NV_ROAD_PATH && ROUTE_NV_ROAD_PATH.length > 0
        ? (ROUTE_NV_ROAD_PATH as [number, number][])
        : (activeCorridor?.coords as [number, number][] || []);

    if (rawCoords.length < 2) return;

    // Find nearest road waypoint index to driver's current position
    let nearestIdx = 0;
    let minDistSq = Infinity;
    for (let i = 0; i < rawCoords.length; i++) {
      const pt = rawCoords[i];
      const dLat = pt[0] - driverCoordinates[0];
      const dLng = pt[1] - driverCoordinates[1];
      const distSq = dLat * dLat + dLng * dLng;
      if (distSq < minDistSq) {
        minDistSq = distSq;
        nearestIdx = i;
      }
    }

    const nearestPt = rawCoords[nearestIdx];
    const distToRouteMeters = getDistanceMeters(
      driverCoordinates[0],
      driverCoordinates[1],
      nearestPt[0],
      nearestPt[1]
    );

    const tripDir = activeDriverTelemetry?.tripDirection || 'forward';
    let dynamicCoords: [number, number][];

    const renderPolyline = (coordsToRender: [number, number][]) => {
      // Subsample every 3rd point for smooth dashed road curves
      const sampled: [number, number][] = [];
      for (let i = 0; i < coordsToRender.length; i += 3) {
        sampled.push(coordsToRender[i]);
      }
      if (sampled[sampled.length - 1] !== coordsToRender[coordsToRender.length - 1]) {
        sampled.push(coordsToRender[coordsToRender.length - 1]);
      }

      if (!corridorLayerRef.current) {
        const polyline = L.polyline(sampled, {
          color: '#800020',
          weight: 4.5,
          opacity: 0.9,
          lineCap: 'round',
          lineJoin: 'round',
          dashArray: '10, 12',
        }).addTo(map);
        corridorLayerRef.current = polyline;
      } else {
        corridorLayerRef.current.setLatLngs(sampled);
      }
    };

    if (distToRouteMeters <= 400) {
      // Driver is on the corridor: slice forward from vehicle directly
      let dynamicCoords: [number, number][];
      if (tripDir === 'forward') {
        const aheadSlice = rawCoords.slice(nearestIdx + 1);
        dynamicCoords = [driverCoordinates, ...aheadSlice];
      } else {
        const returnSlice = rawCoords.slice(0, nearestIdx).reverse();
        dynamicCoords = [driverCoordinates, ...returnSlice];
      }
      renderPolyline(dynamicCoords);
    } else {
      // Driver is off-corridor (e.g. Quezon City, 12 km away)!
      // Seamlessly connect the vehicle along genuine Metro Manila street networks (OSRM)
      // to Route NV, then continue along the authentic franchised MAVANODA corridor!
      const targetEntry = tripDir === 'forward' ? rawCoords[0] : rawCoords[rawCoords.length - 1];
      const corridorRemainder = tripDir === 'forward' ? rawCoords : [...rawCoords].reverse();

      fetchRoadApproachRoute(driverCoordinates, targetEntry).then((approach) => {
        if (approach && approach.coords && approach.coords.length > 0) {
          const stitched = [...approach.coords, ...corridorRemainder];
          renderPolyline(stitched);
        } else {
          renderPolyline(corridorRemainder);
        }
      });
    }
  }, [driverCoordinates, activeDriverTelemetry?.tripDirection, activeCorridor]);

  // Continuous Auto-Recenter as vehicle moves throughout the map
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !isAutoFollow || isRecenteringRef.current || isZoomingRef.current) return;
    // Smooth gliding panTo without altering driver's zoom level
    map.panTo(driverCoordinates, {
      animate: true,
      duration: 0.85,
      easeLinearity: 0.2,
    });
  }, [driverCoordinates, isAutoFollow]);

  // Update Driver Marker on Live Location Change
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    const plate = activeDriverTelemetry?.plateNumber || bundle.jeepney?.plateNumber || user?.assignedPlate || 'NDL-8421';
    const occupiedSeats = activeDriverTelemetry?.occupiedSeats ?? bundle.telemetry?.occupiedSeats ?? 0;
    const totalSeats = activeDriverTelemetry?.totalSeats ?? bundle.telemetry?.totalSeats ?? bundle.jeepney?.totalSeats ?? 22;
    const isFull = totalSeats > 0 && occupiedSeats >= totalSeats;

    const driverIcon = L.divIcon({
      className: 'driver-live-marker',
      html: `
        <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-lg scale-110 transition-transform">
          <div class="px-2.5 py-0.5 mb-0.5 bg-white border-2 border-[#800020] rounded-full shadow-md flex items-center space-x-1.5 backdrop-blur-xs whitespace-nowrap">
            <span class="w-2 h-2 rounded-full ${isFull ? 'bg-red-500' : 'bg-[#800020] animate-pulse'}"></span>
            <span class="text-[10px] font-mono font-black text-[#800020] tracking-tight">${plate} (YOU)</span>
          </div>
          <div class="w-10 h-9 flex items-center justify-center">
            ${traditionalJeepIconSvg}
          </div>
        </div>
      `,
      iconSize: [70, 52],
      iconAnchor: [35, 48],
    });

    if (driverMarkerRef.current && map.hasLayer(driverMarkerRef.current)) {
      driverMarkerRef.current.setLatLng(driverCoordinates);
      driverMarkerRef.current.setIcon(driverIcon);
      if (!isInitialCenteredRef.current && activeDriverTelemetry && map) {
        map.setView(driverCoordinates, 15);
        isInitialCenteredRef.current = true;
      }
    } else {
      if (driverMarkerRef.current) {
        try { map.removeLayer(driverMarkerRef.current); } catch {}
      }
      const marker = L.marker(driverCoordinates, {
        icon: driverIcon,
        zIndexOffset: 2500, // Topmost z-index so jeep is always visible on top
      }).addTo(map);

      // Center map smoothly on the driver's vehicle once telemetry is received
      if (!isInitialCenteredRef.current && activeDriverTelemetry && map) {
        map.setView(driverCoordinates, 15);
        isInitialCenteredRef.current = true;
      }

      marker.bindPopup(`
        <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px;">
          <div style="font-weight: 800; color: #800020; font-size: 13px;">Your Vehicle &bull; ${plate}</div>
          <div style="font-size: 11px; color: #475569; margin-top: 2px;">
            Load: <strong>${occupiedSeats}/${totalSeats}</strong> seats (${isFull ? 'Full' : `${totalSeats - occupiedSeats} free`})
          </div>
          <div style="font-size: 10px; color: #059669; font-weight: 700; margin-top: 4px;">
            ΓùÅ IN SERVICE &bull; GPS ACTIVE
          </div>
        </div>
      `);
      driverMarkerRef.current = marker;
    }
  }, [driverCoordinates, activeDriverTelemetry, bundle.jeepney, bundle.telemetry, user?.assignedPlate]);

  // Synchronize Real Waiting Commuter Markers on Map
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    // Remove old markers that no longer exist
    commuterMarkersRef.current.forEach((marker, pingId) => {
      if (!waitingCommuters.some((p) => p.pingId === pingId)) {
        map.removeLayer(marker);
        commuterMarkersRef.current.delete(pingId);
      }
    });

    // Add or update markers for real waiting commuters
    waitingCommuters.forEach((commuter) => {
      const coord: [number, number] = [commuter.pickupCoords.lat, commuter.pickupCoords.lng];
      const distM = getDistanceMeters(
        driverCoordinates[0],
        driverCoordinates[1],
        coord[0],
        coord[1]
      );
      const distText = formatDistanceText(distM);
      const isSelected = selectedCommuterId === commuter.pingId;

      const commuterIcon = L.divIcon({
        className: 'custom-passenger-marker passenger-marker-flashing',
        html: `
          <div class="passenger-beacon-container">
            <!-- Multi-stage expanding radar ripple rings -->
            <div class="beacon-ripple ring-1"></div>
            <div class="beacon-ripple ring-2"></div>
            <div class="beacon-ripple ring-3"></div>
            
            <!-- Center flashing beacon pin with radio waves -->
            <div class="passenger-beacon-core">
              <svg class="w-4 h-4 text-white animate-pulse" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/>
                <path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/>
                <circle cx="12" cy="12" r="2" fill="white"/>
                <path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/>
                <path d="M19.1 4.9C23 8.8 23 15.2 19.1 19.1"/>
              </svg>
            </div>
          </div>
        `,
        iconSize: [120, 120],
        iconAnchor: [60, 60],
      });

      const existingCommuter = commuterMarkersRef.current.get(commuter.pingId);
      if (existingCommuter && map.hasLayer(existingCommuter)) {
        existingCommuter.setLatLng(coord);
        existingCommuter.setIcon(commuterIcon);
      } else {
        if (existingCommuter) {
          try { map.removeLayer(existingCommuter); } catch {}
        }
        const marker = L.marker(coord, { icon: commuterIcon, zIndexOffset: 500 }).addTo(map);
        marker.bindPopup(`
          <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px;">
            <div style="font-weight: 800; color: #800020; font-size: 13px;">Waiting Passenger</div>
            <div style="font-size: 11px; font-weight: 600; color: #1e293b; margin-top: 2px;">
              ${commuter.pickupStopName || 'Transit Corridor Point'}
            </div>
            ${commuter.destinationName ? `<div style="font-size: 10px; color: #64748b;">Heading to: ${commuter.destinationName}</div>` : ''}
            <div style="font-size: 10.5px; color: #0288D1; font-weight: 700; margin-top: 4px;">
              ${distText} &bull; ${formatRelativeTime(commuter.timestamp)}
            </div>
          </div>
        `);
        marker.on('click', () => {
          setSelectedCommuterId(commuter.pingId);
          setIsAutoFollow(false);
          if (autoFollowTimerRef.current) clearTimeout(autoFollowTimerRef.current);
          autoFollowTimerRef.current = setTimeout(() => {
            setIsAutoFollow(true);
          }, 15000);
        });
        commuterMarkersRef.current.set(commuter.pingId, marker);
      }
    });
  }, [waitingCommuters, driverCoordinates, selectedCommuterId]);

  // Synchronize other vehicles on the road from RTDB (same as passenger facing)
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    const myJeepneyId = bundle.jeepney?.id || '';

    otherVehiclesMarkersRef.current.forEach((marker) => {
      map.removeLayer(marker);
    });
    otherVehiclesMarkersRef.current.clear();

    liveTelemetries.forEach((tel) => {
      // Skip the driver's own vehicle! It is rendered by driverMarkerRef!
      if (tel.jeepneyId === targetJeepneyId || tel.plateNumber === targetPlate || tel.jeepneyId === 'JEEP-NCR-0482' || !tel.isOnline) return;
      if (!tel.currentCoord || tel.currentCoord.length !== 2) return;

      const isFull = (tel.occupiedSeats || 0) >= (tel.totalSeats || 22);
      const otherIcon = L.divIcon({
        className: 'custom-jeep-marker',
        html: `
          <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-md">
            <div class="px-2 py-0.5 mb-0.5 bg-white border border-[#800020]/25 rounded-full shadow-xs flex items-center space-x-1 backdrop-blur-xs whitespace-nowrap">
              <span class="w-1.5 h-1.5 rounded-full ${isFull ? 'bg-red-500' : 'bg-[#800020] animate-pulse'}"></span>
              <span class="text-[9.5px] font-mono font-bold text-slate-800">${tel.plateNumber || 'PUV'}</span>
            </div>
            <div class="w-8 h-7 flex items-center justify-center opacity-85">
              ${traditionalJeepIconSvg}
            </div>
          </div>
        `,
        iconSize: [60, 44],
        iconAnchor: [30, 40],
      });

      const marker = L.marker([tel.currentCoord[0], tel.currentCoord[1]], { icon: otherIcon }).addTo(map);
      marker.bindPopup(`
        <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px;">
          <div style="font-weight: 800; color: #800020; font-size: 13px;">${tel.plateNumber || 'Modern PUV'}</div>
          <div style="font-size: 11px; color: #475569;">Load: ${tel.occupiedSeats}/${tel.totalSeats} seats</div>
          <div style="font-size: 10px; color: #64748b; margin-top: 2px;">Speed: ${tel.speedKmh || 0} km/h</div>
        </div>
      `);
      otherVehiclesMarkersRef.current.set(tel.jeepneyId, marker);
    });
  }, [liveTelemetries, bundle.jeepney?.id, targetJeepneyId, targetPlate]);

  // Recenter Map on Driver's Vehicle & Re-engage continuous auto-follow
  const handleRecenter = () => {
    const map = mapInstanceRef.current;
    if (!map) return;

    isRecenteringRef.current = true;
    setIsAutoFollow(true);
    if (autoFollowTimerRef.current) clearTimeout(autoFollowTimerRef.current);

    setSelectedCommuterId(null);
    map.closePopup();
    map.stop();

    // Reliably recenter without clashing flight animations
    map.setView(driverCoordinates, 16, { animate: true });

    setTimeout(() => {
      isRecenteringRef.current = false;
    }, 600);
  };

  // Fit camera bounds to show both the Jeep and any waiting commuters
  const handleFitAll = () => {
    if (!mapInstanceRef.current) return;
    const points: [number, number][] = [driverCoordinates];
    waitingCommuters.forEach((c) => {
      if (c.pickupCoords?.lat && c.pickupCoords?.lng) {
        points.push([c.pickupCoords.lat, c.pickupCoords.lng]);
      }
    });
    if (points.length > 1) {
      const bounds = L.latLngBounds(points);
      mapInstanceRef.current.fitBounds(bounds, { padding: [60, 60], maxZoom: 16 });
    } else {
      handleRecenter();
    }
  };

  const handleZoomIn = () => {
    mapInstanceRef.current?.zoomIn();
  };

  const handleZoomOut = () => {
    mapInstanceRef.current?.zoomOut();
  };

  const handleFocusCommuter = (commuter: WaitingCommuterRecord) => {
    setSelectedCommuterId(commuter.pingId);
    // Explicitly pause auto-follow so the camera stays on the commuter location!
    setIsAutoFollow(false);
    if (autoFollowTimerRef.current) clearTimeout(autoFollowTimerRef.current);

    const map = mapInstanceRef.current;
    if (map && commuter.pickupCoords) {
      const lat = Number(commuter.pickupCoords.lat);
      const lng = Number(commuter.pickupCoords.lng);
      if (!isNaN(lat) && !isNaN(lng)) {
        map.stop();
        map.flyTo([lat, lng], 17, {
          duration: 0.9,
          easeLinearity: 0.25,
        });
        setTimeout(() => {
          const marker = commuterMarkersRef.current.get(commuter.pingId);
          if (marker) {
            marker.openPopup();
          }
        }, 950);
      }
    }

    // Automatically resume vehicle tracking after 15s of inactivity, or when clicking recenter
    autoFollowTimerRef.current = setTimeout(() => {
      setIsAutoFollow(true);
    }, 15000);
  };

  // Processed Waiting Commuters List with Real Computed Distance & Relative Time
  const processedCommuters = useMemo(() => {
    return waitingCommuters.map((c) => {
      const distM = getDistanceMeters(
        driverCoordinates[0],
        driverCoordinates[1],
        c.pickupCoords.lat,
        c.pickupCoords.lng
      );
      return {
        ...c,
        distanceM: distM,
        distanceText: formatDistanceText(distM),
        timeAgo: formatRelativeTime(c.timestamp),
      };
    }).sort((a, b) => a.distanceM - b.distanceM);
  }, [waitingCommuters, driverCoordinates]);

  const displayedCommuters = showAllPassengers
    ? processedCommuters
    : processedCommuters.slice(0, 3);

  const tripDir = activeDriverTelemetry?.tripDirection || 'forward';
  const isReturn = tripDir === 'return';
  const routeDisplayName = bundle.route?.name || activeDriverTelemetry?.routeName || 'Novaliches – Valenzuela via Gen. Luis (Route NV)';
  const routeOrigin = isReturn ? 'Novaliches' : (bundle.route?.origin ? bundle.route.origin.split(' ')[0] : 'Valenzuela');
  const routeDestination = isReturn ? 'Valenzuela' : (bundle.route?.destination ? bundle.route.destination.split(' ')[0] : 'Novaliches');

  return (
    <div className="relative w-full h-full flex flex-col bg-slate-100 overflow-hidden select-none">
      {/* 1. Top Floating Route Header & Dropdown */}
      <div className="absolute top-3 inset-x-3 z-[1100]">
        <div
          onClick={() => setShowRouteDropdown((prev) => !prev)}
          className="w-full bg-white/95 backdrop-blur-md rounded-2xl shadow-lg border border-slate-200/80 px-4 py-3 flex items-center justify-between cursor-pointer active:scale-[0.99] transition-transform"
        >
          <div className="flex items-center space-x-2.5 min-w-0">
            <div className="w-6 h-6 rounded-full bg-[#800020]/10 flex items-center justify-center shrink-0">
              <MapPin className="w-4 h-4 text-[#800020] fill-[#800020]" />
            </div>
            <div className="flex items-center space-x-1.5 truncate">
              <span className="font-bold text-slate-900 text-sm tracking-tight truncate">
                {routeOrigin}
              </span>
              <span className="text-slate-400 font-normal text-sm shrink-0">→</span>
              <span className="font-bold text-slate-900 text-sm tracking-tight truncate">
                {routeDestination}
              </span>
            </div>
          </div>
          <ChevronDown
            className={`w-4 h-4 text-slate-500 shrink-0 transition-transform duration-200 ${
              showRouteDropdown ? 'rotate-180' : ''
            }`}
          />
        </div>

        {/* Real Route & Telemetry Dropdown */}
        {showRouteDropdown && (
          <>
            {/* Click-away backdrop */}
            <div
              className="fixed inset-0 z-[-1]"
              onClick={() => setShowRouteDropdown(false)}
            />
            <div className="mt-2 bg-white rounded-2xl shadow-2xl border border-slate-200 p-3.5 space-y-2.5 animate-in fade-in slide-in-from-top-2 duration-150 relative z-10">
              <div className="flex justify-between items-center text-xs gap-3">
                <span className="text-slate-500 shrink-0">Corridor Name:</span>
                <span className="font-bold text-slate-800 text-right truncate">
                  {routeDisplayName}
                </span>
              </div>
              <div className="flex justify-between items-center text-xs gap-3">
                <span className="text-slate-500 shrink-0">Assigned Unit:</span>
                <span className="font-bold text-slate-800 font-mono">
                  {bundle.jeepney?.plateNumber || user?.assignedPlate || 'No Unit Connected'}
                </span>
              </div>
              <div className="flex justify-between items-center text-xs gap-3">
                <span className="text-slate-500 shrink-0">Driver:</span>
                <span className="font-bold text-slate-800 text-right truncate">
                  {user?.name || user?.email?.split('@')[0] || 'Authorized Driver'}
                </span>
              </div>
              <div className="flex justify-between items-center text-xs gap-3">
                <span className="text-slate-500 shrink-0">Cooperative:</span>
                <span className="font-bold text-slate-800 text-right truncate">
                  {user?.cooperative || bundle.jeepney?.cooperative || '—'}
                </span>
              </div>
              <div className="pt-2 border-t border-slate-100 flex items-center justify-between text-[11px] text-emerald-700 bg-emerald-50 px-2.5 py-1.5 rounded-xl font-medium">
                <span className="flex items-center space-x-1.5">
                  <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                  <span>Active Telemetry</span>
                </span>
                <span className="font-mono">
                  {activeDriverTelemetry?.speedKmh ? `${Math.round(activeDriverTelemetry.speedKmh)} km/h` : 'GPS Tracking'}
                </span>
              </div>
            </div>
          </>
        )}
      </div>

      {/* 2. Full Leaflet Map Viewport (Edge-to-edge container, cured from collapsing) */}
      <div ref={mapContainerRef} className="absolute inset-0 w-full h-full z-0" />

      {/* 3. Floating Right Map Controls (Positioned at mid-right to prevent any header overlap) */}
      <div className="absolute right-3.5 top-1/2 -translate-y-16 z-[500] flex flex-col space-y-2.5 pointer-events-auto">
        <button
          type="button"
          onClick={handleRecenter}
          className="w-10 h-10 bg-white/95 backdrop-blur-md rounded-2xl shadow-md border border-slate-200/80 flex items-center justify-center text-slate-700 hover:text-[#800020] hover:bg-slate-50 active:scale-95 transition-all cursor-pointer"
          title="Recenter on your vehicle"
          aria-label="Recenter GPS"
        >
          <Crosshair className="w-5 h-5" />
        </button>

        <div className="w-10 bg-white/95 backdrop-blur-md rounded-2xl shadow-md border border-slate-200/80 flex flex-col items-center overflow-hidden">
          <button
            type="button"
            onClick={handleZoomIn}
            className="w-full h-9 flex items-center justify-center text-slate-700 hover:text-slate-900 hover:bg-slate-50 active:bg-slate-100 transition-colors cursor-pointer"
            title="Zoom in"
            aria-label="Zoom in"
          >
            <Plus className="w-4 h-4 stroke-[2.5]" />
          </button>
          <div className="w-6 h-[1px] bg-slate-200" />
          <button
            type="button"
            onClick={handleZoomOut}
            className="w-full h-9 flex items-center justify-center text-slate-700 hover:text-slate-900 hover:bg-slate-50 active:bg-slate-100 transition-colors cursor-pointer"
            title="Zoom out"
            aria-label="Zoom out"
          >
            <Minus className="w-4 h-4 stroke-[2.5]" />
          </button>
        </div>
      </div>

      {/* 4. Bottom Sheet Drawer: Real Waiting Passengers from Database (Minimizable) */}
      <div
        className={`absolute bottom-0 inset-x-0 z-[1000] bg-white rounded-t-3xl shadow-[0_-8px_25px_-5px_rgba(0,0,0,0.12)] border-t border-slate-100 px-4 pt-2 transition-all duration-300 ease-in-out ${
          isDrawerMinimized ? 'pb-3' : 'pb-2'
        }`}
      >
        {/* Clickable Drag Handle / Bar to toggle minimize */}
        <button
          type="button"
          onClick={() => setIsDrawerMinimized((prev) => !prev)}
          className="w-full flex justify-center py-1 cursor-pointer group"
          title={isDrawerMinimized ? 'Expand waiting passengers drawer' : 'Minimize drawer'}
          aria-label={isDrawerMinimized ? 'Expand waiting passengers drawer' : 'Minimize drawer'}
        >
          <div className="w-12 h-1 bg-slate-300 group-hover:bg-slate-400 rounded-full transition-colors" />
        </button>

        {/* Drawer Header Row */}
        <div className="flex items-center justify-between mt-0.5 mb-2">
          <div
            onClick={() => setIsDrawerMinimized((prev) => !prev)}
            className="flex items-center space-x-2 cursor-pointer select-none group"
          >
            <Radio className="w-4.5 h-4.5 text-[#800020] animate-pulse" />
            <h2 className="text-sm font-bold text-slate-900 tracking-tight group-hover:text-[#800020] transition-colors">
              Waiting Passengers Near You
            </h2>
            <span className="text-xs font-bold text-slate-400 group-hover:text-slate-600">
              ({processedCommuters.length})
            </span>
          </div>

          <div className="flex items-center space-x-2">
            {!isDrawerMinimized && processedCommuters.length > 0 && (
              <button
                type="button"
                onClick={() => setShowAllPassengers((prev) => !prev)}
                className="text-xs font-bold text-[#800020] hover:underline cursor-pointer mr-1"
              >
                {showAllPassengers ? 'Collapse' : `View All (${processedCommuters.length})`}
              </button>
            )}

            {/* Minimize / Expand Toggle Chevron Button */}
            <button
              type="button"
              onClick={() => setIsDrawerMinimized((prev) => !prev)}
              className="p-1 rounded-full text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors cursor-pointer"
              title={isDrawerMinimized ? 'Expand drawer' : 'Minimize drawer'}
              aria-label={isDrawerMinimized ? 'Expand drawer' : 'Minimize drawer'}
            >
              {isDrawerMinimized ? (
                <ChevronUp className="w-4.5 h-4.5" />
              ) : (
                <ChevronDown className="w-4.5 h-4.5" />
              )}
            </button>
          </div>
        </div>

        {/* Drawer Body (Collapsible) */}
        {!isDrawerMinimized && (
          <div className="animate-in fade-in duration-200">
            {processedCommuters.length === 0 ? (
              <div className="py-5 flex flex-col items-center justify-center text-center space-y-1.5">
                <div className="w-10 h-10 rounded-full bg-slate-100 flex items-center justify-center text-slate-400">
                  <Users className="w-5 h-5" />
                </div>
                <p className="text-xs font-bold text-slate-700">No Waiting Commuters Signaling</p>
                <p className="text-[11px] text-slate-400 max-w-[240px]">
                  Passenger pickup pings submitted by commuters on this corridor will stream here in real time.
                </p>
              </div>
            ) : (
              <div className="space-y-2 max-h-[160px] overflow-y-auto no-scrollbar pb-1">
                {displayedCommuters.map((commuter) => (
                  <div
                    key={commuter.pingId}
                    onClick={() => handleFocusCommuter(commuter)}
                    className={`border rounded-2xl p-2.5 flex items-center justify-between cursor-pointer transition-all ${
                      selectedCommuterId === commuter.pingId
                        ? 'bg-red-50/70 border-red-200'
                        : 'bg-slate-50 hover:bg-slate-100/80 border-slate-100 active:scale-[0.99]'
                    }`}
                  >
                    <div className="flex items-center space-x-3 min-w-0">
                      <div className="w-9 h-9 rounded-full bg-gradient-to-br from-[#e11d48] to-[#800020] border-2 border-white shadow-md shadow-rose-900/30 flex items-center justify-center text-white shrink-0 relative">
                        <Radio className="w-4.5 h-4.5 text-white animate-pulse" />
                        <span className="absolute -top-0.5 -right-0.5 w-2.5 h-2.5 rounded-full bg-emerald-400 border border-white animate-ping" />
                      </div>
                      <div className="min-w-0">
                        <h3 className="text-xs font-bold text-slate-900 truncate">
                          {commuter.pickupStopName || 'Transit Corridor Stop'}
                        </h3>
                        <p className="text-[11px] text-slate-500 font-medium truncate">
                          {commuter.distanceText}
                        </p>
                      </div>
                    </div>

                    <div className="flex items-center space-x-2 shrink-0">
                      <span className="text-[11px] text-slate-400 font-medium">
                        {commuter.timeAgo}
                      </span>
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          handleFocusCommuter(commuter);
                        }}
                        className="w-7 h-7 rounded-full bg-red-50 hover:bg-red-100 text-[#800020] flex items-center justify-center transition-colors cursor-pointer"
                        title="Focus pickup location"
                      >
                        <Navigation className="w-3.5 h-3.5 fill-[#800020] rotate-45" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
