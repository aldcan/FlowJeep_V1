import React, { useState, useEffect } from 'react';
import { ArrowLeft, ChevronRight, MapPin, Navigation, Clock, Users } from 'lucide-react';
import { StopCheckpoint } from './types';
import { subscribeLiveTelemetry } from '../../services/databaseService';
import { LiveTelemetryRecord } from '../../types/database';

interface OperatorLiveTrackingScreenProps {
  routeId?: string;
  onBack: () => void;
  onNavigateToPassengerLoad: (routeId: string) => void;
}

const ROUTE_NV_STOPS: StopCheckpoint[] = [
  {
    id: 'stop-malinta',
    name: 'Mavanoda Terminal (Malinta)',
    etaMinutes: 0,
    isPassed: true,
    passengerCount: 18,
    distanceKm: 0,
    lat: 14.6933,
    lng: 120.9670,
  },
  {
    id: 'stop-maysan',
    name: 'Jollibee Maysan',
    etaMinutes: 0,
    isPassed: true,
    passengerCount: 19,
    distanceKm: 1.4,
    lat: 14.6994,
    lng: 120.9788,
  },
  {
    id: 'stop-paso-de-blas',
    name: 'Paso de Blas / NLEX',
    etaMinutes: 2,
    isNext: true,
    passengerCount: 16,
    distanceKm: 3.1,
    lat: 14.7085,
    lng: 120.9930,
  },
  {
    id: 'stop-bagbaguin',
    name: 'MYA Furniture / Bagbaguin',
    etaMinutes: 5,
    passengerCount: 14,
    distanceKm: 4.5,
    lat: 14.7119,
    lng: 120.9936,
  },
  {
    id: 'stop-caybiga',
    name: 'Jollibee Caybiga',
    etaMinutes: 9,
    passengerCount: 12,
    distanceKm: 6.2,
    lat: 14.7195,
    lng: 121.0100,
  },
  {
    id: 'stop-novadeci',
    name: 'NOVADECI Convention Center',
    etaMinutes: 14,
    passengerCount: 8,
    distanceKm: 8.7,
    lat: 14.7217,
    lng: 121.0312,
  },
  {
    id: 'stop-novaliches-bayan',
    name: 'Novaliches Bayan Plaza / Market',
    etaMinutes: 20,
    passengerCount: 4,
    distanceKm: 10.6,
    lat: 14.7220,
    lng: 121.0392,
  },
];

