import React, { useState, useEffect, useRef, useCallback, useMemo } from 'react';
import {
  Menu,
  Crosshair,
  Plus,
  Minus,
  ChevronUp,
  ChevronDown,
  Home,
  Radio,
  ChevronRight,
  Map as MapIcon,
  User,
  MapPin,
  Loader2,
  X,
  Users,
  Clock,
  TrendingUp,
  Navigation,
  Bell,
} from 'lucide-react';
import L from 'leaflet';
import { ROUTE_NV_ROAD_PATH } from '../utils/routeNvPath';
import { fetchRoadApproachRoute } from '../utils/roadRoutingService';
import { NavigationDrawer } from './NavigationDrawer';
import { ForecastScreen } from './forecast/ForecastScreen';
import { WaitingScreen } from './waiting/WaitingScreen';
import { subscribeLiveTelemetry, submitWaitingPing, cancelWaitingPing } from '../services/databaseService';
import { LiveTelemetryRecord } from '../types/database';
import {
  filterVehiclesForJourney,
  projectToNearestCorridor,
  getClosestPointOnSegment,
  LOCAL_VECTOR_CORRIDORS,
  ModernJeepneyVehicle,
  MODERN_JEEPNEY_ROUTES,
} from '../utils/jeepneyCorridors';

// Export for any external consumers
export { projectToNearestCorridor, getClosestPointOnSegment, LOCAL_VECTOR_CORRIDORS };

// FlowJeep Live Jeepney Card Interface matching design
export interface DisplayJeepney {
  id: string;
  routeId: string;
  routeCode: string;
  isDarkBadge: boolean;
  routeName: string;
  plateNumber: string;
  occupiedSeats: number;
  totalSeats: number;
  etaMinutes: number;
  distanceText: string;
  coord: [number, number];
  headingDegrees: number;
  tripDirection?: 'forward' | 'return';
  boundTo?: string;
}

// FlowJeep Persisted Recent Location / Pin Model
export interface RecentLocation {
  id: string;
  name: string;
  fullAddress: string;
  lat: number;
  lng: number;
  timestamp: number;
  isPin?: boolean;
}

export const DEFAULT_RECENT_LOCATIONS: RecentLocation[] = [];

// 3. Rich Curated Transit Places & Landmarks for Instant Offline/Online Search
export interface TransitPlace {
  name: string;
  fullAddress: string;
  lat: number;
  lng: number;
  aliases?: string[];
}

export const METRO_MANILA_TRANSIT_PLACES: TransitPlace[] = [
  {
    name: 'Valenzuela Malinta Central Terminal',
    fullAddress: 'MacArthur Highway cor. Paso de Blas Rd, Malinta, Valenzuela City',
    lat: 14.694091,
    lng: 120.968505,
    aliases: ['malinta', 'malinta terminal', 'valenzuela terminal', 'valenzuela city hall', 'macarthur malinta'],
  },
  {
    name: 'Paso de Blas / NLEX Overpass',
    fullAddress: 'Gen. Luis St cor. NLEX Paso de Blas Exit, Valenzuela City',
    lat: 14.703902,
    lng: 120.986810,
    aliases: ['paso de blas', 'nlex paso de blas', 'puregold paso de blas', 'valenzuela gateway'],
  },
  {
    name: 'Jollibee Maysan / Maysan Rd',
    fullAddress: 'General Luis Street, Bagbaguin, Valenzuela City',
    lat: 14.716628,
    lng: 121.003278,
    aliases: ['bagbaguin', 'gen luis', 'general luis', 'bagbaguin valenzuela'],
  },
  {
    name: 'Kaybiga / Nova Junction',
    fullAddress: 'Gen. Luis St cor. Kaybiga Road, Caloocan - Novaliches border',
    lat: 14.719385,
    lng: 121.022857,
    aliases: ['kaybiga', 'kaybiga junction', 'nova junction', 'caloocan kaybiga'],
  },
  {
    name: 'Novaliches Bayan Plaza Terminal',
    fullAddress: 'Quirino Highway cor. P. Dela Cruz / Susano Rd, Novaliches, Quezon City',
    lat: 14.721804,
    lng: 121.039536,
    aliases: ['novaliches', 'novaliches bayan', 'nova bayan', 'bayan plaza', 'susano'],
  },
  {
    name: 'SM City North EDSA',
    fullAddress: 'Misamis St, EDSA, Santo Cristo, Bago Bantay, Quezon City',
    lat: 14.65625,
    lng: 121.02914,
    aliases: ['sm north', 'sm north edsa', 'sm', 'north edsa', 'sm city', 'sm annex', 'sm mall'],
  },
  {
    name: 'SM North Interior Zone and The Car Park Plaza',
    fullAddress: 'North Road, SM North EDSA, Santo Cristo, Quezon City',
    lat: 14.65766,
    lng: 121.03096,
    aliases: ['sm north interior', 'interior zone', 'car park plaza', 'sm north parking'],
  },
  {
    name: 'SM North EDSA Transport Terminal',
    fullAddress: 'West Road, SM North EDSA, Bago Bantay, Quezon City',
    lat: 14.65552,
    lng: 121.03161,
    aliases: ['sm north terminal', 'sm uv express', 'sm jeep terminal', 'sm bus stop'],
  },
  {
    name: 'SM City North EDSA Annex Parking',
    fullAddress: 'Pag-Asa Bypass Road, SM North EDSA, Quezon City',
    lat: 14.65645,
    lng: 121.03345,
    aliases: ['sm annex', 'annex parking', 'sm north annex'],
  },
  {
    name: 'TriNoma Mall',
    fullAddress: 'North Avenue cor. EDSA, Bagong Pag-asa, Quezon City',
    lat: 14.6533,
    lng: 121.0335,
    aliases: ['trinoma', 'ayala trinoma', 'north ave mall', 'trinoma landmark'],
  },
  {
    name: 'MRT-3 North Avenue Station',
    fullAddress: 'EDSA cor. North Ave, Diliman, Quezon City',
    lat: 14.6521,
    lng: 121.0323,
    aliases: ['mrt north', 'north ave station', 'mrt-3 north', 'mrt'],
  },
  {
    name: 'Vertis North (Ayala Malls Vertis)',
    fullAddress: 'North Avenue, Bagong Pag-asa, Quezon City',
    lat: 14.6515,
    lng: 121.0375,
    aliases: ['vertis north', 'ayala vertis', 'vertis mall', 'seda vertis'],
  },
  {
    name: 'Quezon Memorial Circle (QC Circle)',
    fullAddress: 'Elliptical Road, Diliman, Quezon City',
    lat: 14.6515,
    lng: 121.0494,
    aliases: ['qc circle', 'quezon circle', 'elliptical road', 'circle', 'qc hall'],
  },
  {
    name: 'Philcoa / PCA Transit Hub',
    fullAddress: 'Commonwealth Avenue, Diliman, Quezon City',
    lat: 14.6539,
    lng: 121.0538,
    aliases: ['philcoa', 'pca', 'commonwealth philcoa', 'up jeep terminal', 'philcoa overpass'],
  },
  {
    name: 'UP Diliman (University Avenue)',
    fullAddress: 'University Avenue, UP Campus, Diliman, Quezon City',
    lat: 14.6538,
    lng: 121.0685,
    aliases: ['up diliman', 'up', 'university of the philippines', 'sunken garden', 'up campus'],
  },
  {
    name: 'Tandang Sora (Commonwealth Ave)',
    fullAddress: 'Commonwealth Ave cor. Tandang Sora Ave, Quezon City',
    lat: 14.6710,
    lng: 121.0690,
    aliases: ['tandang sora', 'ts', 'commonwealth tandang sora', 'tandang sora flyover'],
  },
  {
    name: 'Don Antonio / Ever Gotesco Commonwealth',
    fullAddress: 'Commonwealth Ave, Batasan Hills, Quezon City',
    lat: 14.6850,
    lng: 121.0775,
    aliases: ['don antonio', 'ever gotesco', 'ever commonwealth', 'don antonio station'],
  },
  {
    name: 'Batasan Pambansa / Batasan Road',
    fullAddress: 'Commonwealth Ave cor. Batasan Road, Quezon City',
    lat: 14.6980,
    lng: 121.0850,
    aliases: ['batasan', 'batasan pambansa', 'congress', 'batasan road', 'litex'],
  },
  {
    name: 'Fairview Center Mall (FCM)',
    fullAddress: 'Commonwealth Ave, Fairview, Quezon City',
    lat: 14.7065,
    lng: 121.0715,
    aliases: ['fcm', 'fairview center mall', 'fairview', 'commonwealth fairview'],
  },
  {
    name: 'SM City Fairview / Fairview Terraces',
    fullAddress: 'Quirino Highway cor. Regalado Ave, Novaliches, Quezon City',
    lat: 14.7335,
    lng: 121.0585,
    aliases: ['sm fairview', 'fairview terraces', 'robinsons novaliches', 'sm fv'],
  },
  {
    name: 'MRT-3 Quezon Avenue Station',
    fullAddress: 'EDSA cor. Quezon Ave, Diliman, Quezon City',
    lat: 14.6425,
    lng: 121.0378,
    aliases: ['mrt q ave', 'quezon ave station', 'mrt quezon ave', 'centris', 'eton centris'],
  },
  {
    name: 'Fisher Mall Quezon Avenue',
    fullAddress: 'Quezon Ave cor. Roosevelt Ave (FPJ Ave), Quezon City',
    lat: 14.6318,
    lng: 121.0195,
    aliases: ['fisher mall', 'fishermall', 'roosevelt', 'fpj ave', 'pantranco'],
  },
  {
    name: 'Banawe Chinatown District',
    fullAddress: 'Quezon Ave cor. Banawe St, Santa Mesa Heights, Quezon City',
    lat: 14.6247,
    lng: 121.0102,
    aliases: ['banawe', 'banawe chinatown', 'quezon ave banawe'],
  },
  {
    name: 'Welcome Rotonda',
    fullAddress: 'Quezon Ave / España Blvd, Quezon City - Manila border',
    lat: 14.6195,
    lng: 121.0028,
    aliases: ['welcome rotonda', 'rotonda', 'welcome', 'espana rotonda', 'sun residences'],
  },
  {
    name: 'University of Santo Tomas (UST)',
    fullAddress: 'España Boulevard, Sampaloc, Manila',
    lat: 14.6098,
    lng: 120.9895,
    aliases: ['ust', 'espana', 'university of santo tomas', 'lacson', 'noval', 'dapitan'],
  },
  {
    name: 'FEU / Morayta (Nicanor Reyes St)',
    fullAddress: 'España Blvd cor. Nicanor Reyes St, Sampaloc, Manila',
    lat: 14.6045,
    lng: 120.9882,
    aliases: ['feu', 'morayta', 'nicanor reyes', 'lerma', 'university belt', 'ubelt'],
  },
  {
    name: 'Quiapo Church / Plaza Miranda',
    fullAddress: 'Quezon Blvd, Quiapo, Manila',
    lat: 14.5988,
    lng: 120.9832,
    aliases: ['quiapo', 'quiapo church', 'plaza miranda', 'quiapo bridge', 'carriedo'],
  },
  {
    name: 'Lawton / Liwasang Bonifacio',
    fullAddress: 'Padre Burgos Ave / Taft Ave, Ermita, Manila',
    lat: 14.5945,
    lng: 120.9795,
    aliases: ['lawton', 'liwasang bonifacio', 'post office', 'intramuros lawton'],
  },
  {
    name: 'Manila City Hall',
    fullAddress: 'Padre Burgos Ave, Ermita, Manila',
    lat: 14.5888,
    lng: 120.9818,
    aliases: ['manila city hall', 'city hall', 'sm manila', 'padre burgos'],
  },
  {
    name: 'United Nations (UN) Ave / Rizal Park',
    fullAddress: 'Taft Ave cor. UN Ave, Ermita, Manila',
    lat: 14.5828,
    lng: 120.9840,
    aliases: ['un ave', 'united nations', 'luneta', 'rizal park', 'un station'],
  },
  {
    name: 'Pedro Gil / PGH / UP Manila',
    fullAddress: 'Taft Ave cor. Pedro Gil St, Ermita, Manila',
    lat: 14.5768,
    lng: 120.9892,
    aliases: ['pedro gil', 'pgh', 'up manila', 'philippine general hospital', 'robinsons manila'],
  },
  {
    name: 'Quirino Avenue / Malate',
    fullAddress: 'Taft Ave cor. Quirino Ave, Malate, Manila',
    lat: 14.5702,
    lng: 120.9918,
    aliases: ['quirino', 'quirino ave', 'malate', 'san andres'],
  },
  {
    name: 'De La Salle University (DLSU) / Vito Cruz',
    fullAddress: 'Taft Ave, Malate, Manila',
    lat: 14.5635,
    lng: 120.9945,
    aliases: ['dlsu', 'vito cruz', 'la salle', 'csb', 'benilde', 'vito cruz station'],
  },
  {
    name: 'Gil Puyat / LRT Buendia',
    fullAddress: 'Taft Ave cor. Gil Puyat Ave, Pasay',
    lat: 14.5542,
    lng: 120.9972,
    aliases: ['buendia', 'gil puyat', 'lrt buendia', 'buendia bus terminal', 'pasay'],
  },
  {
    name: 'Araneta City / Cubao (Gateway Mall)',
    fullAddress: 'EDSA cor. Aurora Blvd, Cubao, Quezon City',
    lat: 14.6210,
    lng: 121.0530,
    aliases: ['cubao', 'araneta center', 'araneta city', 'gateway mall', 'farmers plaza', 'ali mall'],
  },
  {
    name: 'Philippine Heart Center / East Ave Medical',
    fullAddress: 'East Avenue, Diliman, Quezon City',
    lat: 14.6440,
    lng: 121.0460,
    aliases: ['heart center', 'east ave', 'east avenue medical center', 'bir', 'sss'],
  },
  {
    name: 'Visayas Avenue / Central Ave',
    fullAddress: 'Visayas Avenue, Vasra, Quezon City',
    lat: 14.6620,
    lng: 121.0475,
    aliases: ['visayas ave', 'visayas', 'dar', 'denr'],
  },
  {
    name: 'LRT-1 Balintawak / Ayala Malls Cloverleaf',
    fullAddress: 'EDSA, Balintawak, Quezon City',
    lat: 14.6575,
    lng: 121.0310,
    aliases: ['balintawak', 'cloverleaf', 'ayala cloverleaf', 'lrt balintawak'],
  },
  {
    name: 'Monumento Circle / SM Center Sangandaan',
    fullAddress: 'Samson Rd / Rizal Ave, Grace Park, Caloocan',
    lat: 14.6548,
    lng: 120.9841,
    aliases: ['monumento', 'bonifacio monument', 'caloocan', 'sm sangandaan'],
  },
];

