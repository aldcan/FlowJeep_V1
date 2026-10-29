import React, { useState, useEffect } from 'react';
import { ArrowLeft, Plus, Minus, Crosshair, MapPin, Users, RefreshCw } from 'lucide-react';
import { DemandHotspot } from './types';
import { subscribeWaitingCommuters } from '../../services/databaseService';

interface OperatorDemandMapScreenProps {
  onBack: () => void;
}

const DEFAULT_CORRIDOR_HOTSPOTS: DemandHotspot[] = [
  {
    id: 'hotspot-novaliches',
    stopName: 'Novaliches Bayan Plaza / Market',
    waitingCount: 14,
    demandLevel: 'high',
    lat: 14.7220,
    lng: 121.0392,
    lastUpdated: '1 min ago',
  },
  {
    id: 'hotspot-novadeci',
    stopName: 'NOVADECI Convention Center / Capri',
    waitingCount: 9,
    demandLevel: 'medium',
    lat: 14.7217,
    lng: 121.0312,
    lastUpdated: 'Just now',
  },
  {
    id: 'hotspot-caybiga',
    stopName: 'Jollibee Caybiga / Gen. Luis',
    waitingCount: 12,
    demandLevel: 'high',
    lat: 14.7195,
    lng: 121.0100,
    lastUpdated: '2 mins ago',
  },
  {
    id: 'hotspot-paso-de-blas',
    stopName: 'Paso de Blas / NLEX Interchange',
    waitingCount: 8,
    demandLevel: 'medium',
    lat: 14.7085,
    lng: 120.9930,
    lastUpdated: '3 mins ago',
  },
  {
    id: 'hotspot-malinta',
    stopName: 'Mavanoda Terminal (Malinta, Valenzuela)',
    waitingCount: 6,
    demandLevel: 'low',
    lat: 14.6933,
    lng: 120.9670,
    lastUpdated: '4 mins ago',
  },
];