export const OperatorLiveTrackingScreen: React.FC<OperatorLiveTrackingScreenProps> = ({
  routeId = 'route-novaliches-valenzuela',
  onBack,
  onNavigateToPassengerLoad,
}) => {
  const [viewMode, setViewMode] = useState<'map' | 'list'>('map');
  const [telemetry, setTelemetry] = useState<LiveTelemetryRecord | null>(null);

  useEffect(() => {
    const unsub = subscribeLiveTelemetry((records) => {
      const live = records.find(
        (r) => r.jeepneyId === 'JEEP-NCR-0482' || r.routeId === routeId || r.routeId === 'route-novaliches-valenzuela'
      );
      if (live) setTelemetry(live);
    });
    return () => unsub();
  }, [routeId]);

  const activePax = telemetry?.occupiedSeats ?? 6;
  const activeCap = telemetry?.capacityPct ?? 27;
  const isOnline = telemetry?.isOnline ?? true;

  return (
    <div className="w-full h-full flex flex-col justify-between bg-slate-50 text-slate-800 select-none overflow-hidden relative">
      {/* 1. Header with Back Arrow & Route Pill */}
      <div className="w-full px-4 pt-3.5 pb-2.5 bg-white border-b border-slate-100 flex items-center justify-between z-10 shrink-0">
        <div className="flex items-center space-x-3">
          <button
            type="button"
            onClick={onBack}
            className="w-8 h-8 rounded-full flex items-center justify-center hover:bg-slate-100 text-slate-700 cursor-pointer transition-colors"
          >
            <ArrowLeft className="w-5 h-5 stroke-[2.2]" />
          </button>
          <div>
            <div className="flex items-center space-x-2">
              <h1 className="text-base font-bold text-slate-900 leading-tight">Route NV</h1>
              <span className={`w-2 h-2 rounded-full ${isOnline ? 'bg-emerald-500 animate-pulse' : 'bg-slate-300'}`} />
            </div>
            <p className="text-[11px] font-medium text-slate-500 leading-tight">
              Novaliches – Valenzuela via Gen. Luis
            </p>
          </div>
        </div>

        {/* 2. Mode Toggle Pills: Map (maroon) vs List */}
        <div className="flex items-center bg-slate-100 p-0.5 rounded-full border border-slate-200/60">
          <button
            type="button"
            onClick={() => setViewMode('map')}
            className={`px-3 py-1 rounded-full text-[11px] font-bold transition-all duration-200 cursor-pointer ${
              viewMode === 'map'
                ? 'bg-[#800020] text-white shadow-xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            Map
          </button>
          <button
            type="button"
            onClick={() => setViewMode('list')}
            className={`px-3 py-1 rounded-full text-[11px] font-bold transition-all duration-200 cursor-pointer ${
              viewMode === 'list'
                ? 'bg-[#800020] text-white shadow-xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            List
          </button>
        </div>
      </div>

      {/* 3. Main View Area (Map or Checkpoint List) */}
      <div className="flex-1 w-full relative overflow-hidden bg-slate-100 flex flex-col">
        {viewMode === 'map' ? (
          /* Map Visualization View */
          <div className="w-full h-full relative overflow-hidden flex items-center justify-center">
            {/* SVG Interactive Transit Map Canvas */}
            <svg
              className="w-full h-full"
              viewBox="0 0 380 440"
              preserveAspectRatio="xMidYMid slice"
              xmlns="http://www.w3.org/2000/svg"
            >
              <defs>
                {/* Street grid pattern */}
                <pattern id="streetGrid" width="40" height="40" patternUnits="userSpaceOnUse">
                  <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#E2E8F0" strokeWidth="1" />
                </pattern>
                {/* Diagonal secondary avenues */}
                <pattern id="diagonalStreets" width="100" height="100" patternUnits="userSpaceOnUse">
                  <path d="M 0 0 L 100 100" fill="none" stroke="#EDF2F7" strokeWidth="2.5" />
                  <path d="M 100 0 L 0 100" fill="none" stroke="#EDF2F7" strokeWidth="1.5" />
                </pattern>
                {/* Glow filter for active vehicle */}
                <filter id="vehicleGlow" x="-50%" y="-50%" width="200%" height="200%">
                  <feGaussianBlur stdDeviation="4" result="blur" />
                  <feComposite in="SourceGraphic" in2="blur" operator="over" />
                </filter>
              </defs>

              {/* Map background fill */}
              <rect width="100%" height="100%" fill="#F8FAFC" />
              {/* City blocks & street grid */}
              <rect width="100%" height="100%" fill="url(#streetGrid)" />
              <rect width="100%" height="100%" fill="url(#diagonalStreets)" opacity="0.6" />

              {/* Route NV Maroon Polyline Corridor */}
              <path
                d="M 60 380 L 110 320 L 160 250 L 210 200 L 260 150 L 310 100 L 350 60"
                fill="none"
                stroke="#800020"
                strokeWidth="5"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
              {/* Route halo */}
              <path
                d="M 60 380 L 110 320 L 160 250 L 210 200 L 260 150 L 310 100 L 350 60"
                fill="none"
                stroke="#800020"
                strokeWidth="10"
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeOpacity="0.2"
              />

              {/* Checkpoint 1 (Malinta Terminal) */}
              <circle cx="60" cy="380" r="5" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="70" y="385" fontSize="9" fontWeight="bold" fill="#475569">Malinta</text>

              {/* Checkpoint 2 (Maysan) */}
              <circle cx="110" cy="320" r="4" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="120" y="324" fontSize="8" fontWeight="bold" fill="#64748B">Maysan</text>

              {/* Checkpoint 3 (Paso de Blas) */}
              <circle cx="160" cy="250" r="4" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="170" y="254" fontSize="8" fontWeight="bold" fill="#64748B">Paso de Blas</text>

              {/* ACTIVE VEHICLE: JEEP-NCR-0482 at Gen Luis / Bagbaguin */}
              <g transform="translate(210, 200)">
                {/* Outer pulsing ring */}
                <circle cx="0" cy="0" r="18" fill="#800020" fillOpacity="0.25">
                  <animate attributeName="r" values="14;24;14" dur="2s" repeatCount="indefinite" />
                  <animate
                    attributeName="fill-opacity"
                    values="0.35;0.05;0.35"
                    dur="2s"
                    repeatCount="indefinite"
                  />
                </circle>
                {/* Outer solid maroon circle with white border */}
                <circle cx="0" cy="0" r="12" fill="#800020" stroke="white" strokeWidth="3" />
                {/* Center dot */}
                <circle cx="0" cy="0" r="4.5" fill="white" />
              </g>

              {/* Checkpoint 5 (Caybiga) */}
              <circle cx="260" cy="150" r="4" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="270" y="154" fontSize="8" fontWeight="bold" fill="#64748B">Caybiga</text>

              {/* Checkpoint 6 (NOVADECI) */}
              <circle cx="310" cy="100" r="4" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="245" y="95" fontSize="8" fontWeight="bold" fill="#64748B">NOVADECI</text>

              {/* Checkpoint 7 (Novaliches Bayan Plaza) */}
              <circle cx="350" cy="60" r="5" fill="#800020" stroke="white" strokeWidth="1.5" />
              <text x="260" y="58" fontSize="9" fontWeight="bold" fill="#475569">Novaliches Bayan</text>

              {/* Compass / Location Indicator on Top Right */}
              <g transform="translate(340, 15)">
                <circle cx="16" cy="16" r="14" fill="white" stroke="#CBD5E1" strokeWidth="1" />
                <polygon points="16,8 19,18 16,16 13,18" fill="#800020" />
                <polygon points="16,24 19,18 16,16 13,18" fill="#94A3B8" />
              </g>
            </svg>
          </div>
        ) : (
          /* Checkpoint List Mode View */
          <div className="w-full h-full p-4 overflow-y-auto no-scrollbar space-y-2.5">
            <div className="flex items-center justify-between pb-1">
              <span className="text-xs font-bold text-slate-700 uppercase tracking-wider">
                Corridor Checkpoints (West to East)
              </span>
              <span className="text-[11px] font-semibold text-slate-500">
                {ROUTE_NV_STOPS.length} Waypoints
              </span>
            </div>

            {ROUTE_NV_STOPS.map((stop, index) => (
              <div
                key={stop.id}
                className={`p-3.5 rounded-2xl border transition-all duration-200 flex items-center justify-between ${
                  stop.isNext
                    ? 'bg-amber-50/70 border-amber-200/80 shadow-xs'
                    : stop.isPassed
                    ? 'bg-white border-slate-100 opacity-80'
                    : 'bg-white border-slate-100'
                }`}
              >
                <div className="flex items-center space-x-3">
                  <div
                    className={`w-7 h-7 rounded-full flex items-center justify-center font-bold text-xs ${
                      stop.isNext
                        ? 'bg-[#800020] text-white shadow-xs'
                        : stop.isPassed
                        ? 'bg-emerald-100 text-emerald-700'
                        : 'bg-slate-100 text-slate-500'
                    }`}
                  >
                    {index + 1}
                  </div>
                  <div>
                    <h3 className="text-xs font-bold text-slate-900">{stop.name}</h3>
                    <p className="text-[11px] text-slate-500">
                      {stop.distanceKm} km • {stop.lat.toFixed(4)}, {stop.lng.toFixed(4)}
                    </p>
                  </div>
                </div>

                <div className="text-right">
                  <div className="text-xs font-bold text-slate-800">
                    {stop.etaMinutes === 0 ? 'Passed' : `~${stop.etaMinutes} min`}
                  </div>
                  <div className="text-[10px] text-slate-400">
                    {stop.isNext ? 'Next Stop' : stop.isPassed ? 'Cleared' : 'Approaching'}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}

        {/* 4. Bottom Floating Card matching mockup design */}
        <div className="absolute bottom-3 inset-x-3 z-20">
          <div className="bg-white rounded-2xl p-4 shadow-lg border border-slate-100/80 flex flex-col space-y-3">
            {/* Top row: Unit badge, Plate number, Load Indicator */}
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-2.5">
                <div className="w-9 h-9 rounded-xl bg-slate-100 flex items-center justify-center text-[#800020]">
                  <Navigation className="w-5 h-5 fill-current stroke-none" />
                </div>
                <div>
                  <div className="flex items-center space-x-2">
                    <span className="text-xs font-extrabold text-slate-900">JEEP-NCR-0482</span>
                    <span className="text-[10px] px-1.5 py-0.5 rounded-md bg-slate-100 font-bold text-slate-600">
                      NDL-8421
                    </span>
                  </div>
                  <p className="text-[11px] font-medium text-slate-500">
                    Modern Isuzu QKR Euro-4 • 22 Seats
                  </p>
                </div>
              </div>

              {/* Real-time Occupancy Indicator */}
              <button
                type="button"
                onClick={() => onNavigateToPassengerLoad(routeId)}
                className="flex items-center space-x-1.5 px-3 py-1.5 rounded-full bg-slate-50 hover:bg-slate-100 border border-slate-200/60 transition-colors cursor-pointer"
              >
                <Users className="w-3.5 h-3.5 text-[#800020]" />
                <span className="text-xs font-bold text-slate-900">{activePax}/22 Pax</span>
                <span className="text-[10px] font-bold text-slate-500">({activeCap}%)</span>
                <ChevronRight className="w-3.5 h-3.5 text-slate-400" />
              </button>
            </div>

            {/* Bottom info row: Next stop ETA & Status */}
            <div className="flex items-center justify-between pt-2 border-t border-slate-100 text-xs">
              <div className="flex items-center space-x-1 text-slate-600">
                <MapPin className="w-3.5 h-3.5 text-[#800020]" />
                <span>Next: <strong>Paso de Blas / NLEX</strong></span>
              </div>
              <div className="flex items-center space-x-1 font-bold text-slate-800">
                <Clock className="w-3.5 h-3.5 text-slate-400" />
                <span>ETA ~2 mins</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
