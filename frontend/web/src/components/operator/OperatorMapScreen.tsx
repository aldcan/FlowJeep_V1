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
  CheckCircle2,
  Radio,
  Clock,
  Sparkles,
  Search,
} from 'lucide-react';
import {
  subscribeJeepneys,
  subscribeLiveTelemetry,
  subscribeWaitingCommuters,
  getAllRoutes,
} from '../../services/databaseService';
import { JeepneyRecord, LiveTelemetryRecord, RouteRecord, WaitingCommuterRecord } from '../../types/database';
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

interface OperatorMapScreenProps {
  initialJeepneyId?: string | null;
  initialRouteId?: string | null;
  onSelectJeepney?: (jeepneyId: string) => void;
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

function formatRelativeTime(timestamp: number): string {
  const diffSec = Math.floor((Date.now() - timestamp) / 1000);
  if (diffSec < 45) return 'Just now';
  const diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return `${diffMin}m ago`;
  const diffHour = Math.floor(diffMin / 60);
  if (diffHour < 24) return `${diffHour}h ago`;
  const diffDay = Math.floor(diffHour / 24);
  return `${diffDay}d ago`;
}

function formatExactDateTime(timestamp: number): string {
  return new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) +
    ' (' + new Date(timestamp).toLocaleDateString([], { month: 'short', day: 'numeric' }) + ')';
}

