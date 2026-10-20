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
  const [selectedJeepneyId, setSelectedJeepneyId] = useState<string | null>(initialJeepneyId || null);
  const [selectedRouteId, setSelectedRouteId] = useState<string>(initialRouteId || 'route-1');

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

    const initialCenter: [number, number] = [14.56, 120.995];

    const map = L.map(mapContainerRef.current, {
      center: initialCenter,
      zoom: 14,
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
    };
  }, []);

  // Update Route Corridor Polyline (Maroon #800020)
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    if (corridorLayerRef.current) {
      map.removeLayer(corridorLayerRef.current);
      corridorLayerRef.current = null;
    }

    if (activeCorridor?.coords && activeCorridor.coords.length > 0) {
      const polyline = L.polyline(activeCorridor.coords, {
        color: '#800020',
        weight: 5,
        opacity: 0.9,
        lineJoin: 'round',
        lineCap: 'round',
      }).addTo(map);
      corridorLayerRef.current = polyline;
    }
  }, [activeCorridor]);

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
        jp.status === 'IN_SERVICE' &&
        tel &&
        tel.isOnline !== false &&
        (now - (tel.lastUpdate || 0)) < 60000
      );

      // Coordinate resolution: Last Known Location if offline, live coordinates if online
      let coord: [number, number];
      const hasRecordedCoord = Boolean(tel?.currentCoord && tel.currentCoord.length === 2);
      if (hasRecordedCoord) {
        coord = [tel!.currentCoord[0], tel!.currentCoord[1]];
      } else if (activeCorridor?.coords && activeCorridor.coords.length > 0) {
        const hash = jp.id.split('').reduce((acc, char) => acc + char.charCodeAt(0), 0);
        const idx = hash % activeCorridor.coords.length;
        coord = activeCorridor.coords[idx];
      } else {
        coord = [14.5542, 120.9972];
      }

      const plate = jp.plateNumber || jp.id;
      const occupied = tel?.occupiedSeats ?? 0;
      const total = jp.totalSeats || 22;
      const isFull = total > 0 && occupied >= total;
      const lastUpdateTimestamp = tel?.lastUpdate || jp.updatedAt || jp.createdAt || 0;
      const lastSeenText = lastUpdateTimestamp > 0 ? formatRelativeTime(lastUpdateTimestamp) : 'Unknown';
      const exactTimeText = lastUpdateTimestamp > 0 ? formatExactDateTime(lastUpdateTimestamp) : 'N/A';

      // Modern E-Jeep Silhouette SVG in customizable color
      const eJeepSilhouetteSvg = (size: number, color: string) => `
        <svg viewBox="0 0 64 48" class="w-full h-full" fill="none" xmlns="http://www.w3.org/2000/svg">
          <!-- Main Chassis Body -->
          <path d="M6 34V24C6 22 7.5 20 9.5 19.5L14 18.5C15 16 17.5 14 20.5 14H50C53 14 55.5 16 56.5 18.5L59 23.5C60 25.5 60.5 27.5 60.5 30V34C60.5 35.5 59.5 36.5 58 36.5H54.5C54.5 33 51.5 30 48 30C44.5 30 41.5 33 41.5 36.5H23.5C23.5 33 20.5 30 17 30C13.5 30 10.5 33 10.5 36.5H8C6.8 36.5 6 35.5 6 34Z" fill="${color}" />
          <!-- Aerodynamic Cab Roof / Crown -->
          <path d="M19 14.5L22 11.5H48L51 14.5H19Z" fill="${color}" opacity="0.9" />
          <!-- Large Modern Transit Windows / Side Glass -->
          <path d="M21 16.5H29V24.5H16L19.5 17.5C20 16.8 20.5 16.5 21 16.5Z" fill="#FFFFFF" opacity="0.95" />
          <path d="M31.5 16.5H41V24.5H31.5V16.5Z" fill="#FFFFFF" opacity="0.95" />
          <path d="M43.5 16.5H51C52 16.5 52.8 17 53.3 17.8L56 24.5H43.5V16.5Z" fill="#FFFFFF" opacity="0.95" />
          <!-- Sleek LED Headlight Strip -->
          <rect x="58" y="27" width="2.5" height="4" rx="1.2" fill="${isLiveOnline ? '#FEF08A' : '#94A3B8'}" />
          <!-- Rear Tail Lamp -->
          <rect x="5.5" y="26" width="2" height="4" rx="1" fill="${isLiveOnline ? '#EF4444' : '#64748B'}" />
          <!-- Front Wheel Arch & Wheel -->
          <circle cx="48" cy="36.5" r="5.5" fill="#1E293B" />
          <circle cx="48" cy="36.5" r="2.8" fill="#CBD5E1" />
          <circle cx="48" cy="36.5" r="1.2" fill="${color}" />
          <!-- Rear Wheel Arch & Wheel -->
          <circle cx="17" cy="36.5" r="5.5" fill="#1E293B" />
          <circle cx="17" cy="36.5" r="2.8" fill="#CBD5E1" />
          <circle cx="17" cy="36.5" r="1.2" fill="${color}" />
        </svg>
      `;

      // Vehicle silhouette color: Maroon for live online, slate-gray for offline/standby
      const silhouetteColor = isLiveOnline ? '#800020' : '#475569';

      // Custom Marker Icon: Live Tracking vs. Operator-Only Last Known Location
      let markerHtml: string;
      if (isLiveOnline) {
        markerHtml = isSelected
          ? `
            <div class="relative w-16 h-13 flex flex-col items-center justify-center select-none cursor-pointer filter drop-shadow-md">
              <!-- Floating Maroon E-Jeep Silhouette -->
              <div class="w-12 h-9 flex items-center justify-center transition-transform hover:scale-110">
                ${eJeepSilhouetteSvg(42, silhouetteColor)}
              </div>
              <!-- Plate Badge Pill Below -->
              <div class="-mt-1 z-20 whitespace-nowrap bg-white/95 backdrop-blur-xs px-2 py-0.5 rounded-full border border-[#800020]/30 shadow-xs flex items-center space-x-1">
                <span class="w-1.5 h-1.5 rounded-full ${isFull ? 'bg-red-500' : 'bg-emerald-500 animate-pulse'}"></span>
                <span class="text-[9.5px] font-mono font-black text-[#800020]">${plate}</span>
              </div>
            </div>
          `
          : `
            <div class="relative w-12 h-10 flex flex-col items-center justify-center select-none cursor-pointer filter drop-shadow-sm opacity-95 hover:opacity-100 hover:scale-105 transition-all">
              <div class="w-9 h-7 flex items-center justify-center">
                ${eJeepSilhouetteSvg(32, silhouetteColor)}
              </div>
              <div class="-mt-1 z-20 whitespace-nowrap bg-white/90 backdrop-blur-xs px-1.5 py-0.2 rounded-full border border-slate-200 shadow-2xs flex items-center space-x-1">
                <span class="w-1 h-1 rounded-full bg-emerald-500 animate-pulse"></span>
                <span class="text-[8.5px] font-mono font-bold text-slate-700">${plate}</span>
              </div>
            </div>
          `;
      } else {
        // Operator Exclusive: Last Known Location Marker before going offline
        markerHtml = isSelected
          ? `
            <div class="relative w-20 h-14 flex flex-col items-center justify-center select-none cursor-pointer filter drop-shadow-md">
              <!-- Muted Silhouette -->
              <div class="w-11 h-8 opacity-75 flex items-center justify-center transition-transform hover:scale-105">
                ${eJeepSilhouetteSvg(38, silhouetteColor)}
              </div>
              <!-- Last Known Location Pill with Amber Accent -->
              <div class="-mt-1 z-20 whitespace-nowrap bg-slate-900/95 text-white backdrop-blur-xs px-2 py-0.5 rounded-full border border-amber-400/50 shadow-xs flex items-center space-x-1">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-400"></span>
                <span class="text-[8.5px] font-mono font-extrabold text-amber-200 tracking-tight">${plate}</span>
                <span class="text-[7.5px] font-sans text-slate-300 font-semibold">ΓÇó ${lastSeenText}</span>
              </div>
            </div>
          `
          : `
            <div class="relative w-16 h-11 flex flex-col items-center justify-center select-none cursor-pointer filter drop-shadow-xs opacity-75 hover:opacity-95 hover:scale-105 transition-all">
              <div class="w-9 h-7 flex items-center justify-center">
                ${eJeepSilhouetteSvg(30, silhouetteColor)}
              </div>
              <div class="-mt-0.5 z-20 whitespace-nowrap bg-slate-800/90 text-white px-1.5 py-0.2 rounded-full border border-slate-600 shadow-2xs flex items-center space-x-1">
                <span class="w-1 h-1 rounded-full bg-amber-400/80"></span>
                <span class="text-[7.5px] font-mono font-bold text-slate-200">${plate}</span>
                <span class="text-[7px] text-slate-400 font-medium">OFFLINE</span>
              </div>
            </div>
          `;
      }

      const icon = L.divIcon({
        className: 'operator-jeep-marker',
        html: markerHtml,
        iconSize: isSelected ? [80, 56] : [64, 44],
        iconAnchor: isSelected ? [40, 28] : [32, 22],
      });

      if (jeepMarkersRef.current.has(jp.id)) {
        const marker = jeepMarkersRef.current.get(jp.id)!;
        marker.setLatLng(coord);
        marker.setIcon(icon);
        marker.setZIndexOffset(isSelected ? 1000 : isLiveOnline ? 500 : 300);
      } else {
        const marker = L.marker(coord, {
          icon,
          zIndexOffset: isSelected ? 1000 : isLiveOnline ? 500 : 300,
        }).addTo(map);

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
              <div style="font-size: 9.5px; color: #059669; font-weight: 700; margin-top: 4px; border-top: 1px solid #F1F5F9; padding-top: 3px;">
                ΓùÅ Live telemetry streaming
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
        className: 'operator-commuter-marker',
        html: `
          <div class="relative w-10 h-10 flex items-center justify-center cursor-pointer select-none">
            <div class="w-8 h-8 rounded-full bg-[#800020] text-white flex items-center justify-center border-2 border-white shadow-lg">
              <svg class="w-4 h-4 fill-white" viewBox="0 0 24 24">
                <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>
              </svg>
            </div>
          </div>
        `,
        iconSize: [40, 40],
        iconAnchor: [20, 20],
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
                          <span className="inline-flex items-center space-x-1 text-[9px] font-bold text-emerald-700">
                            <span className="relative flex h-1.5 w-1.5 shrink-0">
                              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-500 opacity-75" />
                              <span className="relative inline-flex rounded-full h-1.5 w-1.5 bg-emerald-600" />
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
                  <span className="text-[10px] font-bold text-emerald-600 shrink-0 ml-2 whitespace-nowrap flex items-center space-x-1">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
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
