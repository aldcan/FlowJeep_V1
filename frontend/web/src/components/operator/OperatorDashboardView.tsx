import React, { useState, useEffect, useMemo } from 'react';
import { Search, X, MapPin, Users, Gauge, ChevronRight, Activity, Radio, Navigation, Compass, ShieldCheck } from 'lucide-react';
import { FlowJeepUser } from '../../types/user';
import { JeepneyRecord, LiveTelemetryRecord, RouteRecord } from '../../types/database';
import { subscribeJeepneys, subscribeLiveTelemetry, getAllRoutes, subscribeWaitingCommuters } from '../../services/databaseService';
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
    id: 'JEEP-NCR-0482',
    plateNumber: 'NDL-8421',
    cooperative: 'MAVANODA Transport Cooperative',
    assignedRouteId: 'route-novaliches-valenzuela',
    currentDriverName: 'Kuya Carding Dimaculangan',
    model: 'Modern Isuzu QKR Euro-4',
    totalSeats: 22,
    standingAllowed: true,
    status: 'IN_SERVICE',
    currentLoad: 21,
    createdAt: Date.now() - 50000,
  },
];

export const OperatorDashboardView: React.FC<OperatorDashboardViewProps> = ({
  user,
  onSelectRoute,
  onSelectJeepney,
  onNavigateTab,
}) => {
  const [jeepneys, setJeepneys] = useState<JeepneyRecord[]>(DEFAULT_JEEPNEYS);
  const [telemetry, setTelemetry] = useState<Record<string, LiveTelemetryRecord>>({});
  const [routes, setRoutes] = useState<RouteRecord[]>([]);
  const [filterMode, setFilterMode] = useState<'all' | 'active' | 'inactive'>('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [now, setNow] = useState(Date.now());
  const [waitingCount, setWaitingCount] = useState<number>(0);

  // Keep a 5-second ticking clock to re-evaluate active/inactive status
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 5000);
    return () => clearInterval(timer);
  }, []);

  // Subscribe to routes
  useEffect(() => {
    getAllRoutes().then((r) => {
      if (r && r.length > 0) setRoutes(r);
    });
  }, []);

  // Real-time Jeepney Fleet Listener
  useEffect(() => {
    const unsubJeeps = subscribeJeepneys((list) => {
      setJeepneys((list && list.length > 0) ? list : DEFAULT_JEEPNEYS);
    });
    return () => unsubJeeps();
  }, []);

  // Real-time Telemetry Listener
  useEffect(() => {
    const unsubTelemetry = subscribeLiveTelemetry((records) => {
      const map: Record<string, LiveTelemetryRecord> = {};
      records.forEach((r) => {
        if (r.jeepneyId) map[r.jeepneyId] = r;
      });
      setTelemetry(map);
    });
    return () => unsubTelemetry();
  }, []);

  // Real-time Waiting Commuters Listener
  useEffect(() => {
    const unsubWaiting = subscribeWaitingCommuters((pings) => {
      setWaitingCount(pings.length);
    });
    return () => unsubWaiting();
  }, []);

  const isJeepneyLiveOnline = (j: JeepneyRecord) => {
    const t = telemetry[j.id];
    if (!t) return false;
    // Strict real hardware heartbeat: must not be offline and must have reported within last 60s
    if (t.isOnline === false) return false;
    if (t.lastUpdate && (now - t.lastUpdate) < 60000) return true;
    return false;
  };

  const activeCount = useMemo(() => {
    return jeepneys.filter(isJeepneyLiveOnline).length;
  }, [jeepneys, telemetry, now]);

  const inactiveCount = useMemo(() => {
    return Math.max(0, jeepneys.length - activeCount);
  }, [jeepneys, activeCount]);

  const totalCount = jeepneys.length;

  const totalOccupiedSeats = useMemo(() => {
    let sum = 0;
    jeepneys.forEach((j) => {
      const t = telemetry[j.id];
      const cap = j.totalSeats ?? 22;
      const raw = t?.occupiedSeats ?? t?.currentPassengerCount ?? j.currentLoad ?? 0;
      sum += Math.max(0, Math.min(cap, raw));
    });
    return sum;
  }, [jeepneys, telemetry]);

  const totalFleetCapacity = useMemo(() => {
    let sum = 0;
    jeepneys.forEach((j) => {
      sum += (j.totalSeats ?? 22);
    });
    return Math.max(sum, 1);
  }, [jeepneys]);

  const fleetUtilizationRate = Math.round((totalOccupiedSeats / totalFleetCapacity) * 100);

  const corridorSpeed = useMemo(() => {
    const onlineJeeps = jeepneys.filter(isJeepneyLiveOnline);
    if (onlineJeeps.length === 0) return 0;
    let sum = 0;
    onlineJeeps.forEach((j) => {
      const t = telemetry[j.id];
      sum += (t?.speedKmh || 0);
    });
    return Math.round(sum / onlineJeeps.length);
  }, [jeepneys, telemetry, now]);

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
    <div className="w-full flex-1 flex flex-col overflow-y-auto no-scrollbar bg-slate-50/60 pb-20 select-none font-sans">
      <div className="px-4 space-y-3.5 pt-4">
        {/* Operations Command Card */}
        <section className="w-full bg-gradient-to-br from-[#5a0016] via-[#800020] to-[#3a000e] text-white rounded-3xl p-4 shadow-lg shadow-[#800020]/20 border border-rose-900/40 relative overflow-hidden select-none">
          <div className="flex items-center justify-between pb-3 border-b border-white/15">
            <div className="flex items-center space-x-1.5">
              <Activity className="w-3.5 h-3.5 text-rose-300" />
              <span className="text-[11px] font-bold tracking-wider text-rose-200 uppercase">
                Operations Telemetry Hub
              </span>
            </div>
          </div>

          {/* 4 Multi-Metric Operations Tiles */}
          <div className="grid grid-cols-2 gap-2.5 pt-3">
            {/* Tile 1: Active Fleet Units */}
            <button
              type="button"
              onClick={() => setFilterMode((prev) => (prev === 'active' ? 'all' : 'active'))}
              className={`p-2.5 rounded-2xl bg-white/10 hover:bg-white/15 border text-left transition-all cursor-pointer ${
                filterMode === 'active' ? 'border-white bg-white/20 ring-2 ring-white/30' : 'border-white/10'
              }`}
            >
              <div className="flex items-center justify-between mb-1">
                <span className="text-[10px] font-medium text-rose-200 uppercase tracking-wider">
                  Active Units
                </span>
                <span className="w-2 h-2 rounded-full bg-rose-200 animate-pulse" />
              </div>
              <div className="text-xl font-black text-white leading-tight">
                {activeCount} <span className="text-xs font-semibold text-rose-200">/ {totalCount}</span>
              </div>
              <p className="text-[9.5px] text-rose-200 font-medium mt-0.5 truncate">
                {activeCount > 0 ? `${Math.round((activeCount / Math.max(1, totalCount)) * 100)}% In Service` : 'All Units Offline'}
              </p>
            </button>

            {/* Tile 2: Fleet Occupancy Rate */}
            <div className="p-2.5 rounded-2xl bg-white/10 border border-white/10 text-left">
              <div className="flex items-center justify-between mb-1">
                <span className="text-[10px] font-medium text-rose-200 uppercase tracking-wider">
                  Capacity Load
                </span>
                <Users className="w-3 h-3 text-rose-200" />
              </div>
              <div className="text-xl font-black text-white leading-tight">
                {fleetUtilizationRate}%
              </div>
              <p className="text-[9.5px] text-rose-200 font-medium mt-0.5 truncate">
                {totalOccupiedSeats} / {totalFleetCapacity} Seats Occupied
              </p>
            </div>

            {/* Tile 3: Real-Time Corridor Speed */}
            <div className="p-2.5 rounded-2xl bg-white/10 border border-white/10 text-left">
              <div className="flex items-center justify-between mb-1">
                <span className="text-[10px] font-medium text-rose-200 uppercase tracking-wider">
                  Corridor Speed
                </span>
                <Gauge className="w-3 h-3 text-rose-200" />
              </div>
              <div className="text-xl font-black text-white leading-tight">
                {corridorSpeed} <span className="text-xs font-semibold text-rose-200">km/h</span>
              </div>
              <p className="text-[9.5px] text-rose-200 font-medium mt-0.5 truncate">
                {activeCount > 0 ? 'Flow: Optimal Transit' : 'Corridor Standby / Parked'}
              </p>
            </div>

            {/* Tile 4: Passenger Demand Signals */}
            <div className="p-2.5 rounded-2xl bg-white/10 border border-white/10 text-left">
              <div className="flex items-center justify-between mb-1">
                <span className="text-[10px] font-medium text-rose-200 uppercase tracking-wider">
                  Waiting Demand
                </span>
                <Radio className="w-3 h-3 text-rose-200" />
              </div>
              <div className="text-xl font-black text-white leading-tight">
                {waitingCount} <span className="text-xs font-semibold text-rose-200">commuter{waitingCount === 1 ? '' : 's'}</span>
              </div>
              <p className="text-[9.5px] text-amber-300 font-medium mt-0.5 truncate">
                Signaling on Route NV
              </p>
            </div>
          </div>
        </section>

        {/* 3. Fleet Vehicle Roster & Controls */}
        <div className="space-y-2.5 pt-1">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xs font-bold text-slate-900 tracking-tight uppercase">
                Active Fleet Deployment ({filteredJeepneys.length})
              </h2>
              <p className="text-[10.5px] text-slate-500">
                Live vehicle hardware & driver tracking
              </p>
            </div>

            <div className="flex items-center space-x-1.5">
              {filterMode !== 'all' && (
                <button
                  type="button"
                  onClick={() => setFilterMode('all')}
                  className="text-[10.5px] font-bold text-[#800020] hover:underline cursor-pointer mr-1"
                >
                  Reset
                </button>
              )}
              <button
                type="button"
                onClick={() => {
                  setIsSearchOpen((prev) => !prev);
                  if (isSearchOpen) setSearchQuery('');
                }}
                className={`w-7 h-7 rounded-xl flex items-center justify-center transition-all cursor-pointer ${
                  isSearchOpen || searchQuery
                    ? 'bg-rose-50 text-[#800020]'
                    : 'bg-white border border-slate-200 text-slate-500 hover:text-slate-800'
                }`}
                title="Search fleet"
              >
                {isSearchOpen ? <X className="w-3.5 h-3.5 stroke-[2.5]" /> : <Search className="w-3.5 h-3.5" />}
              </button>
            </div>
          </div>

          {isSearchOpen && (
            <div className="relative animate-in fade-in duration-150">
              <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3 top-2.5 pointer-events-none" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search by plate, unit ID, model, driver..."
                className="w-full pl-8 pr-7 py-1.5 bg-white border border-slate-200 rounded-xl text-xs outline-none focus:border-[#800020] shadow-2xs"
                autoFocus
              />
              {searchQuery && (
                <button
                  type="button"
                  onClick={() => setSearchQuery('')}
                  className="absolute right-2.5 top-2 text-slate-400 hover:text-slate-600"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          )}

          {/* Expanded Rich Vehicle Details Cards */}
          <div className="space-y-3">
            {filteredJeepneys.length === 0 ? (
              <div className="p-6 bg-white border border-slate-200/80 rounded-2xl text-center text-slate-400 text-xs">
                No vehicles match your active filter.
              </div>
            ) : (
              filteredJeepneys.map((jp) => {
                const tel = telemetry[jp.id];
                const route = routes.find((r) => r.id === jp.assignedRouteId);
                const isOnline = isJeepneyLiveOnline(jp);
                const capacity = jp.totalSeats ?? 22;
                const rawOcc = tel?.occupiedSeats ?? tel?.currentPassengerCount ?? jp.currentLoad ?? 0;
                const occupancy = Math.max(0, Math.min(capacity, rawOcc));
                const loadPercent = Math.min(100, Math.round((occupancy / capacity) * 100));
                const speed = (isOnline && tel?.speedKmh) ? Math.round(tel.speedKmh) : 0;

                return (
                  <div
                    key={jp.id}
                    className="w-full bg-white border border-slate-200/90 rounded-2xl p-3.5 shadow-xs hover:border-slate-300 transition space-y-3"
                  >
                    {/* Header: Philippine Jeepney Logo + Plate Badge + Status */}
                    <div className="flex items-start justify-between gap-2">
                      <div className="flex items-center space-x-2.5 min-w-0">
                        {/* Authentic Philippine Jeepney Vector Icon */}
                        <div className="w-10 h-10 rounded-2xl bg-slate-50 border border-slate-200/80 flex items-center justify-center shrink-0 shadow-2xs">
                          <OperatorVanIcon className="w-6 h-6" />
                        </div>
                        <div className="min-w-0">
                          <div className="flex items-center space-x-1.5">
                            <h3 className="text-xs font-black font-mono tracking-tight text-slate-900">
                              {jp.plateNumber || 'NDL-8421'}
                            </h3>
                            <span className="text-[10px] text-slate-400 font-mono">
                              ({jp.id || 'JEEP-NCR-0482'})
                            </span>
                          </div>
                          <p className="text-[10.5px] text-slate-500 font-medium truncate">
                            {jp.model || 'Modern Isuzu QKR Euro-4'}
                          </p>
                        </div>
                      </div>

                      {/* Live Online / Offline Badge */}
                      {isOnline ? (
                        <span className="inline-flex items-center space-x-1 px-2 py-0.5 rounded-full bg-rose-50 border border-[#800020]/20 text-[10px] font-bold text-[#800020] shrink-0">
                          <span className="w-1.5 h-1.5 rounded-full bg-[#800020] animate-pulse" />
                          <span>LIVE ON ROAD</span>
                        </span>
                      ) : (
                        <span className="inline-flex items-center space-x-1 px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-[10px] font-bold text-slate-500 shrink-0">
                          <span className="w-1.5 h-1.5 rounded-full bg-slate-400" />
                          <span>OFFLINE / LAST LOCATION</span>
                        </span>
                      )}
                    </div>

                    {/* Driver, Cooperative, and Route Information */}
                    <div className="grid grid-cols-2 gap-2 text-[10.5px] bg-slate-50/80 rounded-xl p-2.5 border border-slate-100">
                      <div>
                        <span className="text-[9.5px] font-semibold text-slate-400 uppercase tracking-wider block">
                          Authorized Driver
                        </span>
                        <span className="font-bold text-slate-800 truncate block">
                          {jp.currentDriverName || 'Kuya Carding Dimaculangan'}
                        </span>
                        <span className="text-[9.5px] text-slate-500 truncate block">
                          {jp.cooperative || 'MAVANODA Cooperative'}
                        </span>
                      </div>

                      <div>
                        <span className="text-[9.5px] font-semibold text-slate-400 uppercase tracking-wider block">
                          Assigned Transit Route
                        </span>
                        <span className="font-bold text-slate-800 truncate block">
                          {route?.name || 'Route NV (Malinta ↔ Novaliches)'}
                        </span>
                        <span className="text-[9.5px] text-[#800020] font-semibold truncate block">
                          Bound: {tel?.boundTo || 'Novaliches Bayan Plaza'}
                        </span>
                      </div>
                    </div>

                    {/* Expanded Live Telemetry: Occupancy Bar + Speed + GPS */}
                    <div className="space-y-1.5 pt-0.5">
                      <div className="flex items-center justify-between text-[10.5px]">
                        <span className="font-semibold text-slate-700 flex items-center space-x-1">
                          <Users className="w-3 h-3 text-[#800020]" />
                          <span>Passenger Occupancy:</span>
                          <strong className="text-slate-900 font-mono">{occupancy}/{capacity} Seats</strong>
                        </span>
                        <span className="text-[10px] font-bold font-mono px-1.5 py-0.2 rounded bg-rose-50 text-[#800020] border border-rose-100">
                          {loadPercent}% Capacity ({capacity - occupancy} Free)
                        </span>
                      </div>

                      {/* Visual Load Progress Bar */}
                      <div className="w-full h-2 bg-slate-100 rounded-full overflow-hidden border border-slate-200/60">
                        <div
                          style={{ width: `${loadPercent}%` }}
                          className="h-full rounded-full transition-all duration-500 bg-[#800020]"
                        />
                      </div>

                      {/* Real-Time Micro Telemetry Row */}
                      <div className="grid grid-cols-3 gap-1.5 pt-1 text-[10px] font-mono text-slate-600">
                        <div className="bg-slate-50 border border-slate-100 rounded-lg p-1.5 text-center">
                          <span className="text-[9px] text-slate-400 block font-sans">Speed</span>
                          <strong className="text-slate-800">{isOnline ? `${speed} km/h` : '0 km/h'}</strong>
                        </div>
                        <div className="bg-slate-50 border border-slate-100 rounded-lg p-1.5 text-center">
                          <span className="text-[9px] text-slate-400 block font-sans">GPS Tracking</span>
                          <strong className={isOnline ? 'text-slate-800' : 'text-slate-500'}>
                            {isOnline ? 'Active Fix' : 'No Signal (Offline)'}
                          </strong>
                        </div>
                        <div className="bg-slate-50 border border-slate-100 rounded-lg p-1.5 text-center">
                          <span className="text-[9px] text-slate-400 block font-sans">Route Status</span>
                          <strong className={isOnline ? 'text-slate-800' : 'text-slate-500'}>
                            {isOnline ? 'In Service' : 'Off Duty / Parked'}
                          </strong>
                        </div>
                      </div>
                    </div>

                    {/* Operational Action Shortcuts */}
                    <div className="pt-1 flex items-center space-x-2">
                      <button
                        type="button"
                        onClick={() => {
                          if (onSelectJeepney) onSelectJeepney(jp.id, jp.assignedRouteId);
                          onNavigateTab('map');
                        }}
                        className="flex-1 py-2 px-3 rounded-xl bg-[#800020] hover:bg-[#6b001a] text-white text-[11px] font-bold flex items-center justify-center space-x-1.5 shadow-2xs transition cursor-pointer active:scale-[0.99]"
                      >
                        <Navigation className="w-3.5 h-3.5 rotate-45" />
                        <span>Track Live on Map</span>
                      </button>

                      <button
                        type="button"
                        onClick={() => onNavigateTab('map')}
                        className="py-2 px-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold flex items-center justify-center space-x-1 transition cursor-pointer"
                        title="View route corridor"
                      >
                        <Compass className="w-3.5 h-3.5 text-slate-500" />
                        <span>Corridor</span>
                      </button>
                    </div>
                  </div>
                );
              })
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