export const POPULAR_TRANSIT_PLACES = [
  METRO_MANILA_TRANSIT_PLACES[0], // SM City North EDSA
  METRO_MANILA_TRANSIT_PLACES[4], // TriNoma Mall
  METRO_MANILA_TRANSIT_PLACES[7], // QC Circle
  METRO_MANILA_TRANSIT_PLACES[8], // Philcoa / PCA
  METRO_MANILA_TRANSIT_PLACES[9], // UP Diliman
  METRO_MANILA_TRANSIT_PLACES[19], // UST España
  METRO_MANILA_TRANSIT_PLACES[21], // Quiapo Church
  METRO_MANILA_TRANSIT_PLACES[29], // Cubao Araneta
];

export function searchLocalTransitPlaces(query: string): TransitPlace[] {
  const q = query.trim().toLowerCase();
  if (!q) return POPULAR_TRANSIT_PLACES;

  return METRO_MANILA_TRANSIT_PLACES.filter((place) => {
    if (place.name.toLowerCase().includes(q)) return true;
    if (place.fullAddress.toLowerCase().includes(q)) return true;
    if (place.aliases?.some((alias) => alias.toLowerCase().includes(q))) return true;
    return false;
  });
}


export const isCoordOnRouteNv = (lat: number, lng: number): boolean => {
  return typeof lat === 'number' && typeof lng === 'number' && !isNaN(lat) && !isNaN(lng);
};

