import React, { useState, useEffect, useMemo } from 'react';
import { Moon, User, Search, X, MapPin, Users, Gauge, ChevronRight } from 'lucide-react';
import { FlowJeepUser } from '../../types/user';
import { JeepneyRecord, LiveTelemetryRecord, RouteRecord } from '../../types/database';
import { subscribeJeepneys, subscribeLiveTelemetry, getAllRoutes } from '../../services/databaseService';
import { OperatorVanIcon } from './OperatorLogo';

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

interface OperatorDashboardViewProps {
  user?: FlowJeepUser | null;
  onSelectRoute: (routeId: string) => void;
  onSelectJeepney?: (jeepneyId: string, routeId?: string) => void;
  onNavigateTab: (tab: 'dashboard' | 'routes' | 'map' | 'profile') => void;
}

const DEFAULT_JEEPNEYS: JeepneyRecord[] = [
  {
    id: 'MV-101',
    plateNumber: 'NVK-4821',
    cooperative: 'MAVANODA',
    assignedRouteId: 'route-malinta-novaliches',
    currentDriverName: 'Carding Dimaculangan',
    model: 'Isuzu Elf Traditional',
    totalSeats: 16,
    standingAllowed: true,
    status: 'IN_SERVICE',
    currentLoad: 12,
    createdAt: Date.now() - 100000,
  },
  {
    id: 'MV-102',
    plateNumber: 'TXY-9104',
    cooperative: 'MAVANODA',
    assignedRouteId: 'route-malinta-novaliches',
    currentDriverName: 'Danilo Reyes',
    model: 'Sarao Motors Traditional',
    totalSeats: 18,
    standingAllowed: true,
    status: 'IN_SERVICE',
    currentLoad: 18,
    createdAt: Date.now() - 200000,
  },
  {
    id: 'MV-103',
    plateNumber: 'ABN-3012',
    cooperative: 'MAVANODA',
    assignedRouteId: 'route-malinta-novaliches',
    currentDriverName: 'Rico Bautista',
    model: 'Mitsubishi Canter Traditional',
    totalSeats: 16,
    standingAllowed: false,
    status: 'IN_SERVICE',
    currentLoad: 8,
    createdAt: Date.now() - 300000,
  },
  {
    id: 'MV-104',
    plateNumber: 'WXZ-7743',
    cooperative: 'MAVANODA',
    assignedRouteId: 'route-malinta-novaliches',
    currentDriverName: 'Mang Benjie',
    model: 'Sarao Motors Traditional',
    totalSeats: 16,
    standingAllowed: false,
    status: 'MAINTENANCE',
    currentLoad: 0,
    createdAt: Date.now() - 400000,
  },
];

const DEFAULT_TELEMETRY: Record<string, LiveTelemetryRecord> = {
  'MV-101': {
    jeepneyId: 'MV-101',
    currentPassengerCount: 12,
    maxCapacity: 16,
    currentLatitude: 14.6937,
    currentLongitude: 120.9789,
    speedKmh: 24,
    heading: 85,
    isOnline: true,
    lastUpdate: Date.now() - 5000,
  },
  'MV-102': {
    jeepneyId: 'MV-102',
    currentPassengerCount: 18,
    maxCapacity: 18,
    currentLatitude: 14.7001,
    currentLongitude: 121.0112,
    speedKmh: 18,
    heading: 90,
    isOnline: true,
    lastUpdate: Date.now() - 8000,
  },
  'MV-103': {
    jeepneyId: 'MV-103',
    currentPassengerCount: 8,
    maxCapacity: 16,
    currentLatitude: 14.7088,
    currentLongitude: 121.0334,
    speedKmh: 31,
    heading: 265,
    isOnline: true,
    lastUpdate: Date.now() - 12000,
  },
};