export const OperatorDemandMapScreen: React.FC<OperatorDemandMapScreenProps> = ({ onBack }) => {
  const [zoomLevel, setZoomLevel] = useState<'out' | 'in'>('in');
  const [hotspots, setHotspots] = useState<DemandHotspot[]>(DEFAULT_CORRIDOR_HOTSPOTS);
  const [activeHotspot, setActiveHotspot] = useState<DemandHotspot>(DEFAULT_CORRIDOR_HOTSPOTS[0]);

  // Subscribe to live Firebase /waiting_commuters to adjust counts dynamically
  useEffect(() => {
    const unsub = subscribeWaitingCommuters((records) => {
      if (records && records.length > 0) {
        // Synthesize dynamic counts based on live commuter broadcasts
        const updated = DEFAULT_CORRIDOR_HOTSPOTS.map((h) => {
          const nearCount = records.filter((r) => {
            const dLat = Math.abs(r.lat - h.lat);
            const dLng = Math.abs(r.lng - h.lng);
            return dLat < 0.015 && dLng < 0.015;
          }).length;
          const total = h.waitingCount + nearCount;
          return {
            ...h,
            waitingCount: total,
            demandLevel: total >= 12 ? ('high' as const) : total >= 8 ? ('medium' as const) : ('low' as const),
          };
        });
        setHotspots(updated);
        setActiveHotspot(updated[0]);
      }
    });
    return () => unsub();
  }, []);

  const totalWaiting = hotspots.reduce((acc, h) => acc + h.waitingCount, 0);

  return (
    <div className="w-full h-full flex flex-col justify-between bg-slate-100 text-slate-800 select-none overflow-hidden relative">
      {/* 1. Header with Back Arrow and Route Title */}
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
            <h1 className="text-base font-bold text-slate-900 leading-tight">Demand Heatmap</h1>
            <p className="text-[11px] font-medium text-slate-500 leading-tight">
              Route NV: Novaliches – Valenzuela
            </p>
          </div>
        </div>

        {/* View Zoom Toggle Pill: Zoomed Out vs Zoomed In */}
        <div className="flex items-center bg-slate-100 p-0.5 rounded-full border border-slate-200/60">
          <button
            type="button"
            onClick={() => setZoomLevel('out')}
            className={`px-3 py-1 rounded-full text-[11px] font-bold transition-all duration-200 cursor-pointer ${
              zoomLevel === 'out'
                ? 'bg-[#800020] text-white shadow-xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            Overview
          </button>
          <button
            type="button"
            onClick={() => setZoomLevel('in')}
            className={`px-3 py-1 rounded-full text-[11px] font-bold transition-all duration-200 cursor-pointer ${
              zoomLevel === 'in'
                ? 'bg-[#800020] text-white shadow-xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            Corridor
          </button>
        </div>
      </div>

      {/* 2. Interactive SVG Map Canvas */}
      <div className="flex-1 w-full relative overflow-hidden bg-slate-100 flex items-center justify-center">
        <svg
          className="w-full h-full"
          viewBox="0 0 400 480"
          preserveAspectRatio="xMidYMid slice"
          xmlns="http://www.w3.org/2000/svg"
        >
          <defs>
            {/* Street Grid pattern */}
            <pattern id="demandStreetGrid" width="40" height="40" patternUnits="userSpaceOnUse">
              <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#E2E8F0" strokeWidth="1" />
            </pattern>
            {/* Soft Radial Heat Glow Gradient for High Demand */}
            <radialGradient id="heatGlowHigh" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#800020" stopOpacity="0.55" />
              <stop offset="60%" stopColor="#E31B23" stopOpacity="0.25" />
              <stop offset="100%" stopColor="#E31B23" stopOpacity="0" />
            </radialGradient>
            {/* Soft Radial Heat Glow Gradient for Medium Demand */}
            <radialGradient id="heatGlowMedium" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#F59E0B" stopOpacity="0.45" />
              <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
            </radialGradient>
          </defs>

          {/* Map background fill */}
          <rect width="100%" height="100%" fill="#F8FAFC" />
          <rect width="100%" height="100%" fill="url(#demandStreetGrid)" />

          {/* Corridor Road Polyline */}
          <path
            d="M 60 410 L 120 340 L 180 270 L 240 200 L 300 130 L 350 70"
            fill="none"
            stroke="#CBD5E1"
            strokeWidth="6"
            strokeLinecap="round"
            strokeLinejoin="round"
          />

          {/* Hotspot 1: Malinta */}
          <circle cx="60" cy="410" r="28" fill="url(#heatGlowMedium)" />
          <circle cx="60" cy="410" r="8" fill="#F59E0B" stroke="white" strokeWidth="2" />

          {/* Hotspot 2: Paso de Blas */}
          <circle cx="180" cy="270" r="34" fill="url(#heatGlowMedium)" />
          <circle cx="180" cy="270" r="10" fill="#F59E0B" stroke="white" strokeWidth="2" />

          {/* Hotspot 3: Caybiga (High) */}
          <circle cx="240" cy="200" r="42" fill="url(#heatGlowHigh)" />
          <circle cx="240" cy="200" r="12" fill="#800020" stroke="white" strokeWidth="2.5" />

          {/* Hotspot 4: Novaliches Bayan (High) */}
          <circle cx="350" cy="70" r="50" fill="url(#heatGlowHigh)" />
          <circle cx="350" cy="70" r="14" fill="#800020" stroke="white" strokeWidth="3" />

          {/* Callout Badge for Selected Hotspot */}
          <g transform="translate(240, 140)">
            <rect
              x="-65"
              y="-28"
              width="130"
              height="28"
              rx="14"
              fill="white"
              stroke="#E2E8F0"
              strokeWidth="1"
              filter="drop-shadow(0 2px 4px rgba(0,0,0,0.08))"
            />
            <text x="0" y="-10" textAnchor="middle" fontSize="10" fontWeight="bold" fill="#800020">
              High Demand ({activeHotspot.waitingCount} people)
            </text>
            <polygon points="0,0 -5,-5 5,-5" fill="white" />
          </g>
        </svg>

        {/* Floating Zoom / Recenter Buttons on Right */}
        <div className="absolute right-4 top-4 flex flex-col space-y-2 z-10">
          <button
            type="button"
            onClick={() => setZoomLevel('in')}
            className="w-9 h-9 rounded-xl bg-white shadow-md border border-slate-200/80 flex items-center justify-center text-slate-700 hover:bg-slate-50 cursor-pointer"
          >
            <Plus className="w-4 h-4 stroke-[2.5]" />
          </button>
          <button
            type="button"
            onClick={() => setZoomLevel('out')}
            className="w-9 h-9 rounded-xl bg-white shadow-md border border-slate-200/80 flex items-center justify-center text-slate-700 hover:bg-slate-50 cursor-pointer"
          >
            <Minus className="w-4 h-4 stroke-[2.5]" />
          </button>
          <button
            type="button"
            onClick={() => setActiveHotspot(hotspots[0])}
            className="w-9 h-9 rounded-xl bg-white shadow-md border border-slate-200/80 flex items-center justify-center text-[#800020] hover:bg-slate-50 cursor-pointer"
          >
            <Crosshair className="w-4 h-4 stroke-[2.5]" />
          </button>
        </div>

        {/* 3. Bottom Hotspot Summary Carousel Card */}
        <div className="absolute bottom-3 inset-x-3 z-20">
          <div className="bg-white rounded-2xl p-4 shadow-lg border border-slate-100 flex flex-col space-y-3">
            <div className="flex items-center justify-between">
              <div>
                <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">
                  Active Congestion Cluster
                </span>
                <h3 className="text-sm font-extrabold text-slate-900 leading-tight">
                  {activeHotspot.stopName}
                </h3>
              </div>
              <div className="text-right">
                <span className="text-base font-extrabold text-[#800020]">
                  {activeHotspot.waitingCount} Commuters
                </span>
                <div className="text-[10px] font-semibold text-slate-500">
                  Total Corridor: {totalWaiting}
                </div>
              </div>
            </div>

            {/* Quick-switch Hotspot Chips */}
            <div className="flex space-x-2 overflow-x-auto no-scrollbar pt-1">
              {hotspots.map((h) => (
                <button
                  key={h.id}
                  type="button"
                  onClick={() => setActiveHotspot(h)}
                  className={`px-3 py-1.5 rounded-xl text-xs font-bold whitespace-nowrap transition-colors cursor-pointer shrink-0 ${
                    activeHotspot.id === h.id
                      ? 'bg-[#800020] text-white shadow-xs'
                      : 'bg-slate-100 text-slate-700 hover:bg-slate-200/70'
                  }`}
                >
                  {h.stopName.split('/')[0].trim()} ({h.waitingCount})
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