export const createPassengerIcon = (isFlashing: boolean) => {
  if (!isFlashing) {
    return L.divIcon({
      className: 'custom-passenger-marker',
      html: `
        <div class="relative flex items-center justify-center w-8 h-8 pointer-events-none select-none">
          <div class="absolute w-8 h-8 bg-sky-400/35 rounded-full animate-ping"></div>
          <div class="relative w-4 h-4 bg-[#0288D1] border-2 border-white rounded-full shadow-md"></div>
        </div>
      `,
      iconSize: [32, 32],
      iconAnchor: [16, 16],
    });
  }

  return L.divIcon({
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
};

interface MainInterfaceProps {
  onOpenMenu?: () => void;
  onNavigateTab?: (tab: 'home' | 'waiting' | 'forecast' | 'profile') => void;
  onLogout?: () => void;
  user?: { name: string; email: string; isGuest?: boolean } | null;
  initialTab?: 'home' | 'waiting' | 'forecast' | 'profile';
  initialMenuOpen?: boolean;
}

export const MainInterface: React.FC<MainInterfaceProps> = ({
  onOpenMenu,
  onNavigateTab,
  onLogout,
  user,
  initialTab,
  initialMenuOpen,
}) => {
  const [activeTab, setActiveTab] = useState<'home' | 'waiting' | 'forecast' | 'profile'>(initialTab || 'home');
  const [isMenuOpen, setIsMenuOpen] = useState(initialMenuOpen || false);
  const [drawerActiveItem, setDrawerActiveItem] = useState('Home');

  // Bottom Sheet Drawer State (collapsible / gesture-friendly)
  const [isSheetMinimized, setIsSheetMinimized] = useState(false);
  const touchStartYRef = useRef<number | null>(null);

  // Search & Routing Panel State
  const [isSearchActive, setIsSearchActive] = useState(false);
  const [activeField, setActiveField] = useState<'pickup' | 'destination'>('destination');
  const [isSearching, setIsSearching] = useState(false);
  const [searchResults, setSearchResults] = useState<Array<{ name: string; fullAddress: string; lat: number; lng: number }>>(POPULAR_TRANSIT_PLACES);
  const searchTimeoutRef = useRef<NodeJS.Timeout | null>(null);
  const abortControllerRef = useRef<AbortController | null>(null);

  // Recent Selected Pins & Areas (persisted in localStorage across sessions)
  const [recentLocations, setRecentLocations] = useState<RecentLocation[]>(() => {
    if (typeof window !== 'undefined') {
      try {
        const saved = localStorage.getItem('flowjeep_recent_locations');
        if (saved) {
          const parsed = JSON.parse(saved);
          if (Array.isArray(parsed) && parsed.length > 0) {
            return parsed;
          }
        }
      } catch {
        // ignore
      }
    }
    return [];
  });

  const addRecentLocation = useCallback(
    (loc: { name: string; fullAddress: string; lat: number; lng: number; isPin?: boolean }) => {
      setRecentLocations((prev) => {
        // Deduplicate if matching name or coordinates within ~40 meters
        const filtered = prev.filter(
          (item) =>
            item.name.toLowerCase() !== loc.name.toLowerCase() &&
            (Math.abs(item.lat - loc.lat) > 0.0004 || Math.abs(item.lng - loc.lng) > 0.0004)
        );
        const newEntry: RecentLocation = {
          id: `rec-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
          name: loc.name,
          fullAddress: loc.fullAddress,
          lat: loc.lat,
          lng: loc.lng,
          timestamp: Date.now(),
          isPin: loc.isPin ?? false,
        };
        const updated = [newEntry, ...filtered].slice(0, 8);
        try {
          localStorage.setItem('flowjeep_recent_locations', JSON.stringify(updated));
        } catch {
          // ignore
        }
        return updated;
      });
    },
    []
  );

  const handleClearRecents = useCallback((e: React.MouseEvent) => {
    e.stopPropagation();
    setRecentLocations([]);
    try {
      localStorage.removeItem('flowjeep_recent_locations');
    } catch {
      // ignore
    }
  }, []);

  // Live Passenger GPS Position (Strictly bounded to Route NV corridor)
  const [isLocating, setIsLocating] = useState(false);
  const [userCoords, setUserCoords] = useState<{ lat: number; lng: number } | null>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_saved_coords');
      if (saved) {
        try {
          const parsed = JSON.parse(saved);
          if (parsed && typeof parsed.lat === 'number' && typeof parsed.lng === 'number') {
            return parsed;
          }
        } catch {
          // ignore
        }
      }
    }
    return { lat: 14.6544, lng: 120.9839 };
  });

  // Transit center reference point
  const defaultCenter: [number, number] = [14.6544, 120.9839];

  // 1. Dedicated Road-Snapped Pickup Point & Persistence (Persists chosen stop across tabs/reloads)
  const [pickupCoords, setPickupCoords] = useState<{ lat: number; lng: number } | null>(() => {
    if (typeof window !== 'undefined') {
      // Prioritize explicit user-chosen pickup coordinates
      const savedPickup = localStorage.getItem('flowjeep_pickup_coords');
      if (savedPickup) {
        try {
          const parsed = JSON.parse(savedPickup);
          if (parsed && typeof parsed.lat === 'number' && typeof parsed.lng === 'number') {
            return { lat: parsed.lat, lng: parsed.lng };
          }
        } catch {
          // ignore
        }
      }
      const userSaved = localStorage.getItem('flowjeep_saved_coords');
      if (userSaved) {
        try {
          const parsedUser = JSON.parse(userSaved);
          if (parsedUser && typeof parsedUser.lat === 'number' && typeof parsedUser.lng === 'number') {
            return { lat: parsedUser.lat, lng: parsedUser.lng };
          }
        } catch {
          // ignore
        }
      }
    }
    return { lat: defaultCenter[0], lng: defaultCenter[1] };
  });

  const [pickupStopName, setPickupStopName] = useState<string>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_pickup_location_name');
      if (saved) return saved;
    }
    return 'My Current Location';
  });

  const [pickupInput, setPickupInput] = useState<string>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_pickup_location_name');
      if (saved) return saved;
    }
    return 'My Current Location';
  });

  // 2. Controlled Destination Coordinates and Name (Route NV Novaliches Terminal)
  const isDemoQuery = typeof window !== 'undefined' && new URLSearchParams(window.location.search).has('demo');
  const [destinationCoords, setDestinationCoords] = useState<{ lat: number; lng: number } | null>(
    { lat: 14.721804, lng: 121.039536 }
  );
  const [destinationName, setDestinationName] = useState<string>(
    'Novaliches Market / Bayan Terminal'
  );
  const [destinationInput, setDestinationInput] = useState(
    'Novaliches Market / Bayan Terminal'
  );
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const showToast = useCallback((msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3200);
  }, []);

  // Map & Markers references
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const userMarkerRef = useRef<L.Marker | null>(null);

  // Active driver signals: continuous broadcast state
  const [signaledVehicleIds, setSignaledVehicleIds] = useState<Set<string>>(() => {
    if (typeof window !== 'undefined') {
      if (new URLSearchParams(window.location.search).get('signaled') === '1') {
        return new Set(['JEEP-NCR-0482', 'MV-101', 'NDL-8421']);
      }
      try {
        const saved = localStorage.getItem('flowjeep_signaled_vehicle_ids');
        if (saved) {
          const arr = JSON.parse(saved);
          if (Array.isArray(arr)) return new Set(arr);
        }
      } catch {}
    }
    return new Set();
  });
  const signalLineRef = useRef<L.Polyline | null>(null);

  const handleToggleSignalVehicle = (vehicleId: string, vehiclePlate?: string) => {
    setSignaledVehicleIds((prev) => {
      const next = new Set(prev);
      if (next.has(vehicleId)) {
        next.delete(vehicleId);
        setToastMessage(`Stopped signaling driver ${vehiclePlate ? `(${vehiclePlate})` : ''}`);
      } else {
        next.add(vehicleId);
        setToastMessage(`Signal broadcasting to ${vehiclePlate || vehicleId}! Pinging driver continuously...`);
      }
      try {
        localStorage.setItem('flowjeep_signaled_vehicle_ids', JSON.stringify(Array.from(next)));
      } catch {}
      setTimeout(() => setToastMessage(null), 3500);
      return next;
    });
  };



  // Commuter "I Am Waiting" broadcast signal status
  const [isWaitingFlashing, setIsWaitingFlashing] = useState<boolean>(() => {
    if (typeof window !== 'undefined') {
      const stored = localStorage.getItem('flowjeep_waiting_active');
      if (stored !== null) return stored === 'true';
    }
    return false; // Default inactive
  });
  const waitingPingIdRef = useRef<string | null>(null);

  // Dynamically update passenger pin icon between normal mode and flashing radar beacon
  useEffect(() => {
    if (userMarkerRef.current) {
      userMarkerRef.current.setIcon(createPassengerIcon(isWaitingFlashing));
    }
  }, [isWaitingFlashing]);

  // Sync waiting ping to Firebase RTDB strictly for the active commuter account
  useEffect(() => {
    if (!isWaitingFlashing) {
      waitingPingIdRef.current = null;
      cancelWaitingPing('commuter_live').catch(() => {});
      return;
    }

    const coords = pickupCoords || pickupCoordsRef.current;
    if (!coords) return;

    const syncPing = async () => {
      try {
        let rawUser: string | null = null;
        try {
          rawUser = localStorage.getItem('flowjeep_user');
        } catch {}
        const parsedUser = rawUser ? JSON.parse(rawUser) : null;
        const validCommuter = parsedUser && (!parsedUser.role || parsedUser.role === 'commuter') ? parsedUser : null;
        let persistentId = 'commuter_session';
        try {
          let storedId = localStorage.getItem('flowjeep_commuter_uid');
          if (!storedId) {
            storedId = 'commuter_' + Math.random().toString(36).substring(2, 9);
            localStorage.setItem('flowjeep_commuter_uid', storedId);
          }
          persistentId = storedId;
        } catch {}
        const accountName = user?.name || user?.displayName || validCommuter?.name || validCommuter?.displayName || 'Active Commuter';

        const pingId = await submitWaitingPing({
          userId: 'commuter_live',
          userName: accountName,
          isGuest: !parsedUser || !!parsedUser.isGuest,
          routeId: 'route-novaliches-valenzuela',
          pickupCoords: {
            lat: coords.lat,
            lng: coords.lng,
          },
          destinationCoords: destinationCoordsRef.current || undefined,
          pickupStopName: pickupStopName || 'My Current Location',
          destinationName: destinationName || undefined,
          status: 'waiting',
        } as any);

        waitingPingIdRef.current = pingId;
      } catch (err) {
        // ignore
      }
    };

    syncPing();
  }, [isWaitingFlashing, pickupCoords?.lat, pickupCoords?.lng, pickupStopName]);
  const pickupMarkerRef = useRef<L.Marker | null>(null);
  const destinationMarkerRef = useRef<L.Marker | null>(null);
  const routePolylineRef = useRef<L.Polyline | null>(null);
  const persistentCorridorRef = useRef<L.Polyline | null>(null);
  const vehicleMarkersRef = useRef<Map<string, L.Marker>>(new Map());
  const vehiclePathwayPolylineRef = useRef<L.Polyline | null>(null);
  const vehiclePathwayGlowRef = useRef<L.Polyline | null>(null);
  const vehicleAnimationsRef = useRef<Map<string, number>>(new Map());
  const vehicleCurrentCoordsRef = useRef<Map<string, [number, number]>>(new Map());
  const accuracyCircleRef = useRef<L.Circle | null>(null);
  const watchIdRef = useRef<number | null>(null);

  // Synchronized Coordinate and Handler Refs to avoid stale closures in Leaflet events
  const userCoordsRef = useRef<{ lat: number; lng: number } | null>(userCoords);
  const isInitialGpsFixRef = useRef<boolean>(true);
  const pickupCoordsRef = useRef<{ lat: number; lng: number } | null>(pickupCoords);
  const hasCustomPickupRef = useRef<boolean>(() => {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('flowjeep_has_custom_pickup') === 'true' &&
             Boolean(localStorage.getItem('flowjeep_pickup_coords'));
    }
    return false;
  });
  const destinationCoordsRef = useRef<{ lat: number; lng: number } | null>(destinationCoords);
  const handleSetPickupPointRef = useRef<(rawLat: number, rawLng: number, explicitName?: string, animate?: boolean) => void>(() => {});
  const handleSetDestinationPointRef = useRef<(rawLat: number, rawLng: number, explicitName?: string, animate?: boolean) => void>(() => {});
  const isSearchActiveRef = useRef<boolean>(isSearchActive);
  const activeFieldRef = useRef<'pickup' | 'destination'>(activeField);

  useEffect(() => {
    userCoordsRef.current = userCoords;
  }, [userCoords]);

  useEffect(() => {
    pickupCoordsRef.current = pickupCoords;
  }, [pickupCoords]);

  useEffect(() => {
    destinationCoordsRef.current = destinationCoords;
  }, [destinationCoords]);

  useEffect(() => {
    isSearchActiveRef.current = isSearchActive;
  }, [isSearchActive]);

  useEffect(() => {
    activeFieldRef.current = activeField;
  }, [activeField]);

  // Update or draw polyline connecting pickup and destination along road corridor (ALWAYS dashed '- - - -')
  const updateRoutePolyline = useCallback(
    async (
      pickup: { lat: number; lng: number } | null,
      dest: { lat: number; lng: number } | null,
      fitBounds = true
    ) => {
      const map = mapInstanceRef.current;
      if (!map) return;

      if (!pickup || !dest) {
        if (routePolylineRef.current) {
          map.removeLayer(routePolylineRef.current);
          routePolylineRef.current = null;
        }
        return;
      }

      const drawDashedRoute = (coords: [number, number][]) => {
        const sampled: [number, number][] = [];
        if (coords.length > 40) {
          for (let i = 0; i < coords.length; i += 3) {
            sampled.push(coords[i]);
          }
          if (sampled[sampled.length - 1] !== coords[coords.length - 1]) {
            sampled.push(coords[coords.length - 1]);
          }
        } else {
          sampled.push(...coords);
        }

        if (routePolylineRef.current && map.hasLayer(routePolylineRef.current)) {
          routePolylineRef.current.setLatLngs(sampled);
        } else {
          if (routePolylineRef.current) {
            try { map.removeLayer(routePolylineRef.current); } catch {}
          }
          routePolylineRef.current = L.polyline(sampled, {
            color: '#800020',
            weight: 4.5,
            opacity: 0.9,
            lineCap: 'round',
            lineJoin: 'round',
            dashArray: '10, 12',
          }).addTo(map);
        }

        if (fitBounds) {
          const bounds = L.latLngBounds([
            [pickup.lat, pickup.lng],
            [dest.lat, dest.lng],
          ]);
          map.fitBounds(bounds, { padding: [80, 80], maxZoom: 16 });
        }
      };

      // 1. If both points are near Route NV, slice the authentic corridor path directly (avoiding NLEX highway)
      if (ROUTE_NV_ROAD_PATH && ROUTE_NV_ROAD_PATH.length > 1) {
        let minPickDist = Infinity;
        let pickIdx = -1;
        let minDestDist = Infinity;
        let destIdx = -1;

        for (let i = 0; i < ROUTE_NV_ROAD_PATH.length; i++) {
          const pt = ROUTE_NV_ROAD_PATH[i];
          const dPick = Math.hypot(pt[0] - pickup.lat, pt[1] - pickup.lng);
          if (dPick < minPickDist) {
            minPickDist = dPick;
            pickIdx = i;
          }
          const dDest = Math.hypot(pt[0] - dest.lat, pt[1] - dest.lng);
          if (dDest < minDestDist) {
            minDestDist = dDest;
            destIdx = i;
          }
        }

        // Always draw the entire Route NV road corridor starting from Malinta Central Terminal (index 0) to Novaliches
        if (minPickDist < 0.05 || minDestDist < 0.05) {
          drawDashedRoute(ROUTE_NV_ROAD_PATH);
          return;
        }
      }

      // 2. Fallback routing with dashed line
      try {
        const res = await fetch(
          `https://router.project-osrm.org/route/v1/driving/${pickup.lng},${pickup.lat};${dest.lng},${dest.lat}?overview=full&geometries=geojson`
        );
        if (res.ok) {
          const data = await res.json();
          if (data.routes && data.routes.length > 0) {
            const coords = data.routes[0].geometry.coordinates.map(
              (c: [number, number]) => [c[1], c[0]] as [number, number]
            );
            drawDashedRoute(coords);
            return;
          }
        }
      } catch {
        // ignore
      }

      // Snapped road curvature fallback: slice ROUTE_NV_ROAD_PATH between pickup and dest
      let fPickIdx = 0, fDestIdx = ROUTE_NV_ROAD_PATH.length - 1;
      let mPickDist = Infinity, mDestDist = Infinity;
      for (let i = 0; i < ROUTE_NV_ROAD_PATH.length; i++) {
        const pt = ROUTE_NV_ROAD_PATH[i];
        const dP = (pt[0] - pickup.lat) ** 2 + (pt[1] - pickup.lng) ** 2;
        if (dP < mPickDist) { mPickDist = dP; fPickIdx = i; }
        const dD = (pt[0] - dest.lat) ** 2 + (pt[1] - dest.lng) ** 2;
        if (dD < mDestDist) { mDestDist = dD; fDestIdx = i; }
      }
      const sStart = Math.min(fPickIdx, fDestIdx);
      const sEnd = Math.max(fPickIdx, fDestIdx);
      const sRoad = ROUTE_NV_ROAD_PATH.slice(sStart, sEnd + 1);
      drawDashedRoute(fPickIdx <= fDestIdx ? [[pickup.lat, pickup.lng], ...sRoad, [dest.lat, dest.lng]] : [[pickup.lat, pickup.lng], ...sRoad.reverse(), [dest.lat, dest.lng]]);
    },
    []
  );

  // Direct 1:1 Location: Single accurate pin sitting directly on exact address
  const handleSetPickupPoint = useCallback(
    (rawLat: number, rawLng: number, explicitName?: string, animate = true) => {
      const isCustomStop = explicitName && explicitName !== 'Current Location' && explicitName !== 'My Current Location';
      hasCustomPickupRef.current = Boolean(isCustomStop);

      const newCoords = { lat: rawLat, lng: rawLng };

      setPickupCoords(newCoords);
      pickupCoordsRef.current = newCoords;

      try {
        localStorage.setItem('flowjeep_pickup_coords', JSON.stringify(newCoords));
        if (isCustomStop) {
          localStorage.setItem('flowjeep_has_custom_pickup', 'true');
        } else {
          localStorage.removeItem('flowjeep_has_custom_pickup');
        }
      } catch {}

      const map = mapInstanceRef.current;
      if (map) {
        // Move the single accurate pin directly to the exact location
        if (userMarkerRef.current) {
          userMarkerRef.current.setLatLng([rawLat, rawLng]);
        }
        if (pickupMarkerRef.current) {
          map.removeLayer(pickupMarkerRef.current);
          pickupMarkerRef.current = null;
        }

        if (animate) {
          map.panTo([rawLat, rawLng], { animate: true, duration: 0.4 });
        }
      }

      const resolvedName = explicitName || 'Selected Location';
      setPickupStopName(resolvedName);
      setPickupInput(resolvedName);

      const snapInfo = projectToNearestCorridor(rawLat, rawLng);
      if (snapInfo.isSnapped && snapInfo.distanceMeters > 5 && snapInfo.distanceMeters < 500) {
        showToast(`Nearest stop point selected (${snapInfo.distanceMeters}m from chosen location)`);
      }
      try {
        localStorage.setItem('flowjeep_pickup_location_name', resolvedName);
      } catch {}
    },
    []
  );
  const handleClearPickup = () => {
    hasCustomPickupRef.current = false;
    setPickupInput('');
    setPickupStopName('');
    setPickupCoords(null);
    pickupCoordsRef.current = null;
    setSearchResults(POPULAR_TRANSIT_PLACES);
    if (searchTimeoutRef.current) clearTimeout(searchTimeoutRef.current);
    if (abortControllerRef.current) abortControllerRef.current.abort();

    try {
      localStorage.removeItem('flowjeep_has_custom_pickup');
      localStorage.removeItem('flowjeep_pickup_coords');
      localStorage.removeItem('flowjeep_pickup_location_name');
    } catch {
      // ignore
    }

    if (pickupMarkerRef.current && mapInstanceRef.current) {
      mapInstanceRef.current.removeLayer(pickupMarkerRef.current);
      pickupMarkerRef.current = null;
    }

    if (routePolylineRef.current && mapInstanceRef.current) {
      mapInstanceRef.current.removeLayer(routePolylineRef.current);
      routePolylineRef.current = null;
    }
  };

  // 100% Offline, Instant Synchronous Snapping for Destination Point
  // Direct exact location for destination (no projection to main road)
  const handleSetDestinationPoint = useCallback(
    (rawLat: number, rawLng: number, explicitName?: string, animate = true) => {
      const newCoords = { lat: rawLat, lng: rawLng };

      setDestinationCoords(newCoords);

      const map = mapInstanceRef.current;
      if (map) {
        if (!destinationMarkerRef.current) {
          const destIcon = L.divIcon({
            className: 'custom-dest-pin',
            html: `
              <div class="relative flex items-center justify-center cursor-grab active:cursor-grabbing filter drop-shadow-[0_4px_8px_rgba(128,0,32,0.55)] select-none">
                <svg width="32" height="42" viewBox="0 0 32 42" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M16 0C7.1634 0 0 7.1634 0 16c0 11.2 14.4 24.6 15.35 25.5a0.95 0.95 0 0 0 1.3 0C17.6 40.6 32 27.2 32 16 32 7.1634 24.8366 0 16 0z" fill="#800020"/>
                  <circle cx="16" cy="15" r="5.5" fill="#FFFFFF"/>
                </svg>
              </div>
            `,
            iconSize: [32, 42],
            iconAnchor: [16, 42],
          });

          const marker = L.marker([rawLat, rawLng], {
            icon: destIcon,
            draggable: true,
            autoPan: true,
          }).addTo(map);

          marker.on('dragend', (e) => {
            const pos = e.target.getLatLng();
            handleSetDestinationPointRef.current(pos.lat, pos.lng, undefined, false);
          });

          destinationMarkerRef.current = marker;
        } else {
          destinationMarkerRef.current.setLatLng([rawLat, rawLng]);
        }

        if (animate) {
          map.panTo([rawLat, rawLng], { animate: true, duration: 0.4 });
        }
      }

      const resolvedName = explicitName || 'Destination';
      setDestinationName(resolvedName);
      setDestinationInput(resolvedName);

      const snapInfo = projectToNearestCorridor(rawLat, rawLng);
      if (snapInfo.isSnapped && snapInfo.distanceMeters > 5 && snapInfo.distanceMeters < 500) {
        showToast(`Nearest stop point selected (${snapInfo.distanceMeters}m from chosen location)`);
      }
    },
    []
  );
  const handleClearDestination = () => {
    setDestinationInput('');
    setDestinationName('');
    setDestinationCoords(null);
    setSearchResults(POPULAR_TRANSIT_PLACES);
    if (searchTimeoutRef.current) clearTimeout(searchTimeoutRef.current);
    if (abortControllerRef.current) abortControllerRef.current.abort();

    if (destinationMarkerRef.current && mapInstanceRef.current) {
      mapInstanceRef.current.removeLayer(destinationMarkerRef.current);
      destinationMarkerRef.current = null;
    }

    if (routePolylineRef.current && mapInstanceRef.current) {
      mapInstanceRef.current.removeLayer(routePolylineRef.current);
      routePolylineRef.current = null;
    }

    if (pickupCoords && mapInstanceRef.current) {
      mapInstanceRef.current.panTo([pickupCoords.lat, pickupCoords.lng], {
        animate: true,
        duration: 0.4,
      });
    }
  };

  // High-accuracy GPS options
  const geoOptions: PositionOptions = {
    enableHighAccuracy: true,
    timeout: 15000,
    maximumAge: 0,
  };

  // Update live passenger position
  const updateUserLivePosition = (
    lat: number,
    lng: number,
    accuracy: number = 18,
    shouldCenter = false
  ) => {
    const map = mapInstanceRef.current;
    if (!map) return;

    const coords: [number, number] = [lat, lng];

    if (userMarkerRef.current) {
      userMarkerRef.current.setLatLng(coords);
    }

    if (accuracyCircleRef.current) {
      accuracyCircleRef.current.setLatLng(coords);
      accuracyCircleRef.current.setRadius(Math.max(accuracy, 12));
    } else {
      accuracyCircleRef.current = L.circle(coords, {
        radius: Math.max(accuracy, 12),
        color: '#0288D1',
        fillColor: '#38BDF8',
        fillOpacity: 0.15,
        weight: 1.5,
      }).addTo(map);
    }

    const newCoords = { lat, lng };
    userCoordsRef.current = newCoords;
    setUserCoords(newCoords);
    try {
      localStorage.setItem('flowjeep_saved_coords', JSON.stringify(newCoords));
    } catch {
      // ignore
    }

    if (shouldCenter) {
      const currentCenter = map.getCenter();
      if (currentCenter.distanceTo(coords) > 20) {
        map.panTo(coords, { animate: true, duration: 0.6 });
      }
    }
  };

  // Graceful device GPS acquisition
  const requestDeviceGps = (forceCenter = false, updatePickup = false) => {
    if (!navigator.geolocation) {
      if (forceCenter) showToast('Geolocation is not supported by your browser');
      return;
    }

    setIsLocating(true);

    navigator.geolocation.getCurrentPosition(
      (pos) => {
        setIsLocating(false);
        const { latitude, longitude, accuracy } = pos.coords;

        const shouldCenter = forceCenter || isInitialGpsFixRef.current;

        updateUserLivePosition(latitude, longitude, accuracy, shouldCenter);

        // Auto-assign pickup point to real device GPS position
        if (!hasCustomPickupRef.current || updatePickup || isInitialGpsFixRef.current) {
          isInitialGpsFixRef.current = false;
          handleSetPickupPointRef.current(latitude, longitude, 'My Current Location', false);

          // Reverse geocode in background to obtain local street / building name
          fetch(`https://nominatim.openstreetmap.org/reverse?format=json&lat=${latitude}&lon=${longitude}&zoom=18&addressdetails=1`)
            .then((r) => r.json())
            .then((data) => {
              if (data && data.display_name && !hasCustomPickupRef.current) {
                const parts = data.display_name.split(',');
                const friendlyName = parts.slice(0, 2).join(',').trim();
                if (friendlyName) {
                  setPickupStopName(friendlyName);
                  setPickupInput(friendlyName);
                  try {
                    localStorage.setItem('flowjeep_pickup_location_name', friendlyName);
                  } catch {}
                }
              }
            })
            .catch(() => {});
        }

        if (forceCenter) {
          showToast('Centered on your actual location');
        }

        if (watchIdRef.current !== null) {
          navigator.geolocation.clearWatch(watchIdRef.current);
        }

        watchIdRef.current = navigator.geolocation.watchPosition(
          (watchPos) => {
            const { latitude: wLat, longitude: wLng, accuracy: wAcc } = watchPos.coords;
            if (wAcc <= 250) {
              updateUserLivePosition(wLat, wLng, wAcc, false);
            }
          },
          undefined,
          geoOptions
        );
      },
      (err) => {
        setIsLocating(false);
        if (forceCenter) {
          if (err && err.code === 1) {
            showToast('Location permission denied. Please allow location access in your browser.');
          } else if (err && err.code === 2) {
            showToast('Location unavailable. Check device GPS / network.');
          } else {
            // Fallback for desktop/Wi-Fi positioning
            navigator.geolocation.getCurrentPosition(
              (fallbackPos) => {
                const { latitude, longitude, accuracy } = fallbackPos.coords;
                updateUserLivePosition(latitude, longitude, accuracy, true);
                handleSetPickupPointRef.current(latitude, longitude, 'My Current Location', false);
                showToast('Centered on your location');
              },
              () => {
                showToast('Could not acquire your current location.');
              },
              { enableHighAccuracy: false, timeout: 8000, maximumAge: 60000 }
            );
          }
        }
      },
      geoOptions
    );
  };

  // Initialize Map
  useEffect(() => {
    if (!mapContainerRef.current || mapInstanceRef.current) return;

    const initialLat = pickupCoords ? pickupCoords.lat : defaultCenter[0];
    const initialLng = pickupCoords ? pickupCoords.lng : defaultCenter[1];

    const map = L.map(mapContainerRef.current, {
      center: [initialLat, initialLng],
      zoom: 16,
      minZoom: 4,
      maxZoom: 19,
      zoomControl: false,
      attributionControl: true,
    });

    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);

    mapInstanceRef.current = map;

    const sizeTimer = setTimeout(() => {
      map.invalidateSize();
    }, 100);

    // Passenger Live Location Marker (Blue pulse or Red Beacon)
    const passengerInitialCoords: [number, number] = pickupCoords
      ? [pickupCoords.lat, pickupCoords.lng]
      : (userCoords ? [userCoords.lat, userCoords.lng] : [initialLat, initialLng]);

    const passengerIcon = createPassengerIcon(isWaitingFlashing);

    const userMarker = L.marker(passengerInitialCoords, {
      icon: passengerIcon,
      draggable: false,
      interactive: false,
    }).addTo(map);
    userMarkerRef.current = userMarker;

    // Single Pin: userMarker is the sole, accurate 1:1 location & pickup marker
    pickupMarkerRef.current = null;

    // Instant Synchronous Snapping on map click (Destination selection only; custom pickup pinning disabled)
    map.on('click', (e: L.LeafletMouseEvent) => {
      if (isSearchActiveRef.current && activeFieldRef.current === 'destination') {
        handleSetDestinationPointRef.current(e.latlng.lat, e.latlng.lng, undefined, false);
      }
    });

    // Disable marker transition lag during zoom operations
    let zoomDebounceTimer: NodeJS.Timeout | null = null;
    const handleZoomStart = () => {
      if (zoomDebounceTimer) clearTimeout(zoomDebounceTimer);
      map.getContainer().classList.add('leaflet-zooming-active');
    };
    const handleZoomEnd = () => {
      if (zoomDebounceTimer) clearTimeout(zoomDebounceTimer);
      zoomDebounceTimer = setTimeout(() => {
        mapInstanceRef.current?.getContainer()?.classList.remove('leaflet-zooming-active');
      }, 120);
    };

    map.on('zoomstart', handleZoomStart);
    map.on('zoomend', handleZoomEnd);

    // The vehicle route visualization line dynamically starts directly with the vehicle in the map
    setTimeout(() => {
      handleSetDestinationPointRef.current(14.721804, 121.039536, 'Novaliches Market / Bayan Terminal', false);
    }, 150);

    return () => {
      clearTimeout(sizeTimer);
      if (zoomDebounceTimer) clearTimeout(zoomDebounceTimer);
      map.off('zoomstart', handleZoomStart);
      map.off('zoomend', handleZoomEnd);
      if (watchIdRef.current !== null && navigator.geolocation) {
        navigator.geolocation.clearWatch(watchIdRef.current);
      }
      vehicleAnimationsRef.current.forEach((animId) => {
        cancelAnimationFrame(animId);
      });
      vehicleAnimationsRef.current.clear();
      vehicleMarkersRef.current.forEach((marker) => {
        try {
          map.removeLayer(marker);
        } catch {
          // ignore
        }
      });
      vehicleMarkersRef.current.clear();
      if (vehiclePathwayPolylineRef.current) {
        map.removeLayer(vehiclePathwayPolylineRef.current);
        vehiclePathwayPolylineRef.current = null;
      }
      if (vehiclePathwayGlowRef.current) {
        map.removeLayer(vehiclePathwayGlowRef.current);
        vehiclePathwayGlowRef.current = null;
      }
      map.remove();
      mapInstanceRef.current = null;
    };
  }, []);

  // Auto-acquire the passenger's real physical device GPS position on launch
  useEffect(() => {
    if (typeof window !== 'undefined' && navigator.geolocation) {
      requestDeviceGps(false, true);
    }
  }, []);

  // Real Live Vehicle Fleet Telemetry (raw records from Firebase RTDB)
  const [rawTelemetries, setRawTelemetries] = useState<LiveTelemetryRecord[]>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_live_telemetry');
      if (saved) {
        try {
          const parsed = JSON.parse(saved);
          if (Array.isArray(parsed)) return parsed;
        } catch {
          // ignore
        }
      }
    }
    return [];
  });

  // Active time ticker: automatically prunes offline vehicles if ESP32 powers down
  const [currentTime, setCurrentTime] = useState<number>(() => Date.now());

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentTime(Date.now());
    }, 3000);
    return () => clearInterval(timer);
  }, []);

  // Listen for real-time telemetry updates from Firebase Realtime Database
  useEffect(() => {
    let unsubscribe: (() => void) | null = null;
    try {
      unsubscribe = subscribeLiveTelemetry((records) => {
        setRawTelemetries(records);
        try {
          localStorage.setItem('flowjeep_live_telemetry', JSON.stringify(records));
        } catch {
          // ignore
        }
      });
    } catch (err) {
      console.warn('[Firebase RTDB] Live telemetry subscription notice:', err);
    }

    return () => {
      if (unsubscribe) unsubscribe();
    };
  }, []);

  // Derived active fleet: immediately drops vehicles when ESP32 powers off or is marked offline
  const liveVehicles = useMemo<ModernJeepneyVehicle[]>(() => {
    const HEARTBEAT_TIMEOUT_MS = 120000; // 120s heartbeat staleness window for cellular IoT reliability
    return rawTelemetries
      .filter((tel) => {
        // 1. Explicit offline flag
        if (tel.isOnline === false) return false;
        // 2. Staleness timeout: if last heartbeat is older than 20 seconds, the ESP32 is powered off
        if (tel.lastUpdate && currentTime - tel.lastUpdate > HEARTBEAT_TIMEOUT_MS) {
          return false;
        }
        return true;
      })
      .map((tel) => {
        const coord: [number, number] = tel.currentCoord || [14.6544, 120.9839];
        return {
          id: tel.jeepneyId,
          routeId: tel.routeId || 'route-1',
          routeCode: tel.routeCode || 'Route 1',
          routeName: (tel.routeCode === 'Route NV' || tel.jeepneyId === 'JEEP-NCR-0482')
            ? 'Novaliches – Valenzuela via Gen. Luis'
            : (tel.routeName || 'Novaliches – Valenzuela via Gen. Luis'),
          plateNumber: tel.plateNumber || 'NDL-8421',
          model: 'Modern Jeepney',
          isAircon: true,
          totalSeats: Math.max(1, Number(tel.totalSeats) || 22),
          occupiedSeats: Math.max(0, Math.min(Math.max(1, Number(tel.totalSeats) || 22), Number(tel.occupiedSeats) || 0)),
          standingAllowed: true,
          speedKmh: Number(tel.speedKmh) || 20,
          currentCoord: coord,
          headingDegrees: Number(tel.headingDegrees) || 0,
          tripDirection: tel.tripDirection || 'forward',
          boundTo: tel.boundTo || 'Novaliches Bayan Plaza',
        };
      });
  }, [rawTelemetries, currentTime]);

  // Live Vehicle Filtering: Strictly by pickup AND active destination with actual live vehicle telemetry
  const activeFleet = liveVehicles;
  const effectivePickup = pickupCoords || userCoords;

  const matchingVehicles = effectivePickup
    ? filterVehiclesForJourney(effectivePickup, destinationCoords, activeFleet)
    : [];

  // If filtered journey vehicles exist, show them; otherwise display all active fleet vehicles on the map
  const activeDisplayFleet = matchingVehicles.length > 0
    ? matchingVehicles
    : activeFleet.map((v) => {
        let distKm = 0.8;
        if (effectivePickup && v.currentCoord) {
          const latDist = (v.currentCoord[0] - effectivePickup.lat) * 111.32;
          const lngDist = (v.currentCoord[1] - effectivePickup.lng) * 111.32 * Math.cos((effectivePickup.lat * Math.PI) / 180);
          distKm = Math.sqrt(latDist * latDist + lngDist * lngDist);
        }
        const currentHour = new Date().getHours();
        const isRushHour = (currentHour >= 7 && currentHour <= 9) || (currentHour >= 17 && currentHour <= 20);
        const avgSpeedKmh = isRushHour ? 16.5 : 22.0;
        const eta = Math.max(1, Math.round((distKm / avgSpeedKmh) * 60));
        return {
          vehicle: v,
          etaMinutes: eta,
          distanceToPickupKm: parseFloat(distKm.toFixed(1)),
        };
      });

  // Computed display vehicles: ONLY jeeps covering the pickup and destination area
  const displayVehicles: DisplayJeepney[] = activeDisplayFleet.map(
    ({ vehicle, etaMinutes, distanceToPickupKm }, idx) => {
      const isDark = idx % 2 === 0;
      const distText =
        distanceToPickupKm < 1
          ? `${Math.round(distanceToPickupKm * 1000)}m away`
          : `${distanceToPickupKm.toFixed(1)}km away`;
      return {
        id: vehicle.id,
        routeId: vehicle.routeId,
        routeCode: vehicle.routeCode.startsWith('Route ')
          ? `R-${vehicle.routeCode.replace('Route ', '').padStart(2, '0')}`
          : vehicle.routeCode,
        isDarkBadge: isDark,
        routeName: vehicle.routeName,
        plateNumber: vehicle.plateNumber,
        occupiedSeats: vehicle.occupiedSeats,
        totalSeats: vehicle.totalSeats,
        etaMinutes,
        distanceText: distText,
        coord: vehicle.currentCoord,
        headingDegrees: vehicle.headingDegrees,
        tripDirection: vehicle.tripDirection,
        boundTo: vehicle.boundTo,
      };
    }
  );

  // Continuous signal monitor: keeps pinging driver unless stopped, arrived, or left behind
  useEffect(() => {
    if (signaledVehicleIds.size === 0) {
      if (signalLineRef.current && mapInstanceRef.current) {
        mapInstanceRef.current.removeLayer(signalLineRef.current);
        signalLineRef.current = null;
      }
      return;
    }

    const commuterCoord: [number, number] = pickupCoords
      ? [pickupCoords.lat, pickupCoords.lng]
      : (userCoords ? [userCoords.lat, userCoords.lng] : [14.6544, 120.9839]);

    const commuterIdx = 137; // Jollibee Maysan waypoint index

    let didChange = false;
    const nextSignaled = new Set(signaledVehicleIds);

    for (const vehicleId of signaledVehicleIds) {
      const v = displayVehicles.find((d) => d.id === vehicleId) ||
                activeFleet.find((f) => f.id === vehicleId);

      if (!v) continue;

      const vCoord: [number, number] = 'coord' in v ? v.coord : v.currentCoord;
      if (!vCoord) continue;

      const dLat = (vCoord[0] - commuterCoord[0]) * 111320;
      const dLng = (vCoord[1] - commuterCoord[1]) * 111320 * Math.cos((commuterCoord[0] * Math.PI) / 180);
      const distMeters = Math.hypot(dLat, dLng);

      // Find closest waypoint on Route NV
      let vIdx = 0;
      let minWptDist = Infinity;
      for (let i = 0; i < ROUTE_NV_ROAD_PATH.length; i++) {
        const pt = ROUTE_NV_ROAD_PATH[i];
        const d = (pt[0] - vCoord[0]) ** 2 + (pt[1] - vCoord[1]) ** 2;
        if (d < minWptDist) {
          minWptDist = d;
          vIdx = i;
        }
      }

      const vehiclePlate = 'plateNumber' in v ? v.plateNumber : vehicleId;
      const tripDir = ('tripDirection' in v ? v.tripDirection : undefined) || 'forward';

      // 1. Condition: "or they get near"
      if (distMeters <= 55 || Math.abs(vIdx - commuterIdx) <= 2) {
        nextSignaled.delete(vehicleId);
        didChange = true;
        setToastMessage(`🎉 ${vehiclePlate} has arrived at your stop! Signal completed.`);
        setTimeout(() => setToastMessage(null), 4500);
        continue;
      }

      // 2. Condition: "or left behind by the jeep they signaled"
      const passedEastbound = tripDir === 'forward' && vIdx >= 147 && distMeters > 70;
      const passedWestbound = tripDir === 'return' && vIdx <= 127 && distMeters > 70;

      if (passedEastbound || passedWestbound) {
        nextSignaled.delete(vehicleId);
        didChange = true;
        setToastMessage(`⚠️ ${vehiclePlate} has passed your stop (left behind). Signal ended.`);
        setTimeout(() => setToastMessage(null), 4500);
        continue;
      }

      // Draw/update animated signal beam following authentic road curves (NEVER a fixed straight line)
      const startWpt = Math.min(vIdx, commuterIdx);
      const endWpt = Math.max(vIdx, commuterIdx);
      const slicedRoad = ROUTE_NV_ROAD_PATH.slice(startWpt, endWpt + 1);
      const roadBeam: [number, number][] = vIdx <= commuterIdx
        ? [vCoord, ...slicedRoad, commuterCoord]
        : [vCoord, ...slicedRoad.slice().reverse(), commuterCoord];

      if (mapInstanceRef.current) {
        if (signalLineRef.current) {
          signalLineRef.current.setLatLngs(roadBeam);
        } else {
          signalLineRef.current = L.polyline(roadBeam, {
            color: '#E11D48',
            weight: 4,
            dashArray: '6, 8',
            opacity: 0.9,
            className: 'signal-beam-pulse',
          }).addTo(mapInstanceRef.current);
        }
      }
    }

    if (didChange) {
      setSignaledVehicleIds(nextSignaled);
      try {
        localStorage.setItem('flowjeep_signaled_vehicle_ids', JSON.stringify(Array.from(nextSignaled)));
      } catch {}
      if (nextSignaled.size === 0 && signalLineRef.current && mapInstanceRef.current) {
        mapInstanceRef.current.removeLayer(signalLineRef.current);
        signalLineRef.current = null;
      }
    }
  }, [displayVehicles, activeFleet, pickupCoords?.lat, pickupCoords?.lng]);

  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    // 1. Dynamic Route Visualization: ALWAYS starts directly from the jeep logo
    if (displayVehicles.length > 0) {
      const activeVehicle = displayVehicles[0];
      const matchingRoute = MODERN_JEEPNEY_ROUTES.find(
        (r) => r.id === activeVehicle.routeId || r.routeCode === activeVehicle.routeCode
      );
      const roadGeometry: [number, number][] =
        matchingRoute?.path && matchingRoute.path.length > 0
          ? matchingRoute.path
          : [];

      if (roadGeometry && roadGeometry.length > 1) {
        const vCoord = activeVehicle.coord;

        // Find nearest index along roadGeometry to current vehicle position
        let nearestIdx = 0;
        let minDistSq = Infinity;
        for (let i = 0; i < roadGeometry.length; i++) {
          const pt = roadGeometry[i];
          const dLat = pt[0] - vCoord[0];
          const dLng = pt[1] - vCoord[1];
          const distSq = dLat * dLat + dLng * dLng;
          if (distSq < minDistSq) {
            minDistSq = distSq;
            nearestIdx = i;
          }
        }

        // Determine travel direction deterministically from vehicle telemetry or road heading fallback
        let isHeadingForward = true;
        if (activeVehicle.tripDirection) {
          isHeadingForward = activeVehicle.tripDirection !== 'return';
        } else {
          const nextIdx = Math.min(roadGeometry.length - 1, nearestIdx + 1);
          const prevIdx = Math.max(0, nearestIdx - 1);
          const fwdDLat = roadGeometry[nextIdx][0] - roadGeometry[prevIdx][0];
          const fwdDLng = roadGeometry[nextIdx][1] - roadGeometry[prevIdx][1];
          let roadHeading = Math.atan2(fwdDLng, fwdDLat) * (180 / Math.PI);
          if (roadHeading < 0) roadHeading += 360;

          const telHeading = activeVehicle.headingDegrees ?? 65;
          let diff = Math.abs(telHeading - roadHeading);
          if (diff > 180) diff = 360 - diff;
          isHeadingForward = diff < 90;
        }

        const nearestPt = roadGeometry[nearestIdx];
        const dLatM = (nearestPt[0] - vCoord[0]) * 111320;
        const dLngM = (nearestPt[1] - vCoord[1]) * 111320 * Math.cos((vCoord[0] * Math.PI) / 180);
        const distToRouteMeters = Math.sqrt(dLatM * dLatM + dLngM * dLngM);

        const renderPassengerPolyline = (pathCoords: [number, number][]) => {
          const sampledPath: [number, number][] = [];
          for (let i = 0; i < pathCoords.length; i += 3) {
            sampledPath.push(pathCoords[i]);
          }
          if (sampledPath[sampledPath.length - 1] !== pathCoords[pathCoords.length - 1]) {
            sampledPath.push(pathCoords[pathCoords.length - 1]);
          }

          if (!vehiclePathwayPolylineRef.current) {
            vehiclePathwayGlowRef.current = L.polyline(sampledPath, {
              color: '#800020',
              weight: 7,
              opacity: 0.18,
              lineCap: 'round',
              lineJoin: 'round',
            }).addTo(map);

            vehiclePathwayPolylineRef.current = L.polyline(sampledPath, {
              color: '#800020',
              weight: 4.5,
              opacity: 0.9,
              lineCap: 'round',
              lineJoin: 'round',
              dashArray: '10, 12',
            }).addTo(map);
          } else {
            vehiclePathwayPolylineRef.current.setLatLngs(sampledPath);
            vehiclePathwayGlowRef.current?.setLatLngs(sampledPath);
          }
        };

        if (distToRouteMeters <= 400) {
          let dynamicPath: [number, number][];
          if (isHeadingForward) {
            dynamicPath = [vCoord, ...roadGeometry.slice(nearestIdx + 1)];
          } else {
            dynamicPath = [vCoord, ...roadGeometry.slice(0, nearestIdx).reverse()];
          }
          renderPassengerPolyline(dynamicPath);
        } else {
          const targetEntry = isHeadingForward ? roadGeometry[0] : roadGeometry[roadGeometry.length - 1];
          const corridorRemainder = isHeadingForward ? roadGeometry : [...roadGeometry].reverse();

          fetchRoadApproachRoute(vCoord, targetEntry).then((approach) => {
            if (approach && approach.coords && approach.coords.length > 0) {
              const stitched = [...approach.coords, ...corridorRemainder];
              renderPassengerPolyline(stitched);
            } else {
              renderPassengerPolyline(corridorRemainder);
            }
          });
        }

        // Remove static full-corridor lines so the route line dynamically follows the vehicle
        if (routePolylineRef.current) {
          try { map.removeLayer(routePolylineRef.current); } catch {}
          routePolylineRef.current = null;
        }
        if (persistentCorridorRef.current) {
          try { map.removeLayer(persistentCorridorRef.current); } catch {}
          persistentCorridorRef.current = null;
        }
      }
    } else {
      if (vehiclePathwayPolylineRef.current) {
        map.removeLayer(vehiclePathwayPolylineRef.current);
        vehiclePathwayPolylineRef.current = null;
      }
      if (vehiclePathwayGlowRef.current) {
        map.removeLayer(vehiclePathwayGlowRef.current);
        vehiclePathwayGlowRef.current = null;
      }
    }

    // 2. Hardware-accelerated smooth vehicle marker tracking
    const activeIds = new Set(displayVehicles.map((v) => v.id));

    // Remove obsolete vehicle markers
    vehicleMarkersRef.current.forEach((marker, id) => {
      if (!activeIds.has(id)) {
        map.removeLayer(marker);
        vehicleMarkersRef.current.delete(id);
      }
    });

    displayVehicles.forEach((item) => {
      const isFull = item.occupiedSeats >= item.totalSeats;
      const traditionalJeepIconSvg = `
        <svg viewBox="0 0 44 40" width="34" height="31" fill="none" xmlns="http://www.w3.org/2000/svg">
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

      const vehicleIcon = L.divIcon({
        className: 'custom-jeep-marker',
        html: `
          <div class="relative flex flex-col items-center cursor-pointer select-none filter drop-shadow-md hover:scale-110 transition-transform">
            <div class="px-2 py-0.5 mb-0.5 bg-white border border-[#800020]/25 rounded-full shadow-xs flex items-center space-x-1.5 backdrop-blur-xs whitespace-nowrap">
              <span class="w-1.5 h-1.5 rounded-full ${isFull ? 'bg-red-500' : 'bg-[#800020] animate-pulse'}"></span>
              <span class="text-[9.5px] font-black text-slate-900 tracking-tight">${item.plateNumber}</span>
            </div>
            <div class="w-9 h-8 flex items-center justify-center">
              ${traditionalJeepIconSvg}
            </div>
          </div>
        `,
        iconSize: [60, 48],
        iconAnchor: [30, 46],
      });

      const popupContent = `
        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 6px 2px; min-width: 170px;">
          <div style="font-weight: 800; color: #800020; font-size: 14px; margin-bottom: 2px;">
            ${item.routeCode} &bull; ${item.plateNumber}
          </div>
          <div style="font-size: 11px; color: #64748b; margin-bottom: 6px;">
            ${item.routeName}
          </div>
          <div style="display: flex; align-items: center; justify-content: space-between; padding: 4px 8px; background: ${isFull ? '#fef2f2' : '#fdf2f4'}; border-radius: 8px; border: 1px solid ${isFull ? '#fecaca' : '#fbcfe8'};">
            <span style="font-size: 11.5px; font-weight: 700; color: ${isFull ? '#dc2626' : '#800020'};">
              ● ${item.occupiedSeats} / ${item.totalSeats} seats
            </span>
            <span style="font-size: 10px; color: #64748b;">
              ${isFull ? 'FULL' : `${item.totalSeats - item.occupiedSeats} left`}
            </span>
          </div>
          <div style="margin-top: 6px; font-size: 11px; color: #475569; font-weight: 600;">
            ETA: ~${item.etaMinutes} min (${item.distanceText})
          </div>
        </div>
      `;

      if (!item.coord || isNaN(item.coord[0]) || isNaN(item.coord[1])) return;
      const targetCoord: [number, number] = [item.coord[0], item.coord[1]];
      const existingMarker = vehicleMarkersRef.current.get(item.id);

      if (!existingMarker || !map.hasLayer(existingMarker)) {
        if (existingMarker) {
          try {
            map.removeLayer(existingMarker);
          } catch {
            // ignore
          }
        }
        // Create marker initially at target coordinate with top z-index
        const marker = L.marker(targetCoord, {
          icon: vehicleIcon,
          zIndexOffset: 1500,
        }).addTo(map);

        marker.bindPopup(popupContent);
        marker.on('click', () => {
          map.panTo(targetCoord, { animate: true, duration: 0.5 });
        });

        vehicleMarkersRef.current.set(item.id, marker);
      } else {
        // Ensure icon is current, on top, and smoothly tracking
        existingMarker.setLatLng(targetCoord);
        existingMarker.setIcon(vehicleIcon);
        existingMarker.setPopupContent(popupContent);
        existingMarker.setZIndexOffset(1500);
      }
    });
  }, [displayVehicles, pickupCoords?.lat, pickupCoords?.lng, destinationCoords?.lat, destinationCoords?.lng]);

  // Background online geocoding with Photon + Nominatim fallback (non-blocking)
  const triggerOnlineSearch = useCallback((trimmed: string) => {
    if (searchTimeoutRef.current) {
      clearTimeout(searchTimeoutRef.current);
    }
    if (abortControllerRef.current) {
      abortControllerRef.current.abort();
    }

    if (!trimmed || trimmed.length < 2) {
      setIsSearching(false);
      return;
    }

    setIsSearching(true);
    const controller = new AbortController();
    abortControllerRef.current = controller;

    searchTimeoutRef.current = setTimeout(async () => {
      try {
        // Fast OpenStreetMap-backed Photon query (sub-300ms, CORS open)
        const photonUrl = `https://photon.komoot.io/api/?q=${encodeURIComponent(
          trimmed
        )}&lat=14.65&lon=121.05&limit=8`;

        const res = await fetch(photonUrl, { signal: controller.signal });
        if (res.ok) {
          const data = await res.json();
          if (data.features && data.features.length > 0) {
            const onlinePlaces: TransitPlace[] = data.features.map((f: any) => {
              const p = f.properties || {};
              const title = p.name || p.street || 'Transit Point';
              const parts = [p.street, p.district, p.city, p.state].filter(Boolean);
              return {
                name: title,
                fullAddress: parts.join(', ') || 'Metro Manila, Philippines',
                lat: f.geometry.coordinates[1],
                lng: f.geometry.coordinates[0],
              };
            });

            // Merge local places + online places avoiding duplicates
            const local = searchLocalTransitPlaces(trimmed);
            const combined = [...local];
            for (const op of onlinePlaces) {
              const exists = combined.some(
                (c) =>
                  c.name.toLowerCase() === op.name.toLowerCase() ||
                  (Math.abs(c.lat - op.lat) < 0.001 && Math.abs(c.lng - op.lng) < 0.001)
              );
              if (!exists) {
                combined.push(op);
              }
            }
            setSearchResults(combined.slice(0, 10));
            setIsSearching(false);
            return;
          }
        }
      } catch (err: any) {
        if (err.name === 'AbortError') return;
      }

      // Fallback to Nominatim if Photon yields no results
      try {
        const query = `${trimmed} Metro Manila Philippines`;
        const res = await fetch(
          `https://nominatim.openstreetmap.org/search?format=json&q=${encodeURIComponent(query)}&limit=6&addressdetails=1`,
          { signal: controller.signal }
        );
        if (res.ok) {
          const data = await res.json();
          const parsed: TransitPlace[] = data.map((item: any) => {
            const parts = item.display_name.split(',');
            const title = item.name || parts[0] || 'Transit Point';
            const fullAddress = parts.slice(1, 4).join(',').trim();
            return {
              name: title,
              fullAddress: fullAddress || parts.slice(1).join(',').trim(),
              lat: parseFloat(item.lat),
              lng: parseFloat(item.lon),
            };
          });

          const local = searchLocalTransitPlaces(trimmed);
          const combined = [...local];
          for (const np of parsed) {
            const exists = combined.some(
              (c) =>
                c.name.toLowerCase() === np.name.toLowerCase() ||
                (Math.abs(c.lat - np.lat) < 0.001 && Math.abs(c.lng - np.lng) < 0.001)
            );
            if (!exists) {
              combined.push(np);
            }
          }
          setSearchResults(combined.slice(0, 10));
        }
      } catch (err: any) {
        if (err.name === 'AbortError') return;
      } finally {
        setIsSearching(false);
      }
    }, 200);
  }, []);

  // Instant Local Search + Multi-Source Online Autocomplete
  const handleQueryChange = (val: string, field: 'pickup' | 'destination') => {
    if (field === 'pickup') {
      setPickupInput(val);
    } else {
      setDestinationInput(val);
    }

    const trimmed = val.trim();
    if (!trimmed) {
      setSearchResults(POPULAR_TRANSIT_PLACES);
      setIsSearching(false);
      if (searchTimeoutRef.current) clearTimeout(searchTimeoutRef.current);
      if (abortControllerRef.current) abortControllerRef.current.abort();
      return;
    }

    // 1. Instant local search (0ms delay) - always immediately shows matching places!
    const localResults = searchLocalTransitPlaces(trimmed);
    if (localResults.length > 0) {
      setSearchResults(localResults);
    } else {
      setSearchResults(POPULAR_TRANSIT_PLACES.slice(0, 4));
    }

    // 2. Fetch live online points to expand/refine results
    triggerOnlineSearch(trimmed);
  };

  // Immediate places population upon focusing an input field
  const handleFocusField = (field: 'pickup' | 'destination') => {
    setIsSearchActive(true);
    setActiveField(field);

    const currentVal = field === 'pickup' ? pickupInput : destinationInput;
    const trimmed = currentVal.trim();

    if (!trimmed || trimmed.toLowerCase().startsWith('near ')) {
      setSearchResults(POPULAR_TRANSIT_PLACES);
    } else {
      const localMatches = searchLocalTransitPlaces(trimmed);
      setSearchResults(localMatches.length > 0 ? localMatches : POPULAR_TRANSIT_PLACES);
      triggerOnlineSearch(trimmed);
    }
  };

  const handleZoomIn = () => {
    if (!mapInstanceRef.current) return;
    mapInstanceRef.current.zoomIn();
  };

  const handleZoomOut = () => {
    if (!mapInstanceRef.current) return;
    mapInstanceRef.current.zoomOut();
  };

  const handleRecenter = () => {
    // 1. Immediately fly map to current user coordinates if already cached
    const map = mapInstanceRef.current;
    if (userCoordsRef.current && map) {
      map.flyTo([userCoordsRef.current.lat, userCoordsRef.current.lng], 16, {
        duration: 0.8,
      });
      handleSetPickupPointRef.current(
        userCoordsRef.current.lat,
        userCoordsRef.current.lng,
        'Current Location',
        false
      );
      showToast('Centered on your location');
    }
    // 2. Fetch fresh device GPS fix and ensure map centers on it
    requestDeviceGps(true, true);
  };

  const handleTabClick = (tab: 'home' | 'waiting' | 'forecast' | 'profile') => {
    setActiveTab(tab);
    onNavigateTab?.(tab);
  };

  // Re-invalidate map bounds and restore active pickup position when commuter returns to Home map view
  useEffect(() => {
    if (activeTab === 'home' && mapInstanceRef.current) {
      setTimeout(() => {
        mapInstanceRef.current?.invalidateSize();
        const activePt = pickupCoordsRef.current || pickupCoords;
        if (activePt && userMarkerRef.current) {
          userMarkerRef.current.setLatLng([activePt.lat, activePt.lng]);
        }
      }, 100);
    }
  }, [activeTab, pickupCoords]);

  // Ensure userMarker always reflects pickupCoords
  useEffect(() => {
    if (userMarkerRef.current && pickupCoords) {
      userMarkerRef.current.setLatLng([pickupCoords.lat, pickupCoords.lng]);
    }
  }, [pickupCoords?.lat, pickupCoords?.lng]);

  // Drag handle gesture handlers for the bottom sheet
  const handleTouchStart = (e: React.TouchEvent) => {
    touchStartYRef.current = e.touches[0].clientY;
  };

  const handleTouchMove = (e: React.TouchEvent) => {
    if (touchStartYRef.current === null) return;
    const currentY = e.touches[0].clientY;
    const deltaY = currentY - touchStartYRef.current;

    // Swiping down -> minimize
    if (deltaY > 40 && !isSheetMinimized) {
      setIsSheetMinimized(true);
      touchStartYRef.current = null;
    }
    // Swiping up -> expand
    else if (deltaY < -40 && isSheetMinimized) {
      setIsSheetMinimized(false);
      touchStartYRef.current = null;
    }
  };

  const handleTouchEnd = () => {
    touchStartYRef.current = null;
  };

  // Color helper based on active input field
  const isPickupActive = activeField === 'pickup';

  return (
    <div className="relative w-full h-full flex flex-col bg-slate-100 overflow-hidden select-none">
      {/* 1. Full-Screen Interactive Map Canvas */}
      <div ref={mapContainerRef} className="absolute inset-0 w-full h-full z-0" />

      {/* Home Map View */}
      {activeTab === 'home' && (
        <>
          {/* Snapped Stop Notification Toast */}
          {toastMessage && (
            <div className="fixed top-4 left-1/2 -translate-x-1/2 z-50 px-4 py-2 bg-slate-900/90 text-white text-xs font-semibold rounded-full shadow-lg backdrop-blur-xs flex items-center space-x-2 animate-in fade-in slide-in-from-top-2 duration-200">
              <span className="w-2 h-2 rounded-full bg-[#800020] animate-pulse" />
              <span>{toastMessage}</span>
            </div>
          )}

          {/* 2. Production Dual-Input Route Search Panel */}
          <div className="relative z-20 w-full px-4 pt-3 pointer-events-none">
        <div className="w-full bg-white/95 backdrop-blur-md rounded-2xl shadow-lg border border-slate-100/90 p-3.5 pointer-events-auto transition-all">
          {/* Top Row: Menu / Back + Route Visualizer + Two Controlled Inputs */}
          <div className="flex items-start space-x-3">
            {/* Action Icon: Hamburger or Back */}
            <button
              type="button"
              onClick={() => {
                if (isSearchActive) {
                  setIsSearchActive(false);
                  setSearchResults([]);
                } else {
                  setIsMenuOpen(true);
                  onOpenMenu?.();
                }
              }}
              className="p-2 mt-1 text-slate-700 hover:text-slate-900 active:bg-slate-100 rounded-xl transition-colors cursor-pointer shrink-0"
              aria-label={isSearchActive ? 'Close search' : 'Open navigation menu'}
            >
              {isSearchActive ? (
                <X className="w-5 h-5 text-slate-700" />
              ) : (
                <Menu className="w-5 h-5 text-slate-700" />
              )}
            </button>

            {/* FlowJeep Minimalist Vertical Route Connector */}
            <div className="flex flex-col items-center pt-2.5 pb-1 shrink-0">
              {/* Blue Pickup Node */}
              <div className="w-3.5 h-3.5 rounded-full bg-[#0288D1] border-2 border-white shadow-2xs"></div>
              {/* Minimalist dashed connector */}
              <div className="w-0.5 h-7 border-l-2 border-dashed border-slate-300 my-1"></div>
              {/* FlowJeep Maroon Destination Node (#800020) */}
              <div className="w-3.5 h-3.5 rounded-full bg-[#800020] border-2 border-white shadow-2xs"></div>
            </div>

            {/* Two Connected Input Fields */}
            <div className="flex-1 flex flex-col space-y-2">
              {/* Pickup Stop Controlled Input */}
              <div
                className={`relative flex items-center bg-slate-50 hover:bg-slate-100/80 focus-within:bg-white rounded-xl border px-3 py-1.5 transition-all ${
                  isSearchActive && isPickupActive
                    ? 'ring-2 ring-[#0288D1]/25 border-[#0288D1]'
                    : 'border-slate-200/80'
                }`}
              >
                <input
                  type="text"
                  value={pickupInput}
                  onFocus={() => handleFocusField('pickup')}
                  onChange={(e) => handleQueryChange(e.target.value, 'pickup')}
                  placeholder="Enter pickup stop or location"
                  className="w-full bg-transparent text-[13.5px] font-medium text-slate-800 placeholder:text-slate-400 outline-none pr-6 truncate"
                />
                {pickupInput && (
                  <button
                    type="button"
                    onClick={handleClearPickup}
                    className="absolute right-2 p-1 text-slate-400 hover:text-slate-600 rounded-full cursor-pointer transition-colors"
                    title="Clear pickup stop"
                    aria-label="Clear pickup stop"
                  >
                    <X className="w-3.5 h-3.5" />
                  </button>
                )}
              </div>

              {/* Destination Controlled Input */}
              <div
                className={`relative flex items-center bg-slate-50 hover:bg-slate-100/80 focus-within:bg-white rounded-xl border px-3 py-1.5 transition-all ${
                  isSearchActive && !isPickupActive
                    ? 'ring-2 ring-[#800020]/25 border-[#800020]'
                    : 'border-slate-200/80'
                }`}
              >
                <input
                  type="text"
                  value={destinationInput}
                  onFocus={() => handleFocusField('destination')}
                  onChange={(e) => handleQueryChange(e.target.value, 'destination')}
                  placeholder="Enter destination or street"
                  className="w-full bg-transparent text-[13.5px] font-medium text-slate-800 placeholder:text-slate-400 outline-none pr-6 truncate"
                />
                {destinationInput && (
                  <button
                    type="button"
                    onClick={handleClearDestination}
                    className="absolute right-2 p-1 text-slate-400 hover:text-slate-600 rounded-full cursor-pointer transition-colors"
                    title="Clear destination"
                    aria-label="Clear destination"
                  >
                    <X className="w-3.5 h-3.5" />
                  </button>
                )}
              </div>
            </div>
          </div>

          {/* Expandable Live Dynamic Search Autocomplete Panel */}
          {isSearchActive && (() => {
            const activeInput = (isPickupActive ? pickupInput : destinationInput).trim();
            const isDefaultOrEmpty =
              activeInput === '' || activeInput.toLowerCase().startsWith('near ');

            // If user is searching text, filter matching recents (exclude current location from destination search)
            const rawRecents = !isPickupActive
              ? recentLocations.filter(
                  (loc) =>
                    loc.name.toLowerCase() !== 'current location' &&
                    loc.name.toLowerCase() !== 'my current location' &&
                    loc.fullAddress.toLowerCase() !== 'current location'
                )
              : recentLocations;

            const matchingRecents = !isDefaultOrEmpty
              ? rawRecents.filter(
                  (loc) =>
                    loc.name.toLowerCase().includes(activeInput.toLowerCase()) ||
                    loc.fullAddress.toLowerCase().includes(activeInput.toLowerCase())
                )
              : rawRecents;

            return (
              <div className="mt-3 pt-3 border-t border-slate-100 max-h-[50vh] overflow-y-auto no-scrollbar space-y-3">
                {/* 1. RECENT PINS & AREAS SECTION */}
                {isDefaultOrEmpty && matchingRecents.length > 0 && (
                  <div>
                    <div className="flex items-center justify-between px-1.5 py-1 mb-1">
                      <div className="flex items-center space-x-1.5">
                        <Clock className={`w-3.5 h-3.5 ${isPickupActive ? 'text-[#0288D1]' : 'text-[#800020]'}`} />
                        <span className="text-[11px] font-semibold tracking-wider uppercase text-slate-500">
                          Recent Pins & Areas
                        </span>
                      </div>
                      <button
                        type="button"
                        onClick={handleClearRecents}
                        className="text-[10px] font-semibold text-slate-400 hover:text-rose-600 transition-colors cursor-pointer uppercase tracking-wider"
                      >
                        Clear
                      </button>
                    </div>

                    <div className="divide-y divide-slate-100 bg-slate-900/[0.025] rounded-xl overflow-hidden border border-slate-900/[0.06] shadow-2xs">
                      {matchingRecents.slice(0, 5).map((loc) => (
                        <button
                          key={loc.id}
                          type="button"
                          onClick={() => {
                            if (isPickupActive) {
                              handleSetPickupPoint(loc.lat, loc.lng, loc.name, true);
                              if (!destinationCoords) {
                                handleFocusField('destination');
                              } else {
                                setIsSearchActive(false);
                              }
                            } else {
                              handleSetDestinationPoint(loc.lat, loc.lng, loc.name, true);
                              setIsSearchActive(false);
                            }
                          }}
                          className="w-full px-2.5 py-2 flex items-start space-x-3 text-left hover:bg-slate-900/[0.03] rounded-lg cursor-pointer transition-colors group"
                        >
                          <div
                            className={`w-7 h-7 mt-0.5 rounded-full flex items-center justify-center shrink-0 transition-colors shadow-2xs ${
                              isPickupActive
                                ? 'bg-[#0288D1] text-white group-hover:bg-[#0277bd]'
                                : 'bg-[#800020] text-white group-hover:bg-[#6b001a]'
                            }`}
                          >
                            {loc.isPin ? <MapPin className="w-3.5 h-3.5" /> : <Clock className="w-3.5 h-3.5" />}
                          </div>
                          <div className="flex-1 overflow-hidden">
                            <div className="flex items-center space-x-2">
                              <p className="text-[13px] font-semibold text-slate-800 truncate leading-snug">
                                {loc.name}
                              </p>
                              <span
                                className={`text-[9.5px] font-extrabold px-1.5 py-0.5 rounded shrink-0 uppercase tracking-wider shadow-2xs ${
                                  loc.isPin
                                    ? 'bg-amber-500 text-slate-950'
                                    : 'bg-slate-800 text-white'
                                }`}
                              >
                                {loc.isPin ? 'Pinned' : 'Recent'}
                              </span>
                            </div>
                            <p className="text-[11px] text-slate-400 truncate mt-0.5">
                              {loc.fullAddress}
                            </p>
                          </div>
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {/* If searching actively and there are matching recents, show them on top */}
                {!isDefaultOrEmpty && matchingRecents.length > 0 && (
                  <div>
                    <div className="flex items-center space-x-1.5 px-1.5 py-1 mb-1">
                      <Clock className={`w-3.5 h-3.5 ${isPickupActive ? 'text-[#0288D1]' : 'text-[#800020]'}`} />
                      <span className="text-[11px] font-semibold tracking-wider uppercase text-slate-500">
                        Recent Matches
                      </span>
                    </div>
                    <div className="divide-y divide-slate-100 bg-slate-900/[0.025] rounded-xl overflow-hidden border border-slate-900/[0.06] mb-2 shadow-2xs">
                      {matchingRecents.slice(0, 3).map((loc) => (
                        <button
                          key={`match-${loc.id}`}
                          type="button"
                          onClick={() => {
                            if (isPickupActive) {
                              handleSetPickupPoint(loc.lat, loc.lng, loc.name, true);
                              if (!destinationCoords) {
                                handleFocusField('destination');
                              } else {
                                setIsSearchActive(false);
                              }
                            } else {
                              handleSetDestinationPoint(loc.lat, loc.lng, loc.name, true);
                              setIsSearchActive(false);
                            }
                          }}
                          className="w-full px-2.5 py-2 flex items-start space-x-3 text-left hover:bg-slate-900/[0.03] rounded-lg cursor-pointer transition-colors group"
                        >
                          <div
                            className={`w-7 h-7 mt-0.5 rounded-full flex items-center justify-center shrink-0 transition-colors shadow-2xs ${
                              isPickupActive
                                ? 'bg-[#0288D1] text-white group-hover:bg-[#0277bd]'
                                : 'bg-[#800020] text-white group-hover:bg-[#6b001a]'
                            }`}
                          >
                            <Clock className="w-3.5 h-3.5" />
                          </div>
                          <div className="flex-1 overflow-hidden">
                            <p className="text-[13px] font-semibold text-slate-800 truncate leading-snug">
                              {loc.name}
                            </p>
                            <p className="text-[11px] text-slate-400 truncate mt-0.5">
                              {loc.fullAddress}
                            </p>
                          </div>
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {/* 2. POPULAR STATIONS & TRANSIT HUBS SECTION / SEARCH RESULTS */}
                <div>
                  <div className="flex items-center justify-between px-1.5 py-1 mb-1">
                    <span className="text-[11px] font-semibold tracking-wider uppercase text-slate-500">
                      {isDefaultOrEmpty
                        ? 'Popular Stations & Transit Hubs'
                        : 'Matching Transit Corridors & Places'}
                    </span>
                    {isSearching && (
                      <div className="flex items-center space-x-1 text-slate-400">
                        <Loader2
                          className={`w-3.5 h-3.5 animate-spin ${
                            isPickupActive ? 'text-[#0288D1]' : 'text-[#800020]'
                          }`}
                        />
                        <span className="text-[10.5px]">Updating...</span>
                      </div>
                    )}
                  </div>

                  {/* Autocomplete Places List */}
                  {(() => {
                    const showCurrentLocationPickup =
                      isPickupActive &&
                      (isDefaultOrEmpty ||
                        'current location'.includes(activeInput.toLowerCase()) ||
                        'use current location'.includes(activeInput.toLowerCase()) ||
                        'my location'.includes(activeInput.toLowerCase()) ||
                        'near me'.includes(activeInput.toLowerCase()) ||
                        'gps'.includes(activeInput.toLowerCase()));

                    // Filter search results so destination/drop-off never contains 'current location'
                    const displaySearchResults = !isPickupActive
                      ? searchResults.filter(
                          (res) =>
                            res.name.toLowerCase() !== 'current location' &&
                            res.name.toLowerCase() !== 'my current location'
                        )
                      : searchResults;

                    if (displaySearchResults.length > 0 || showCurrentLocationPickup) {
                      return (
                        <div className="divide-y divide-slate-100">
                          {/* Current Location Option ONLY for Pickup Search */}
                          {showCurrentLocationPickup && (
                            <button
                              type="button"
                              onClick={() => {
                                if (userCoords) {
                                  handleSetPickupPoint(userCoords.lat, userCoords.lng, 'Current Location', true);
                                } else {
                                  requestDeviceGps(true, true);
                                }
                                if (!destinationCoords) {
                                  handleFocusField('destination');
                                } else {
                                  setIsSearchActive(false);
                                }
                              }}
                              className="w-full px-2.5 py-2.5 flex items-start space-x-3 text-left hover:bg-slate-900/[0.03] rounded-xl cursor-pointer transition-colors group"
                            >
                              <div className="w-7 h-7 mt-0.5 rounded-full flex items-center justify-center shrink-0 bg-[#0288D1] text-white shadow-2xs group-hover:bg-[#0277bd] transition-colors">
                                <Crosshair className="w-3.5 h-3.5" />
                              </div>
                              <div className="flex-1 overflow-hidden">
                                <div className="flex items-center space-x-2">
                                  <p className="text-[13px] font-bold text-slate-800 group-hover:text-[#0288D1] transition-colors truncate leading-snug">
                                    Current Location
                                  </p>
                                  <span className="text-[9.5px] font-bold px-1.5 py-0.5 rounded-full bg-[#0288D1] text-white shadow-2xs">
                                    GPS
                                  </span>
                                </div>
                                <p className="text-[11px] text-slate-500 truncate mt-0.5">
                                  {userCoords
                                    ? 'Use your detected GPS position on map'
                                    : 'Auto-detect nearest road corridor & passenger telemetry'}
                                </p>
                              </div>
                            </button>
                          )}

                          {displaySearchResults.map((res, i) => (
                            <button
                              key={`${res.name}-${res.lat}-${i}`}
                              type="button"
                              onClick={() => {
                                if (isPickupActive) {
                                  handleSetPickupPoint(res.lat, res.lng, res.name, true);
                                  if (!destinationCoords) {
                                    handleFocusField('destination');
                                  } else {
                                    setIsSearchActive(false);
                                  }
                                } else {
                                  handleSetDestinationPoint(res.lat, res.lng, res.name, true);
                                  setIsSearchActive(false);
                                }
                              }}
                              className="w-full px-2.5 py-2.5 flex items-start space-x-3 text-left hover:bg-slate-900/[0.03] rounded-xl cursor-pointer transition-colors group"
                            >
                              {/* Dynamic symbol color: Blue for pickup, Maroon for destination */}
                              <div
                                className={`w-7 h-7 mt-0.5 rounded-full flex items-center justify-center shrink-0 transition-colors shadow-2xs ${
                                  isPickupActive
                                    ? 'bg-[#0288D1] text-white group-hover:bg-[#0277bd]'
                                    : 'bg-[#800020] text-white group-hover:bg-[#6b001a]'
                                }`}
                              >
                                <MapPin className="w-3.5 h-3.5" />
                              </div>
                              <div className="flex-1 overflow-hidden">
                                <p className="text-[13px] font-semibold text-slate-800 truncate leading-snug">
                                  {res.name}
                                </p>
                                <p className="text-[11px] text-slate-400 truncate mt-0.5">
                                  {res.fullAddress}
                                </p>
                              </div>
                            </button>
                          ))}
                        </div>
                      );
                    }

                    if (isSearching) {
                      return (
                        <div className="py-6 flex flex-col items-center justify-center space-y-2 text-slate-400">
                          <Loader2
                            className={`w-5 h-5 animate-spin ${
                              isPickupActive ? 'text-[#0288D1]' : 'text-[#800020]'
                            }`}
                          />
                          <span className="text-xs font-medium">Searching transit corridors...</span>
                        </div>
                      );
                    }

                    if (matchingRecents.length === 0) {
                      return (
                        <div className="py-5 px-3 text-center">
                          <p className="text-[12.5px] font-medium text-slate-500">
                            No matching transit points found
                          </p>
                          <p className="text-[11px] text-slate-400 mt-1">
                            Try searching for a station (e.g., SM North, UST, Quiapo, Cubao, Philcoa)
                          </p>
                        </div>
                      );
                    }

                    return null;
                  })()}
                </div>
              </div>
            );
          })()}
        </div>
      </div>

      {/* 3. Floating Map Controls */}
      <div className="absolute right-4 top-1/2 -translate-y-16 z-10 flex flex-col space-y-2.5 pointer-events-auto">
        <button
          onClick={handleRecenter}
          disabled={isLocating}
          className={`w-11 h-11 bg-white hover:bg-slate-50 active:scale-95 text-slate-700 rounded-full shadow-md border border-slate-100 flex items-center justify-center transition-all cursor-pointer ${
            isLocating ? 'ring-2 ring-[#0288D1]' : ''
          }`}
          aria-label="Recenter on live passenger GPS"
          title="Recenter on Live GPS"
        >
          {isLocating ? (
            <Loader2 className="w-5 h-5 text-[#0288D1] animate-spin" />
          ) : (
            <Crosshair className={`w-5 h-5 ${userCoords ? 'text-[#0288D1]' : 'text-slate-600'}`} />
          )}
        </button>

        <div className="bg-white rounded-full shadow-md border border-slate-100 flex flex-col items-center overflow-hidden">
          <button
            onClick={handleZoomIn}
            className="w-11 h-10 hover:bg-slate-50 active:bg-slate-100 flex items-center justify-center text-slate-700 transition-colors border-b border-slate-100 cursor-pointer"
            aria-label="Zoom in"
            title="Zoom In"
          >
            <Plus className="w-4 h-4" />
          </button>
          <button
            onClick={handleZoomOut}
            className="w-11 h-10 hover:bg-slate-50 active:bg-slate-100 flex items-center justify-center text-slate-700 transition-colors cursor-pointer"
            aria-label="Zoom out"
            title="Zoom Out"
          >
            <Minus className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* 4. Interactive Draggable / Minimizable Bottom Sheet Drawer */}
      <div className="mt-auto relative z-10 w-full flex flex-col pointer-events-auto">
        <div
          onTouchStart={handleTouchStart}
          onTouchMove={handleTouchMove}
          onTouchEnd={handleTouchEnd}
          className="bg-white rounded-t-3xl shadow-[0_-4px_24px_rgba(0,0,0,0.08)] border-t border-slate-100 px-5 pt-2 pb-2.5 transition-all duration-300 ease-in-out"
        >
          {/* Centered Drag Handle Pill */}
          <div
            onClick={() => setIsSheetMinimized(!isSheetMinimized)}
            className="w-full py-1.5 flex justify-center cursor-grab active:cursor-grabbing"
            title={isSheetMinimized ? 'Expand drawer' : 'Minimize drawer'}
          >
            <div className="w-10 h-1.5 bg-slate-300 rounded-full hover:bg-slate-400 transition-colors" />
          </div>

          {/* Header Row: Title + 2 EN ROUTE + ~14 min + Collapse/Expand */}
          <div
            onClick={() => setIsSheetMinimized(!isSheetMinimized)}
            className="flex items-center justify-between py-1 cursor-pointer select-none gap-2"
          >
            <div className="flex items-center space-x-2 shrink-0">
              <h2 className="text-[15px] font-bold text-slate-900 tracking-tight whitespace-nowrap">
                Live Jeepneys
              </h2>
              <span className="flex items-center space-x-1.5 px-2.5 py-0.5 bg-[#800020] text-white rounded-full text-[10.5px] font-extrabold tracking-tight whitespace-nowrap shadow-2xs">
                <span className="w-1.5 h-1.5 rounded-full bg-white animate-pulse" />
                <span>{displayVehicles.length} EN ROUTE</span>
              </span>
            </div>

            <div className="flex items-center space-x-1.5 shrink-0">
              {displayVehicles.length > 0 && (
                <div className="flex items-center space-x-1 px-2.5 py-0.5 bg-slate-100 border border-slate-200 text-[#800020] rounded-full text-[11px] font-black whitespace-nowrap shadow-2xs">
                  <Clock className="w-3 h-3 text-[#800020]" />
                  <span>~{displayVehicles[0].etaMinutes} min</span>
                </div>
              )}
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  setIsSheetMinimized(!isSheetMinimized);
                }}
                className="w-6 h-6 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 flex items-center justify-center transition-colors cursor-pointer shrink-0"
                aria-label={isSheetMinimized ? 'Expand drawer' : 'Collapse drawer'}
              >
                <ChevronUp
                  className={`w-3.5 h-3.5 transition-transform duration-200 ${
                    isSheetMinimized ? 'rotate-180' : ''
                  }`}
                />
              </button>
            </div>
          </div>

          {/* Live Approaching Jeepney Cards */}
          {!isSheetMinimized && displayVehicles.length > 0 && (
            <div className="mt-2.5 space-y-2 max-h-48 overflow-y-auto no-scrollbar">
              {displayVehicles.map((jeep) => {
                const isFull = jeep.occupiedSeats >= jeep.totalSeats;
                const available = Math.max(0, jeep.totalSeats - jeep.occupiedSeats);
                return (
                                    <div
                    key={jeep.id}
                    onClick={() => {
                      if (mapInstanceRef.current && jeep.coord) {
                        mapInstanceRef.current.panTo([jeep.coord[0], jeep.coord[1]], {
                          animate: true,
                          duration: 0.5,
                        });
                      }
                    }}
                    className="p-3 bg-slate-50 hover:bg-slate-100/90 border border-slate-200/90 rounded-2xl flex items-center justify-between transition-colors cursor-pointer shadow-2xs"
                  >
                      <div>
                        <div className="flex items-center space-x-2">
                          <span className="text-[13px] font-bold text-slate-900 leading-tight">
                            {jeep.plateNumber}
                          </span>
                          <span className="text-[10.5px] text-slate-500 font-medium truncate max-w-[150px]">
                            {jeep.routeName}
                          </span>
                        </div>
                        <div className="flex items-center space-x-2 mt-1">
                          <span
                            className={`inline-flex items-center space-x-1 px-2 py-0.5 rounded-full text-[10.5px] font-bold ${
                              isFull
                                ? 'bg-red-50 text-red-600 border border-red-200'
                                : 'bg-[#800020]/[0.08] text-[#800020] border border-[#800020]/20'
                            }`}
                          >
                            <Users className="w-3 h-3" />
                            <span>
                              {jeep.occupiedSeats} / {jeep.totalSeats} seats
                            </span>
                          </span>
                          <span className="text-[10.5px] text-slate-400 font-medium">
                            {available > 0 ? `${available} left` : 'Full'}
                          </span>
                        </div>
                      </div>

                    <div className="text-right">
                      <div className="text-[13px] font-extrabold text-[#800020]">
                        ~{jeep.etaMinutes} min
                      </div>
                      <div className="text-[10.5px] text-slate-400 font-medium">
                        {jeep.distanceText}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}

          {/* Empty State when no jeepneys active */}
          {!isSheetMinimized && displayVehicles.length === 0 && (
            <div className="mt-2.5 p-3.5 bg-slate-50 border border-slate-200/80 rounded-2xl flex items-center space-x-3 text-slate-500">
              <div className="w-8 h-8 rounded-xl bg-slate-200/70 flex items-center justify-center shrink-0 text-slate-400">
                <Navigation className="w-4 h-4" />
              </div>
              <div className="text-left">
                <p className="text-[12.5px] font-bold text-slate-700">No jeepneys currently active</p>
                <p className="text-[11px] text-slate-400">Waiting for live fleet vehicles to broadcast GPS along this corridor</p>
              </div>
            </div>
          )}

          {/* Quick-Action: "I Am Waiting" Trigger Button with Flashing Beacon Toggle */}
          {!isSheetMinimized && (
            <div className="mt-2.5 w-full">
              <div
                onClick={() => {
                  if (!pickupCoords) {
                    if (userCoords) {
                      handleSetPickupPoint(userCoords.lat, userCoords.lng, 'My Current Location');
                    } else {
                      requestDeviceGps(true);
                    }
                  }
                  const nextState = !isWaitingFlashing;
                  setIsWaitingFlashing(nextState);
                  try {
                    if (nextState) {
                      localStorage.setItem('flowjeep_waiting_active', 'true');
                    } else {
                      localStorage.removeItem('flowjeep_waiting_active');
                    }
                  } catch {}

                  if (nextState) {
                    setToastMessage('Waiting signal active! Flashing your pin to approaching drivers.');
                    if (mapInstanceRef.current && pickupCoords) {
                      mapInstanceRef.current.panTo([pickupCoords.lat, pickupCoords.lng], {
                        animate: true,
                        duration: 0.6,
                      });
                    }
                  } else {
                    setToastMessage('Waiting broadcast ended.');
                  }
                  setTimeout(() => setToastMessage(null), 3500);
                }}
                className={`w-full rounded-2xl py-2.5 px-3.5 shadow-md flex items-center justify-between transition-all cursor-pointer select-none group ${
                  isWaitingFlashing
                    ? 'bg-gradient-to-r from-[#800020] via-rose-700 to-[#800020] border-2 border-rose-300 ring-4 ring-rose-500/20 text-white'
                    : 'bg-[#800020] hover:bg-[#6b001a] active:scale-[0.99] text-white'
                }`}
              >
                <div className="flex items-center space-x-2.5">
                  <div className={`w-7 h-7 rounded-xl flex items-center justify-center shrink-0 ${
                    isWaitingFlashing ? 'bg-white text-[#800020] shadow-sm' : 'bg-white/20 text-white'
                  }`}>
                    <Radio className={`w-3.5 h-3.5 ${isWaitingFlashing ? 'animate-pulse text-[#800020]' : 'text-white'}`} />
                  </div>
                  <div className="text-left">
                    <div className="text-[13px] font-extrabold leading-tight tracking-tight text-white">
                      <span>{isWaitingFlashing ? 'Waiting Signal Active' : 'I Am Waiting'}</span>
                    </div>
                    <div className="text-[10.5px] text-rose-200 font-medium">
                      {isWaitingFlashing
                        ? 'Pin is flashing to drivers • Tap to stop'
                        : displayVehicles.length > 0
                        ? `${displayVehicles.length} ${
                            displayVehicles.length === 1 ? 'Jeep' : 'Jeeps'
                          } Approaching Corridor`
                        : 'Signal approaching drivers on this route'}
                    </div>
                  </div>
                </div>

                <div className="flex items-center space-x-1.5">
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      setIsWaitingFlashing(true);
                      setActiveTab('waiting');
                      setDrawerActiveItem('Wait for a Jeep');
                    }}
                    className="flex items-center space-x-1 bg-white/20 hover:bg-white/30 px-2.5 py-1 rounded-full text-[10.5px] font-bold tracking-tight text-white transition-colors cursor-pointer"
                    title="View approaching fleet details"
                  >
                    <span>Feed</span>
                    <ChevronRight className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
      </>
    )}

    {/* 3. Forecast Screen View (replacing MAP navigation screen) */}
    {activeTab === 'forecast' && (
      <div className="relative z-20 flex-1 w-full overflow-hidden flex flex-col bg-slate-100">
        <ForecastScreen
          onOpenMenu={() => setIsMenuOpen(true)}
          currentUserCoords={userCoords || pickupCoords}
          userPickupName={pickupStopName}
        />
      </div>
    )}

    {/* 4. "I Am Waiting" Screen View (Replacing Routes screen) */}
    {activeTab === 'waiting' && (
      <WaitingScreen
        pickupCoords={pickupCoords}
        destinationCoords={destinationCoords}
        pickupStopName={pickupStopName}
        destinationName={destinationName}
        onOpenMenu={() => setIsMenuOpen(true)}
        onBackToHome={() => setActiveTab('home')}
        onChangeStop={() => {
          setActiveTab('home');
          setIsSearchActive(true);
        }}
        onTrackOnMap={(coord) => {
          setActiveTab('home');
          if (mapInstanceRef.current) {
            mapInstanceRef.current.panTo([coord[0], coord[1]], {
              animate: true,
              duration: 0.6,
            });
          }
        }}
        activeFleet={activeFleet}
        userCoords={userCoords}
        signaledVehicleIds={signaledVehicleIds}
        onToggleSignal={handleToggleSignalVehicle}
        onRequestGps={() => requestDeviceGps(true)}
      />
    )}

    {/* 5. Profile Screen View */}
    {activeTab === 'profile' && (
      <div className="relative z-20 flex-1 w-full overflow-hidden flex flex-col bg-slate-50">
        <header className="w-full px-5 pt-5 pb-2.5 flex items-center justify-between shrink-0">
          <div className="pl-1.5">
            <p className="text-[12px] text-slate-500 leading-tight">FlowJeep Account &amp; Preferences</p>
            <h1 className="text-base font-bold text-slate-900 leading-tight mt-0.5">
              Commuter Profile
            </h1>
          </div>
          <button
            type="button"
            onClick={() => setIsMenuOpen(true)}
            className="p-1.5 text-slate-700 hover:text-slate-900 active:bg-slate-100 rounded-xl transition-colors cursor-pointer"
            aria-label="Open menu"
          >
            <Menu className="w-5 h-5 text-slate-700" />
          </button>
        </header>
        <div className="flex-1 overflow-y-auto p-4 space-y-3">
          <div className="bg-white rounded-2xl border border-slate-200/80 p-5 shadow-2xs text-center">
            <div className="w-16 h-16 rounded-full bg-slate-800 text-white flex items-center justify-center mx-auto text-xl font-bold shadow-md">
              {user?.name ? user.name[0].toUpperCase() : (user?.isGuest ? 'G' : 'C')}
            </div>
            <h3 className="text-[16px] font-bold text-slate-900 mt-2.5">
              {user?.name || (user?.isGuest ? 'Guest Passenger' : 'Commuter')}
            </h3>
            <p className="text-[12px] text-slate-400">
              {user?.email || (user?.isGuest ? 'Guest Session' : 'No email linked')}
            </p>
            <div className="mt-4 pt-3 border-t border-slate-100 grid grid-cols-2 gap-2 text-left">
              <div className="bg-slate-900/[0.025] p-2.5 rounded-xl border border-slate-900/[0.06] shadow-2xs">
                <span className="text-[10px] uppercase tracking-wider text-slate-400 font-bold block">
                  Account Status
                </span>
                <span className="text-[12px] font-semibold text-[#007A37]">
                  {user?.isGuest ? 'Guest Access' : 'Active Passenger'}
                </span>
              </div>
              <div className="bg-slate-900/[0.025] p-2.5 rounded-xl border border-slate-900/[0.06] shadow-2xs">
                <span className="text-[10px] uppercase tracking-wider text-slate-400 font-bold block">
                  Corridor Telemetry
                </span>
                <span className="text-[12px] font-semibold text-[#0288D1]">
                  Connected
                </span>
              </div>
            </div>

            {onLogout && (
              <div className="mt-4 pt-3 border-t border-slate-100">
                <button
                  type="button"
                  onClick={onLogout}
                  className="w-full py-2.5 px-4 bg-red-50 hover:bg-red-100 text-[#800020] font-semibold text-[13px] rounded-xl transition-colors cursor-pointer"
                >
                  Log Out
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    )}

    {/* 6. Fixed Bottom Navigation Bar (Persistent across all tabs) */}
    <nav className="bg-white border-t border-slate-200/80 px-6 py-2.5 flex items-center justify-between shrink-0 z-30 shadow-xs">
      <button
        onClick={() => handleTabClick('home')}
        className={`flex flex-col items-center py-0.5 transition-colors cursor-pointer ${
          activeTab === 'home' ? 'text-[#800020]' : 'text-slate-400 hover:text-slate-600'
        }`}
      >
        <Home className="w-5 h-5" />
        <span className={`text-[11px] mt-1 ${activeTab === 'home' ? 'font-bold' : 'font-medium'}`}>Home</span>
      </button>

      <button
        onClick={() => handleTabClick('waiting')}
        className={`flex flex-col items-center py-0.5 transition-colors cursor-pointer ${
          activeTab === 'waiting' ? 'text-[#800020]' : 'text-slate-400 hover:text-slate-600'
        }`}
      >
        <Radio className={`w-5 h-5 ${activeTab === 'waiting' ? 'text-[#800020] animate-pulse' : ''}`} />
        <span className={`text-[11px] mt-1 ${activeTab === 'waiting' ? 'font-bold' : 'font-medium'}`}>
          I Am Waiting
        </span>
      </button>

      {/* Forecast Navigation Destination (Replaces MAP) */}
      <button
        onClick={() => handleTabClick('forecast')}
        className={`flex flex-col items-center py-0.5 transition-colors cursor-pointer ${
          activeTab === 'forecast' ? 'text-[#800020]' : 'text-slate-400 hover:text-slate-600'
        }`}
      >
        <TrendingUp className="w-5 h-5" />
        <span className={`text-[11px] mt-1 ${activeTab === 'forecast' ? 'font-bold' : 'font-medium'}`}>Forecast</span>
      </button>

      <button
        onClick={() => handleTabClick('profile')}
        className={`flex flex-col items-center py-0.5 transition-colors cursor-pointer ${
          activeTab === 'profile' ? 'text-[#800020]' : 'text-slate-400 hover:text-slate-600'
        }`}
      >
        <User className="w-5 h-5" />
        <span className={`text-[11px] mt-1 ${activeTab === 'profile' ? 'font-bold' : 'font-medium'}`}>Profile</span>
      </button>
    </nav>

    {/* 7. Navigation Side Drawer */}
    <NavigationDrawer
      isOpen={isMenuOpen}
      onClose={() => setIsMenuOpen(false)}
      activeItem={drawerActiveItem}
      user={user}
      side={activeTab === 'home' ? 'left' : 'right'}
      onSelectItem={(item) => {
        setDrawerActiveItem(item);
        if (item === 'Home') setActiveTab('home');
        if (item === 'Wait for a Jeep' || item === 'Waiting' || item === 'I Am Waiting') {
          setActiveTab('waiting');
        }
        if (item === 'Forecast' || item === 'Map') setActiveTab('forecast');
      }}
      onLogout={onLogout}
    />
  </div>
);
};