export const OperatorDashboardView: React.FC<OperatorDashboardViewProps> = ({
  user,
  onSelectRoute,
  onSelectJeepney,
  onNavigateTab,
}) => {
  const [jeepneys, setJeepneys] = useState<JeepneyRecord[]>(DEFAULT_JEEPNEYS);
  const [telemetry, setTelemetry] = useState<Record<string, LiveTelemetryRecord>>(DEFAULT_TELEMETRY);
  const [routes, setRoutes] = useState<RouteRecord[]>([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [filterMode, setFilterMode] = useState<'all' | 'active' | 'inactive'>('all');
  const [now, setNow] = useState<number>(Date.now());

  // 10s heartbeat freshness ticker
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 10000);
    return () => clearInterval(timer);
  }, []);

  // Real-time subscription to jeepneys
  useEffect(() => {
    const unsubJeeps = subscribeJeepneys((list) => {
      setJeepneys((list && list.length > 0) ? list : DEFAULT_JEEPNEYS);
    });

    const unsubTel = subscribeLiveTelemetry((records) => {
      if (records && records.length > 0) {
        const map: Record<string, LiveTelemetryRecord> = {};
        records.forEach((r) => {
          if (r.jeepneyId) map[r.jeepneyId] = r;
        });
        setTelemetry(map);
      } else {
        setTelemetry(DEFAULT_TELEMETRY);
      }
    });

    getAllRoutes().then((r) => setRoutes(r || [])).catch(() => {});

    return () => {
      unsubJeeps();
      unsubTel();
    };
  }, []);

  // Live Online presence check: must be marked IN_SERVICE and streaming telemetry within last 60 seconds
  const isJeepneyLiveOnline = (j: JeepneyRecord) => {
    if (j.status !== 'IN_SERVICE') return false;
    const tel = telemetry[j.id];
    return Boolean(tel && tel.isOnline !== false && (now - (tel.lastUpdate || 0)) < 60000);
  };

  // Counts based on actual live hardware/telemetry presence
  const activeCount = useMemo(() => {
    return jeepneys.filter(isJeepneyLiveOnline).length;
  }, [jeepneys, telemetry, now]);

  const inactiveCount = useMemo(() => {
    return jeepneys.length - activeCount;
  }, [jeepneys, activeCount]);

  const totalCount = jeepneys.length;

  // Filtered Jeeps
  const filteredJeepneys = useMemo(() => {
    return jeepneys.filter((j) => {
      const isOnline = isJeepneyLiveOnline(j);
      if (filterMode === 'active' && !isOnline) return false;
      if (filterMode === 'inactive' && isOnline) return false;

      if (!searchQuery.trim()) return true;
      const q = searchQuery.toLowerCase().trim();
      return (
        j.plateNumber?.toLowerCase().includes(q) ||
        j.id?.toLowerCase().includes(q) ||
        j.model?.toLowerCase().includes(q) ||
        j.currentDriverName?.toLowerCase().includes(q) ||
        j.assignedRouteId?.toLowerCase().includes(q)
      );
    });
  }, [jeepneys, filterMode, searchQuery, telemetry, now]);

  return (
    <div className="w-full flex-1 flex flex-col overflow-y-auto no-scrollbar bg-slate-50/50 pb-24 select-none">
      {/* Top Greeting Header */}
      <div className="w-full px-5 pt-4 pb-3 flex items-center justify-between">
        <div className="flex items-center space-x-2.5">
          <div className="w-8 h-8 rounded-full bg-slate-100 flex items-center justify-center text-slate-600">
            <Moon className="w-4 h-4 text-slate-700" />
          </div>
          <div>
            <p className="text-[12px] text-slate-500 leading-tight">Good day,</p>
            <h1 className="text-base font-bold text-slate-900 leading-tight">
              {user?.name || 'Fleet Operator'}
            </h1>
          </div>
        </div>

        {/* Profile Avatar on Right */}
        <button
          onClick={() => onNavigateTab('profile')}
          className="w-9 h-9 rounded-full bg-slate-200 hover:bg-slate-300 border border-slate-300 flex items-center justify-center text-slate-600 transition cursor-pointer"
          title="Operator Settings"
        >
          <User className="w-5 h-5 text-slate-600" />
        </button>
      </div>

      <div className="px-5 space-y-4 pt-1">
        {/* Maroon Fleet Overview Banner Card (divided into Active, Inactive, and Total sections) */}
        <section className="w-full shrink-0 bg-gradient-to-r from-[#6b001a] via-[#800020] to-[#550014] text-white rounded-[24px] sm:rounded-[26px] p-3.5 sm:p-4 px-4 sm:px-6 relative overflow-hidden select-none shadow-md shadow-[#800020]/25">
          <div className="relative z-10 flex items-center justify-between w-full">
            {/* Section 1: Active Jeepneys */}
            <button
              type="button"
              onClick={() => setFilterMode((prev) => (prev === 'active' ? 'all' : 'active'))}
              className={`flex-1 min-w-0 flex flex-col justify-center text-left cursor-pointer transition-opacity ${
                filterMode === 'active' ? 'opacity-100 ring-1 ring-white/40 rounded-xl p-1 -m-1' : 'opacity-90 hover:opacity-100'
              }`}
            >
              <span className="text-[10px] sm:text-[11px] text-white/80 font-normal leading-none mb-1 whitespace-nowrap">
                Active
              </span>
              <div className="flex items-center gap-1.5 min-w-0">
                <span className="w-2 h-2 rounded-full bg-emerald-400 shrink-0 animate-pulse" />
                <h2 className="font-bold text-[clamp(1.1rem,4.5vw,1.35rem)] whitespace-nowrap tracking-tight text-white leading-tight">
                  {activeCount}
                </h2>
              </div>
            </button>

            {/* Vertical Divider 1 */}
            <div className="shrink-0 w-px h-8 sm:h-10 bg-white/20 mx-2 sm:mx-3" aria-hidden="true" />

            {/* Section 2: Inactive Jeepneys */}
            <button
              type="button"
              onClick={() => setFilterMode((prev) => (prev === 'inactive' ? 'all' : 'inactive'))}
              className={`flex-1 min-w-0 flex flex-col items-center justify-center text-center cursor-pointer transition-opacity ${
                filterMode === 'inactive' ? 'opacity-100 ring-1 ring-white/40 rounded-xl p-1 -m-1' : 'opacity-90 hover:opacity-100'
              }`}
            >
              <span className="text-[10px] sm:text-[11px] text-white/80 font-normal leading-none mb-1 whitespace-nowrap">
                Inactive
              </span>
              <div className="flex items-center gap-1.5 min-w-0">
                <span className="w-2 h-2 rounded-full bg-amber-400/80 shrink-0" />
                <h2 className="font-bold text-[clamp(1.1rem,4.5vw,1.35rem)] whitespace-nowrap tracking-tight text-white leading-tight">
                  {inactiveCount}
                </h2>
              </div>
            </button>

            {/* Vertical Divider 2 */}
            <div className="shrink-0 w-px h-8 sm:h-10 bg-white/20 mx-2 sm:mx-3" aria-hidden="true" />

            {/* Section 3: Total Fleet */}
            <button
              type="button"
              onClick={() => setFilterMode('all')}
              className={`flex-1 min-w-0 flex flex-col items-end text-right justify-center cursor-pointer transition-opacity ${
                filterMode === 'all' ? 'opacity-100' : 'opacity-90 hover:opacity-100'
              }`}
            >
              <span className="text-[10px] sm:text-[11px] text-white/80 font-normal leading-none mb-1 whitespace-nowrap">
                Total Fleet
              </span>
              <div className="flex items-center justify-end gap-1.5 min-w-0">
                <h2 className="font-bold text-[clamp(1.1rem,4.5vw,1.35rem)] whitespace-nowrap tracking-tight text-white leading-tight">
                  {totalCount}
                </h2>
              </div>
            </button>
          </div>
        </section>

        {/* Fleet Roster Header & Search */}
        <div className="space-y-2 pt-1">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-sm font-bold text-slate-900 tracking-tight">Jeepney Fleet</h2>
              <p className="text-[11px] text-slate-500">
                {filterMode === 'all'
                  ? `Showing all ${filteredJeepneys.length} units`
                  : filterMode === 'active'
                  ? `Showing active (${filteredJeepneys.length})`
                  : `Showing inactive (${filteredJeepneys.length})`}
              </p>
            </div>

            <div className="flex items-center space-x-2">
              {filterMode !== 'all' && (
                <button
                  type="button"
                  onClick={() => setFilterMode('all')}
                  className="text-[11px] font-semibold text-[#800020] hover:underline cursor-pointer"
                >
                  Reset
                </button>
              )}

              {/* Minimal Magnifying Glass Button */}
              <button
                type="button"
                onClick={() => {
                  setIsSearchOpen((prev) => !prev);
                  if (isSearchOpen) setSearchQuery('');
                }}
                className={`w-8 h-8 rounded-full flex items-center justify-center transition-all cursor-pointer ${
                  isSearchOpen || searchQuery
                    ? 'bg-rose-50 text-[#800020]'
                    : 'bg-white border border-slate-200 text-slate-500 hover:text-slate-800 hover:bg-slate-50'
                }`}
                title={isSearchOpen ? 'Close search' : 'Search vehicles'}
                aria-label="Search vehicles"
              >
                {isSearchOpen ? (
                  <X className="w-4 h-4 stroke-[2.5]" />
                ) : (
                  <Search className="w-4 h-4" />
                )}
              </button>
            </div>
          </div>

          {/* Expandable Search Input (only shown when search is open) */}
          {isSearchOpen && (
            <div className="relative w-full animate-in fade-in slide-in-from-top-1 duration-150">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="text"
                autoFocus
                placeholder="Search by plate, ID, driver..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-9 pr-8 py-2 bg-white border border-slate-200 rounded-xl text-xs outline-none focus:border-[#800020] shadow-2xs transition"
              />
              {searchQuery && (
                <button
                  type="button"
                  onClick={() => setSearchQuery('')}
                  className="absolute right-2.5 top-2.5 text-slate-400 hover:text-slate-600 cursor-pointer"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          )}
        </div>

        {/* List of Jeepneys */}
        <div className="space-y-2.5">
          {filteredJeepneys.length === 0 ? (
            <div className="p-6 bg-white border border-slate-200/80 rounded-2xl text-center text-slate-400 text-xs">
              No jeepneys match your filter.
            </div>
          ) : (
            filteredJeepneys.map((jp) => {
              const tel = telemetry[jp.id];
              const route = routes.find((r) => r.id === jp.assignedRouteId);
              const isOnline = isJeepneyLiveOnline(jp);
              const occupancy = tel?.occupiedSeats ?? 0;
              const capacity = jp.totalSeats || 22;

              return (
                <div
                  key={jp.id}
                  onClick={() => {
                    if (onSelectJeepney) {
                      onSelectJeepney(jp.id, jp.assignedRouteId);
                    } else if (jp.assignedRouteId) {
                      onSelectRoute(jp.assignedRouteId);
                    }
                  }}
                  className="w-full bg-white border border-slate-200/90 hover:border-rose-200 rounded-2xl p-3.5 shadow-2xs transition cursor-pointer active:scale-[0.99] space-y-2.5"
                >
                  {/* Top Row: Vehicle Plate + Status Badge */}
                  <div className="flex items-start justify-between">
                    <div className="flex items-center space-x-2.5">
                      <div className="w-9 h-9 rounded-xl bg-[#800020] shadow-xs flex items-center justify-center shrink-0">
                        <OperatorVanIcon
                          className="w-5 h-5"
                          color="white"
                        />
                      </div>
                      <div>
                        <div className="flex items-center space-x-1.5">
                          <h3 className="text-xs font-black font-mono tracking-tight text-slate-900">
                            {jp.plateNumber || jp.id}
                          </h3>
                          <span className="text-[10px] text-slate-400 font-mono">
                            {jp.id !== jp.plateNumber ? `(${jp.id})` : ''}
                          </span>
                        </div>
                        <p className="text-[10.5px] text-slate-500 leading-tight">
                          {jp.model || 'Modern PUV'}
                        </p>
                      </div>
                    </div>

                    {/* Status indicator without capsule shade */}
                    {isOnline ? (
                      <span className="inline-flex items-center space-x-1.5 text-[10px] font-bold text-emerald-700 leading-none">
                        <span className="relative flex h-2 w-2 shrink-0">
                          <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-500 opacity-75" />
                          <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-600" />
                        </span>
                        <span>LIVE ON ROAD</span>
                      </span>
                    ) : jp.status === 'IN_SERVICE' ? (
                      <span className="inline-flex items-center space-x-1.5 text-[10px] font-bold text-amber-600 leading-none">
                        <span className="w-2 h-2 rounded-full bg-amber-500 shrink-0" />
                        <span>STANDBY (OFFLINE)</span>
                      </span>
                    ) : (
                      <span className="inline-flex items-center space-x-1.5 text-[10px] font-bold text-slate-500 leading-none">
                        <span className="w-2 h-2 rounded-full bg-slate-400 shrink-0" />
                        <span>OFF DUTY</span>
                      </span>
                    )}
                  </div>

                  {/* Route & Driver Details */}
                  <div className="grid grid-cols-2 gap-2 text-[11px] pt-1 border-t border-slate-100">
                    <div className="flex items-center space-x-1.5 text-slate-600 truncate">
                      <MapPin className="w-3.5 h-3.5 text-[#800020] shrink-0" />
                      <span className="truncate font-medium">
                        {route ? `${route.routeCode || ''} ${route.name}` : jp.assignedRouteId || 'Unassigned'}
                      </span>
                    </div>

                    <div className="flex items-center space-x-1.5 text-slate-600 truncate justify-end">
                      <Users className="w-3.5 h-3.5 text-slate-400 shrink-0" />
                      <span className="truncate font-medium">
                        {jp.currentDriverName || 'No Driver'}
                      </span>
                    </div>
                  </div>

                  {/* Live Telemetry Bar if Online */}
                  {isOnline ? (
                    <div className="flex items-center justify-between text-[11px] pt-1.5 border-t border-slate-100 font-mono">
                      <span className="text-slate-500 flex items-center space-x-1">
                        <Users className="w-3 h-3 text-slate-400" />
                        <span className="font-semibold text-slate-800">{occupancy}</span>
                        <span className="text-slate-400">/{capacity} pax</span>
                      </span>

                      <span className="text-slate-500 flex items-center space-x-1">
                        <Gauge className="w-3 h-3 text-slate-400" />
                        <span className="font-semibold text-slate-800">
                          {tel?.speedKmh ? `${Math.round(tel.speedKmh)} km/h` : '0 km/h'}
                        </span>
                      </span>

                      <div className="flex items-center space-x-1 text-[#800020] text-[10.5px] font-sans font-bold">
                        <span>Track</span>
                        <ChevronRight className="w-3 h-3" />
                      </div>
                    </div>
                  ) : (
                    <div className="flex items-center justify-between text-[10.5px] pt-1.5 border-t border-slate-100 text-slate-500">
                      <span className="flex items-center space-x-1 truncate">
                        <MapPin className="w-3 h-3 text-amber-600 shrink-0" />
                        <span className="truncate">
                          Last seen: {tel?.lastUpdate ? formatRelativeTime(tel.lastUpdate) : jp.updatedAt ? formatRelativeTime(jp.updatedAt) : 'Offline'}
                        </span>
                      </span>
                      <div className="flex items-center space-x-1 text-amber-800 font-bold shrink-0 ml-2">
                        <span>Last Location</span>
                        <ChevronRight className="w-3 h-3 text-amber-700" />
                      </div>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
};