export const OperatorMapScreen: React.FC<OperatorMapScreenProps> = ({
  initialJeepneyId,
  initialRouteId,
  onSelectJeepney,
}) => {
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const jeepMarkersRef = useRef<Map<string, L.Marker>>(new Map());
  const commuterMarkersRef = useRef<Map<string, L.Marker>>(new Map());
  const corridorLayerRef = useRef<L.Polyline | null>(null);

  // Real-time Database State
  const [jeepneys, setJeepneys] = useState<JeepneyRecord[]>([]);
  const [telemetries, setTelemetries] = useState<Record<string, LiveTelemetryRecord>>({});
  const [routes, setRoutes] = useState<RouteRecord[]>([]);
  const [waitingCommuters, setWaitingCommuters] = useState<WaitingCommuterRecord[]>([]);

  // Selected Jeepney / Active Corridor State
  const [selectedJeepneyId, setSelectedJeepneyId] = useState<string | null>(initialJeepneyId || 'JEEP-NCR-0482');
  const [selectedRouteId, setSelectedRouteId] = useState<string>(initialRouteId || 'route-novaliches-valenzuela');

  // Interactive UI State
  const [isDrawerMinimized, setIsDrawerMinimized] = useState(false);
  const [showVehiclePicker, setShowVehiclePicker] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const [now, setNow] = useState<number>(Date.now());

  // 10s ticker to evaluate freshness and relative timestamps
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 10000);
    return () => clearInterval(timer);
  }, []);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => {
      setToastMessage(null);
    }, 2800);
  };

  // 1. Subscribe to RTDB for Jeepneys, Telemetries, Routes, and Commuters
  useEffect(() => {
    const unsubJeeps = subscribeJeepneys((list) => {
      setJeepneys(list || []);
      if (!selectedJeepneyId && list && list.length > 0) {
        // Default to first active vehicle or first vehicle
        const activeOne = list.find((j) => j.status === 'IN_SERVICE') || list[0];
        setSelectedJeepneyId(activeOne.id);
        if (activeOne.assignedRouteId) {
          setSelectedRouteId(activeOne.assignedRouteId);
        }
      }
    });

    const unsubTel = subscribeLiveTelemetry((records) => {
      const map: Record<string, LiveTelemetryRecord> = {};
      (records || []).forEach((r) => {
        if (r.jeepneyId) map[r.jeepneyId] = r;
      });
      setTelemetries(map);
    });

    const unsubCommuters = subscribeWaitingCommuters((commuters) => {
      setWaitingCommuters(commuters || []);
    });

    getAllRoutes().then((r) => setRoutes(r || [])).catch(() => {});

    return () => {
      unsubJeeps();
      unsubTel();
      unsubCommuters();
    };
  }, []);

  // Update selection if prop changes
  useEffect(() => {
    if (initialJeepneyId) {
      setSelectedJeepneyId(initialJeepneyId);
      const matched = jeepneys.find((j) => j.id === initialJeepneyId);
      if (matched?.assignedRouteId) setSelectedRouteId(matched.assignedRouteId);
    }
  }, [initialJeepneyId]);

  // Selected Jeepney and Route records
  const currentJeepney = useMemo(() => {
    return jeepneys.find((j) => j.id === selectedJeepneyId) || null;
  }, [jeepneys, selectedJeepneyId]);

  const currentTelemetry = useMemo(() => {
    if (!selectedJeepneyId) return null;
    return telemetries[selectedJeepneyId] || null;
  }, [telemetries, selectedJeepneyId]);

  const currentRoute = useMemo(() => {
    const routeIdToUse = currentJeepney?.assignedRouteId || selectedRouteId;
    return routes.find((r) => r.id === routeIdToUse) || null;
  }, [routes, currentJeepney, selectedRouteId]);

  // Find OSM corridor geometry matching the active route
  const activeCorridor = useMemo(() => {
    const routeId = currentRoute?.id || selectedRouteId || 'route-1';
    let match = PRIMARY_JEEPNEY_CORRIDORS.find((c) => c.id === routeId);
    if (!match) {
      match = PRIMARY_JEEPNEY_CORRIDORS.find((c) =>
        c.name.toLowerCase().includes('baclaran') || c.id === 'corridor-taft-edsa-1'
      );
    }
    return match || PRIMARY_JEEPNEY_CORRIDORS[0];
  }, [currentRoute, selectedRouteId]);

  // Current coordinates for the selected jeepney
  const selectedCoordinates = useMemo<[number, number]>(() => {
    if (currentTelemetry?.currentCoord && currentTelemetry.currentCoord.length === 2) {
      return [currentTelemetry.currentCoord[0], currentTelemetry.currentCoord[1]];
    }
    if (activeCorridor?.coords && activeCorridor.coords.length > 0) {
      return activeCorridor.coords[Math.floor(activeCorridor.coords.length / 2)];
    }
    return [14.5542, 120.9972]; // Gil Puyat Buendia fallback
  }, [currentTelemetry, activeCorridor]);

  // Initialize Leaflet Map Instance
  useEffect(() => {
    if (!mapContainerRef.current) return;
    if (mapInstanceRef.current) return;

    const initialCenter: [number, number] = [14.699481, 120.978866]; // Route NV corridor

    const map = L.map(mapContainerRef.current, {
      center: initialCenter,
      zoom: 15,
      zoomControl: false,
      attributionControl: true,
    });
    mapInstanceRef.current = map;

    // OpenStreetMap tiles (same as passenger and driver app)
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);

    const timer = setTimeout(() => {
      map.invalidateSize();
    }, 200);

    return () => {
      clearTimeout(timer);
      if (mapInstanceRef.current) {
        mapInstanceRef.current.remove();
        mapInstanceRef.current = null;
      }
      jeepMarkersRef.current.clear();
      commuterMarkersRef.current.clear();
      corridorLayerRef.current = null;
    };
  }, []);

  // Smooth Auto-Follow Tracked Vehicle (in lockstep with live telemetry)
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !selectedJeepneyId) return;
    const tel = telemetries[selectedJeepneyId];
    if (
      tel?.currentCoord &&
      Array.isArray(tel.currentCoord) &&
      tel.currentCoord.length === 2 &&
      typeof tel.currentCoord[0] === 'number' &&
      !isNaN(tel.currentCoord[0]) &&
      typeof tel.currentCoord[1] === 'number' &&
      !isNaN(tel.currentCoord[1])
    ) {
      map.panTo([tel.currentCoord[0], tel.currentCoord[1]], {
        animate: true,
        duration: 0.85,
        easeLinearity: 0.2,
      });
    }
  }, [telemetries, selectedJeepneyId]);

  // Dynamic Route Corridor Polyline: ALWAYS starts directly from the vehicle in the map
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !selectedCoordinates || selectedCoordinates.length !== 2) return;

    const rawCoords =
      ROUTE_NV_ROAD_PATH && ROUTE_NV_ROAD_PATH.length > 0
        ? (ROUTE_NV_ROAD_PATH as [number, number][])
        : (activeCorridor?.coords as [number, number][] || []);

    if (rawCoords.length < 2) return;

    const vCoord = selectedCoordinates;
    let nearestIdx = 0;
    let minDistSq = Infinity;
    for (let i = 0; i < rawCoords.length; i++) {
      const pt = rawCoords[i];
      const dLat = pt[0] - vCoord[0];
      const dLng = pt[1] - vCoord[1];
      const distSq = dLat * dLat + dLng * dLng;
      if (distSq < minDistSq) {
        minDistSq = distSq;
        nearestIdx = i;
      }
    }

    const nearestPt = rawCoords[nearestIdx];
    const dLatM = (nearestPt[0] - vCoord[0]) * 111320;
    const dLngM = (nearestPt[1] - vCoord[1]) * 111320 * Math.cos((vCoord[0] * Math.PI) / 180);
    const distToRouteMeters = Math.sqrt(dLatM * dLatM + dLngM * dLngM);

    const tripDir = currentTelemetry?.tripDirection || 'forward';
    let dynamicCoords: [number, number][];

    const renderPolyline = (coordsToRender: [number, number][]) => {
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
      let dynamicCoords: [number, number][];
      if (tripDir === 'forward') {
        const aheadSlice = rawCoords.slice(nearestIdx + 1);
        dynamicCoords = [vCoord, ...aheadSlice];
      } else {
        const returnSlice = rawCoords.slice(0, nearestIdx).reverse();
        dynamicCoords = [vCoord, ...returnSlice];
      }
      renderPolyline(dynamicCoords);
    } else {
      // Vehicle is off-corridor (e.g. Quezon City, 12 km away)
      // Connect along real street networks (OSRM) to Route NV, then continue along corridor!
      const targetEntry = tripDir === 'forward' ? rawCoords[0] : rawCoords[rawCoords.length - 1];
      const corridorRemainder = tripDir === 'forward' ? rawCoords : [...rawCoords].reverse();

      fetchRoadApproachRoute(vCoord, targetEntry).then((approach) => {
        if (approach && approach.coords && approach.coords.length > 0) {
          const stitched = [...approach.coords, ...corridorRemainder];
          renderPolyline(stitched);
        } else {
          renderPolyline(corridorRemainder);
        }
      });
    }
  }, [selectedCoordinates, currentTelemetry?.tripDirection, activeCorridor]);

  // Synchronize All Fleet Jeepney Markers
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    // Clear old markers that no longer exist
    jeepMarkersRef.current.forEach((marker, jId) => {
      if (!jeepneys.some((j) => j.id === jId)) {
        map.removeLayer(marker);
        jeepMarkersRef.current.delete(jId);
      }
    });

    jeepneys.forEach((jp) => {
      const tel = telemetries[jp.id];
      const isSelected = jp.id === selectedJeepneyId;
      const isLiveOnline = Boolean(
        jp.status !== 'MAINTENANCE' &&
        tel &&
        tel.isOnline !== false &&
        (now - (tel.lastUpdate || 0)) < 60000
      );

      // Coordinate resolution: Last Known Location if offline, live coordinates if online
      let coord: [number, number];
      const hasRecordedCoord = Boolean(tel?.currentCoord && tel.currentCoord.length === 2);
      if (hasRecordedCoord) {
        coord = [tel!.currentCoord[0], tel!.currentCoord[1]];
      } else {
        coord = [14.693004, 120.966322];
      }

      const plate = jp.plateNumber || jp.id;
      const occupied = tel?.occupiedSeats ?? 0;
      const total = jp.totalSeats || 22;
      const isFull = total > 0 && occupied >= total;
      const lastUpdateTimestamp = tel?.lastUpdate || jp.updatedAt || jp.createdAt || 0;
      const lastSeenText = lastUpdateTimestamp > 0 ? formatRelativeTime(lastUpdateTimestamp) : 'Unknown';
      const exactTimeText = lastUpdateTimestamp > 0 ? formatExactDateTime(lastUpdateTimestamp) : 'N/A';

      // Custom Marker Icon: Exact authentic Philippine traditional jeepney matching Commuter and Driver
      let markerHtml: string;
      if (isLiveOnline) {
        markerHtml = isSelected
          ? `
            <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-lg scale-110 transition-transform">
              <div class="px-2.5 py-0.5 mb-0.5 bg-white border-2 border-[#800020] rounded-full shadow-md flex items-center space-x-1.5 backdrop-blur-xs whitespace-nowrap">
                <span class="w-2 h-2 rounded-full ${isFull ? 'bg-red-500' : 'bg-[#800020] animate-pulse'}"></span>
                <span class="text-[10px] font-mono font-black text-[#800020] tracking-tight">${plate}</span>
              </div>
              <div class="w-10 h-9 flex items-center justify-center">
                ${traditionalJeepIconSvg}
              </div>
            </div>
          `
          : `
            <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-md hover:scale-110 transition-transform">
              <div class="px-2 py-0.5 mb-0.5 bg-white border border-[#800020]/25 rounded-full shadow-xs flex items-center space-x-1.5 backdrop-blur-xs whitespace-nowrap">
                <span class="w-1.5 h-1.5 rounded-full ${isFull ? 'bg-red-500' : 'bg-[#800020] animate-pulse'}"></span>
                <span class="text-[9.5px] font-black text-slate-900 tracking-tight">${plate}</span>
              </div>
              <div class="w-9 h-8 flex items-center justify-center">
                ${traditionalJeepIconSvg}
              </div>
            </div>
          `;
      } else {
        // Operator Exclusive: Last Known Location Marker before going offline
        markerHtml = isSelected
          ? `
            <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-md scale-105 transition-transform opacity-80">
              <div class="px-2 py-0.5 mb-0.5 bg-slate-900/95 text-white backdrop-blur-xs rounded-full border border-amber-400/50 shadow-xs flex items-center space-x-1 whitespace-nowrap">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-400"></span>
                <span class="text-[8.5px] font-mono font-extrabold text-amber-200 tracking-tight">${plate}</span>
                <span class="text-[7.5px] font-sans text-slate-300 font-semibold">• ${lastSeenText}</span>
              </div>
              <div class="w-9 h-8 flex items-center justify-center opacity-70">
                ${traditionalJeepIconSvg}
              </div>
            </div>
          `
          : `
            <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-xs opacity-65 hover:opacity-90 transition-all">
              <div class="px-1.5 py-0.5 mb-0.5 bg-slate-800/90 text-white rounded-full border border-slate-600 shadow-2xs flex items-center space-x-1 whitespace-nowrap">
                <span class="w-1 h-1 rounded-full bg-amber-400/80"></span>
                <span class="text-[7.5px] font-mono font-bold text-slate-200">${plate}</span>
                <span class="text-[7px] text-slate-400 font-medium">OFFLINE</span>
              </div>
              <div class="w-8 h-7 flex items-center justify-center opacity-60">
                ${traditionalJeepIconSvg}
              </div>
            </div>
          `;
      }

      const icon = L.divIcon({
        className: 'operator-jeep-marker',
        html: markerHtml,
        iconSize: isSelected ? [70, 52] : [60, 48],
        iconAnchor: isSelected ? [35, 48] : [30, 46],
      });


      const existingJeep = jeepMarkersRef.current.get(jp.id);
      if (existingJeep && map.hasLayer(existingJeep)) {
        existingJeep.setLatLng(coord);
        if ((existingJeep as any)._currentHtml !== markerHtml) {
          existingJeep.setIcon(icon);
          (existingJeep as any)._currentHtml = markerHtml;
        }
        existingJeep.setZIndexOffset(isSelected ? 1000 : isLiveOnline ? 500 : 300);
      } else {
        if (existingJeep) {
          try { map.removeLayer(existingJeep); } catch {}
        }
        const marker = L.marker(coord, {
          icon,
          zIndexOffset: isSelected ? 1000 : isLiveOnline ? 500 : 300,
        }).addTo(map);
        (marker as any)._currentHtml = markerHtml;

        marker.on('click', () => {
          setSelectedJeepneyId(jp.id);
          if (jp.assignedRouteId) setSelectedRouteId(jp.assignedRouteId);
          onSelectJeepney?.(jp.id);
          showToast(isLiveOnline ? `Focused on ${plate}` : `Last known location for ${plate}`);
        });

        const popupContent = isLiveOnline
          ? `
            <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px; min-width: 170px;">
              <div style="display: flex; align-items: center; justify-content: space-between;">
                <div style="font-weight: 800; color: #800020; font-size: 13px;">${plate}</div>
                <span style="font-size: 9px; font-weight: 800; background: #DCFCE7; color: #166534; padding: 1px 6px; border-radius: 9999px;">LIVE</span>
              </div>
              <div style="font-size: 11px; color: #475569; margin-top: 4px;">
                Driver: <strong>${jp.currentDriverName || 'No Driver'}</strong>
              </div>
              <div style="font-size: 11px; color: #475569;">
                Load: <strong>${occupied}/${total}</strong> pax (${isFull ? 'Full' : `${total - occupied} available`})
              </div>
              <div style="font-size: 11px; color: #475569;">
                Speed: <strong>${tel?.speedKmh ? `${Math.round(tel.speedKmh)} km/h` : '0 km/h'}</strong>
              </div>
              <div style="font-size: 9.5px; color: #800020; font-weight: 700; margin-top: 4px; border-top: 1px solid #F1F5F9; padding-top: 3px;">
                ● Live telemetry streaming
              </div>
            </div>
          `
          : `
            <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px; min-width: 180px;">
              <div style="display: flex; align-items: center; justify-content: space-between;">
                <div style="font-weight: 800; color: #1E293B; font-size: 13px;">${plate}</div>
                <span style="font-size: 9px; font-weight: 800; background: #FEF3C7; color: #92400E; padding: 1px 6px; border-radius: 9999px; border: 1px solid #FCD34D;">OFFLINE</span>
              </div>
              <div style="font-size: 10px; font-weight: 700; color: #B45309; margin-top: 4px;">
                ≡ƒôì Last Known Location before going offline
              </div>
              <div style="font-size: 11px; color: #475569; margin-top: 3px;">
                Last seen: <strong>${lastSeenText}</strong>
              </div>
              <div style="font-size: 10px; color: #64748B;">
                Time: ${exactTimeText}
              </div>
              <div style="font-size: 10px; font-family: monospace; color: #475569; margin-top: 2px;">
                GPS: ${coord[0].toFixed(5)}, ${coord[1].toFixed(5)}
              </div>
              <div style="font-size: 11px; color: #475569; margin-top: 3px;">
                Last recorded load: <strong>${occupied}/${total}</strong> pax
              </div>
              <div style="font-size: 9.5px; color: #64748B; font-weight: 600; margin-top: 4px; border-top: 1px solid #F1F5F9; padding-top: 3px;">
                ≡ƒöÆ Operator privileged view
              </div>
            </div>
          `;

        marker.bindPopup(popupContent);
        jeepMarkersRef.current.set(jp.id, marker);
      }
    });
  }, [jeepneys, telemetries, selectedJeepneyId, activeCorridor, now]);

  // Synchronize Waiting Passenger Commuters on Corridor
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    commuterMarkersRef.current.forEach((marker, pingId) => {
      if (!waitingCommuters.some((p) => p.pingId === pingId)) {
        map.removeLayer(marker);
        commuterMarkersRef.current.delete(pingId);
      }
    });

    waitingCommuters.forEach((commuter) => {
      const coord: [number, number] = [commuter.pickupCoords.lat, commuter.pickupCoords.lng];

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

      if (commuterMarkersRef.current.has(commuter.pingId)) {
        const marker = commuterMarkersRef.current.get(commuter.pingId)!;
        marker.setLatLng(coord);
      } else {
        const marker = L.marker(coord, { icon: commuterIcon, zIndexOffset: 200 }).addTo(map);
        marker.bindPopup(`
          <div style="font-family: -apple-system, BlinkMacSystemFont, sans-serif; padding: 4px;">
            <div style="font-weight: 800; color: #800020; font-size: 12px;">Waiting Commuter</div>
            <div style="font-size: 11px; font-weight: 600; color: #1e293b; margin-top: 2px;">
              ${commuter.pickupStopName || 'Corridor Pickup Point'}
            </div>
            ${commuter.destinationName ? `<div style="font-size: 10px; color: #64748b;">Heading to: ${commuter.destinationName}</div>` : ''}
            <div style="font-size: 10px; color: #0288D1; font-weight: 700; margin-top: 3px;">
              ${formatRelativeTime(commuter.timestamp)}
            </div>
          </div>
        `);
        commuterMarkersRef.current.set(commuter.pingId, marker);
      }
    });
  }, [waitingCommuters]);

  // Recenter Map on the Selected Vehicle
  const handleRecenter = () => {
    if (!mapInstanceRef.current) return;
    mapInstanceRef.current.flyTo(selectedCoordinates, 16, {
      duration: 1.0,
      easeLinearity: 0.25,
    });
    showToast(`Centered on ${currentJeepney?.plateNumber || 'vehicle'}`);
  };

  const handleZoomIn = () => {
    mapInstanceRef.current?.zoomIn();
  };

  const handleZoomOut = () => {
    mapInstanceRef.current?.zoomOut();
  };

  const routeDisplayName = currentRoute
    ? `${currentRoute.routeCode ? `${currentRoute.routeCode}: ` : ''}${currentRoute.name}`
    : activeCorridor.name;

  return (
    <div className="w-full h-full relative overflow-hidden select-none font-sans bg-slate-100">
      {/* 1. Floating Top Vehicle & Route Selector Card (Identical Driver Top Style) */}
      <div className="absolute top-4 inset-x-4 z-[500] pointer-events-auto">
        <div
          onClick={() => setShowVehiclePicker((prev) => !prev)}
          className="bg-white/95 backdrop-blur-md rounded-2xl p-3 px-4 shadow-lg border border-slate-200/90 flex items-center justify-between cursor-pointer hover:border-[#800020]/30 transition-all select-none"
        >
          <div className="flex items-center space-x-3 min-w-0">
            {/* Pulsing Maroon Radar Icon */}
            <div className="relative w-8 h-8 rounded-full bg-red-50 flex items-center justify-center shrink-0">
              <span className="w-2.5 h-2.5 rounded-full bg-[#800020] animate-pulse" />
              <div className="absolute inset-0 rounded-full border-2 border-[#800020]/30 animate-ping pointer-events-none" />
            </div>

            <div className="min-w-0">
              <div className="flex items-center space-x-1.5">
                <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">
                  Tracking Vehicle
                </span>
                <span className="w-1 h-1 rounded-full bg-slate-300" />
                <span className="text-[10px] font-mono font-bold text-slate-500">
                  {currentJeepney?.id || 'PUV'}
                </span>
              </div>
              <h1 className="text-xs sm:text-sm font-extrabold text-slate-900 truncate">
                {currentJeepney?.plateNumber || 'Select Fleet Vehicle'}
              </h1>
            </div>
          </div>

          <div className="flex items-center space-x-1.5">
            <ChevronDown
              className={`w-4 h-4 text-slate-500 shrink-0 transition-transform duration-200 ${
                showVehiclePicker ? 'rotate-180' : ''
              }`}
            />
          </div>
        </div>

        {/* Vehicle Picker Dropdown */}
        {showVehiclePicker && (
          <>
            <div
              className="fixed inset-0 z-[-1]"
              onClick={() => setShowVehiclePicker(false)}
            />
            <div className="mt-2 bg-white rounded-2xl shadow-2xl border border-slate-200 p-3 space-y-2 animate-in fade-in slide-in-from-top-2 duration-150 relative z-10 max-h-64 overflow-y-auto no-scrollbar">
              <div className="text-[10.5px] font-bold text-slate-400 uppercase tracking-wider px-1">
                Select Vehicle to Follow
              </div>
              {jeepneys.map((jp) => {
                const isSelected = jp.id === selectedJeepneyId;
                const tel = telemetries[jp.id];
                const isLive = Boolean(
                  jp.status === 'IN_SERVICE' &&
                  tel &&
                  tel.isOnline !== false &&
                  (now - (tel.lastUpdate || 0)) < 60000
                );
                const lastPing = tel?.lastUpdate || jp.updatedAt || 0;
                return (
                  <div
                    key={jp.id}
                    onClick={() => {
                      setSelectedJeepneyId(jp.id);
                      if (jp.assignedRouteId) setSelectedRouteId(jp.assignedRouteId);
                      setShowVehiclePicker(false);
                      onSelectJeepney?.(jp.id);
                      showToast(isLive ? `Following ${jp.plateNumber}` : `Last location: ${jp.plateNumber}`);

                      // Automatically navigate/fly map to the selected vehicle's position
                      if (mapInstanceRef.current) {
                        const targetCoord = (tel?.currentCoord && tel.currentCoord.length === 2)
                          ? tel.currentCoord
                          : activeCorridor?.coords && activeCorridor.coords.length > 0
                          ? activeCorridor.coords[
                              jp.id.split('').reduce((acc, char) => acc + char.charCodeAt(0), 0) %
                                activeCorridor.coords.length
                            ]
                          : [14.5542, 120.9972];

                        mapInstanceRef.current.flyTo([targetCoord[0], targetCoord[1]], 16, {
                          duration: 1.2,
                          easeLinearity: 0.25,
                        });
                      }
                    }}
                    className={`p-2.5 rounded-xl border flex items-center justify-between cursor-pointer transition ${
                      isSelected
                        ? 'bg-rose-50 border-[#800020]/30 text-[#800020]'
                        : 'bg-slate-50 hover:bg-slate-100 border-slate-100 text-slate-800'
                    }`}
                  >
                    <div>
                      <div className="flex items-center space-x-1.5">
                        <span className="font-mono font-bold text-xs">{jp.plateNumber}</span>
                        <span className="text-[10px] text-slate-400 font-mono">({jp.id})</span>
                      </div>
                      <p className="text-[10px] text-slate-500">
                        {jp.currentDriverName || 'No driver assigned'}
                      </p>
                    </div>

                    <div className="text-right">
                      {isLive ? (
                        <>
                          <span className="text-[10px] font-bold font-mono text-slate-700 block">
                            {tel?.occupiedSeats ?? 0}/{jp.totalSeats || 22} pax
                          </span>
                          <span className="inline-flex items-center space-x-1 text-[9px] font-bold text-[#800020]">
                            <span className="relative flex h-1.5 w-1.5 shrink-0">
                              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#800020] opacity-75" />
                              <span className="relative inline-flex rounded-full h-1.5 w-1.5 bg-[#800020]" />
                            </span>
                            <span>LIVE ON ROAD</span>
                          </span>
                        </>
                      ) : (
                        <>
                          <span className="text-[9.5px] font-mono text-slate-500 block">
                            {lastPing > 0 ? formatRelativeTime(lastPing) : 'Offline'}
                          </span>
                          <span className="inline-flex items-center space-x-1 text-[9px] font-bold text-slate-500">
                            <span className="w-1.5 h-1.5 rounded-full bg-slate-400 shrink-0" />
                            <span>LAST LOCATION</span>
                          </span>
                        </>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </>
        )}
      </div>

      {/* 2. Full Leaflet Map Viewport */}
      <div ref={mapContainerRef} className="w-full h-full z-0" />

      {/* 3. Floating Right Map Controls (Recenter, Zoom In, Zoom Out) */}
      <div className="absolute right-3.5 top-1/2 -translate-y-16 z-[500] flex flex-col space-y-2.5 pointer-events-auto">
        <button
          type="button"
          onClick={handleRecenter}
          className="w-10 h-10 bg-white/95 backdrop-blur-md rounded-2xl shadow-md border border-slate-200/80 flex items-center justify-center text-slate-700 hover:text-[#800020] hover:bg-slate-50 active:scale-95 transition-all cursor-pointer"
          title="Recenter on selected jeepney"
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

      {/* 4. Bottom Floating Telemetry & Route Sheet (Minimizable) */}
      <div
        className={`absolute bottom-0 inset-x-0 z-[500] bg-white rounded-t-3xl shadow-[0_-8px_25px_-5px_rgba(0,0,0,0.12)] border-t border-slate-100 px-4 pt-2 transition-all duration-300 ease-in-out ${
          isDrawerMinimized ? 'pb-3' : 'pb-4'
        }`}
      >
        {/* Drag Bar to toggle minimize */}
        <button
          type="button"
          onClick={() => setIsDrawerMinimized((prev) => !prev)}
          className="w-full flex justify-center py-1 cursor-pointer group"
          title={isDrawerMinimized ? 'Expand info drawer' : 'Minimize drawer'}
        >
          <div className="w-12 h-1 bg-slate-300 group-hover:bg-slate-400 rounded-full transition-colors" />
        </button>

        {/* Drawer Header Row */}
        <div className="flex items-center justify-between mt-0.5 mb-2">
          <div className="flex items-center space-x-2">
            <MapPin className="w-4 h-4 text-[#800020]" />
            <span className="text-xs font-extrabold text-slate-800 truncate">
              {routeDisplayName}
            </span>
          </div>

          <button
            type="button"
            onClick={() => setIsDrawerMinimized((prev) => !prev)}
            className="p-1 rounded-full text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors cursor-pointer"
          >
            {isDrawerMinimized ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
          </button>
        </div>

        {/* Drawer Body (Collapsible) */}
        {!isDrawerMinimized && (() => {
          const isSelectedLiveOnline = Boolean(
            currentJeepney?.status === 'IN_SERVICE' &&
            currentTelemetry &&
            currentTelemetry.isOnline !== false &&
            (now - (currentTelemetry.lastUpdate || 0)) < 60000
          );
          const lastPingTime = currentTelemetry?.lastUpdate || currentJeepney?.updatedAt || 0;

          return (
            <div className="animate-in fade-in duration-200 space-y-2.5">
              <div className="grid grid-cols-3 gap-2 bg-slate-50 p-2.5 rounded-2xl border border-slate-100 text-center">
                <div>
                  <span className="text-[10px] text-slate-400 block font-medium">Passenger Load</span>
                  <span className="text-xs font-black font-mono text-slate-800">
                    {currentTelemetry?.occupiedSeats ?? 0}/{currentJeepney?.totalSeats || 22}
                  </span>
                </div>
                <div>
                  <span className="text-[10px] text-slate-400 block font-medium">Live Speed</span>
                  <span className={`text-xs font-black font-mono ${isSelectedLiveOnline ? 'text-slate-800' : 'text-slate-500'}`}>
                    {isSelectedLiveOnline
                      ? `${Math.round(currentTelemetry?.speedKmh || 0)} km/h`
                      : '0 km/h'}
                  </span>
                </div>
                <div>
                  <span className="text-[10px] text-slate-400 block font-medium">Driver</span>
                  <span className="text-xs font-bold text-slate-800 truncate block">
                    {currentJeepney?.currentDriverName || 'Unassigned'}
                  </span>
                </div>
              </div>

              {/* Waiting commuters & status row - clean single-line mobile layout */}
              <div className="flex items-center justify-between px-1 text-[11px] text-slate-500 min-w-0">
                <div className="flex items-center space-x-1.5 min-w-0 truncate">
                  <Users className="w-3.5 h-3.5 text-[#800020] shrink-0" />
                  <span className="truncate">
                    <strong>{waitingCommuters.length}</strong> waiting passenger{waitingCommuters.length === 1 ? '' : 's'} on route
                  </span>
                </div>

                {!isSelectedLiveOnline ? (
                  <span className="text-[10px] font-mono text-slate-400 shrink-0 ml-2 whitespace-nowrap">
                    Last seen: {lastPingTime > 0 ? formatRelativeTime(lastPingTime) : 'Offline'}
                  </span>
                ) : (
                  <span className="text-[10px] font-bold text-[#800020] shrink-0 ml-2 whitespace-nowrap flex items-center space-x-1">
                    <span className="w-1.5 h-1.5 rounded-full bg-[#800020] animate-pulse" />
                    <span>Live</span>
                  </span>
                )}
              </div>
            </div>
          );
        })()}
      </div>
    </div>
  );
};
