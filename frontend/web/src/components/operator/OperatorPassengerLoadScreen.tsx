import React, { useState, useEffect } from 'react';
import { ArrowLeft, Users, ShieldAlert, ArrowRight, Activity, TrendingUp, Info } from 'lucide-react';
import { subscribeLiveTelemetry } from '../../services/databaseService';
import { LiveTelemetryRecord } from '../../types/database';

interface OperatorPassengerLoadScreenProps {
  routeId?: string;
  onBack: () => void;
}

export const OperatorPassengerLoadScreen: React.FC<OperatorPassengerLoadScreenProps> = ({
  routeId = 'route-novaliches-valenzuela',
  onBack,
}) => {
  const [telemetry, setTelemetry] = useState<LiveTelemetryRecord | null>(null);
  const [showAuditModal, setShowAuditModal] = useState(false);

  useEffect(() => {
    const unsub = subscribeLiveTelemetry((records) => {
      const live = records.find(
        (r) => r.jeepneyId === 'JEEP-NCR-0482' || r.routeId === routeId || r.routeId === 'route-novaliches-valenzuela'
      );
      if (live) setTelemetry(live);
    });
    return () => unsub();
  }, [routeId]);

  const totalSeats = 22;
  const occupiedSeats = telemetry?.occupiedSeats ?? 6;
  const rawLoadPct = telemetry?.capacityPct ?? Math.round((occupiedSeats / totalSeats) * 100);
  const loadPercentage = Math.max(5, Math.min(100, rawLoadPct));

  // Determine dynamic load category
  let statusBadge = 'Seats Available';
  let statusBadgeClass = 'bg-emerald-50 text-emerald-700 border-emerald-200';
  let strokeColor = '#10B981';

  if (loadPercentage >= 90) {
    statusBadge = 'Full / Standing';
    statusBadgeClass = 'bg-rose-50 text-[#800020] border-rose-200';
    strokeColor = '#800020';
  } else if (loadPercentage >= 65) {
    statusBadge = 'Near Max Load';
    statusBadgeClass = 'bg-amber-50 text-amber-700 border-amber-200';
    strokeColor = '#F59E0B';
  }

  // SVG Radial Gauge Calculations
  const radius = 64;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (loadPercentage / 100) * circumference;

  // Realistic hourly load trend along General Luis / Maysan corridor
  const hourlyLoads = [
    { time: '6 AM', pct: 60 },
    { time: '7 AM', pct: 88 },
    { time: '8 AM', pct: 95 },
    { time: '9 AM', pct: 68 },
    { time: '10 AM', pct: 52 },
    { time: '11 AM', pct: 45 },
    { time: '12 PM', pct: 62 },
  ];

  return (
    <div className="w-full h-full flex flex-col justify-between bg-white text-slate-800 select-none overflow-y-auto no-scrollbar pb-6 relative">
      {/* 1. Header with Back Arrow */}
      <div className="w-full px-4 pt-3.5 pb-2.5 bg-white border-b border-slate-100 flex items-center justify-between shrink-0">
        <div className="flex items-center space-x-3">
          <button
            type="button"
            onClick={onBack}
            className="w-8 h-8 rounded-full flex items-center justify-center hover:bg-slate-100 text-slate-700 cursor-pointer transition-colors"
          >
            <ArrowLeft className="w-5 h-5 stroke-[2.2]" />
          </button>
          <div>
            <h1 className="text-base font-bold text-slate-900 leading-tight">Route NV</h1>
            <p className="text-[11px] font-medium text-slate-500 leading-tight">
              Novaliches – Valenzuela via Gen. Luis
            </p>
          </div>
        </div>

        <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${statusBadgeClass}`}>
          {statusBadge}
        </span>
      </div>

      {/* Main Content Body */}
      <div className="flex-1 px-5 pt-3 space-y-6">
        {/* 2. Circular Radial Progress Gauge */}
        <div className="flex flex-col items-center justify-center pt-2">
          <div className="relative w-44 h-44 flex items-center justify-center">
            <svg className="w-full h-full -rotate-90 transform" viewBox="0 0 160 160">
              {/* Background circle track */}
              <circle
                cx="80"
                cy="80"
                r={radius}
                className="text-slate-100"
                strokeWidth="12"
                stroke="currentColor"
                fill="transparent"
              />
              {/* Animated Progress ring */}
              <circle
                cx="80"
                cy="80"
                r={radius}
                stroke={strokeColor}
                strokeWidth="12"
                strokeDasharray={circumference}
                strokeDashoffset={strokeDashoffset}
                strokeLinecap="round"
                fill="transparent"
                className="transition-all duration-1000 ease-out"
              />
            </svg>

            {/* Center Percentage Display */}
            <div className="absolute flex flex-col items-center justify-center text-center">
              <span className="text-4xl font-extrabold text-slate-900 tracking-tight">
                {loadPercentage}%
              </span>
              <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 mt-0.5">
                Current Load
              </span>
            </div>
          </div>

          <div className="flex items-center space-x-1.5 mt-2">
            <span className="text-xs font-bold text-slate-700">
              {occupiedSeats} of {totalSeats} Seats Occupied
            </span>
            <span className="text-[11px] text-slate-400">
              ({totalSeats - occupiedSeats} vacant)
            </span>
          </div>
        </div>

        {/* 3. Real-time Telemetry Metrics Grid */}
        <div className="grid grid-cols-2 gap-3">
          <div className="p-3.5 bg-slate-50/80 rounded-2xl border border-slate-100/90 flex flex-col justify-between">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-[11px] font-bold uppercase tracking-wider">Unit Assigned</span>
              <Activity className="w-3.5 h-3.5 text-[#800020]" />
            </div>
            <div className="text-sm font-extrabold text-slate-900">JEEP-NCR-0482</div>
            <div className="text-[10px] text-slate-500 mt-0.5">Plate: NDL-8421</div>
          </div>

          <div className="p-3.5 bg-slate-50/80 rounded-2xl border border-slate-100/90 flex flex-col justify-between">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-[11px] font-bold uppercase tracking-wider">AI Vision Sensor</span>
              <Users className="w-3.5 h-3.5 text-emerald-600" />
            </div>
            <div className="text-sm font-extrabold text-slate-900">YOLOv8 Dual-FSM</div>
            <div className="text-[10px] text-emerald-600 font-semibold mt-0.5">
              Verified in Real Time
            </div>
          </div>
        </div>

        {/* 4. Hourly Load Trend Bar Chart */}
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <h3 className="text-xs font-bold text-slate-900 uppercase tracking-wider flex items-center space-x-1.5">
              <TrendingUp className="w-3.5 h-3.5 text-[#800020]" />
              <span>Today's Corridor Load Profile</span>
            </h3>
            <span className="text-[10px] font-semibold text-slate-500">Peak: 8 AM (95%)</span>
          </div>

          <div className="bg-slate-50/70 p-4 rounded-2xl border border-slate-100 flex items-end justify-between h-36 pt-6">
            {hourlyLoads.map((item) => (
              <div key={item.time} className="flex flex-col items-center space-y-1.5 flex-1">
                <span className="text-[9px] font-bold text-slate-500">{item.pct}%</span>
                <div className="w-6 bg-slate-200/80 rounded-t-lg h-20 flex items-end overflow-hidden">
                  <div
                    className={`w-full rounded-t-lg transition-all duration-700 ${
                      item.pct >= 85
                        ? 'bg-[#800020]'
                        : item.pct >= 65
                        ? 'bg-amber-500'
                        : 'bg-emerald-500'
                    }`}
                    style={{ height: `${item.pct}%` }}
                  />
                </div>
                <span className="text-[10px] font-semibold text-slate-500">{item.time}</span>
              </div>
            ))}
          </div>
        </div>

        {/* 5. Doorway Vision Log / Audit Button */}
        <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200/60 flex items-center justify-between">
          <div className="flex items-center space-x-2.5">
            <Info className="w-4 h-4 text-slate-500" />
            <div>
              <div className="text-xs font-bold text-slate-900">Doorway Optical Sensor Audit</div>
              <div className="text-[10px] text-slate-500">
                In: {telemetry?.camEntryCount ?? 68} | Out: {telemetry?.camExitCount ?? 64}
              </div>
            </div>
          </div>
          <button
            type="button"
            onClick={() => setShowAuditModal(true)}
            className="text-[11px] font-bold text-[#800020] hover:underline cursor-pointer"
          >
            View Details
          </button>
        </div>
      </div>

      {/* Modal for Sensor Audit */}
      {showAuditModal && (
        <div className="fixed inset-0 z-50 bg-black/40 backdrop-blur-xs flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl max-w-sm w-full p-5 space-y-4 shadow-xl">
            <h4 className="text-sm font-bold text-slate-900">Doorway Verification Audit</h4>
            <p className="text-xs text-slate-600 leading-relaxed">
              Every passenger boarding or alighting event triggers an active-low dual infrared beam (E18-D80NK)
              and is confirmed with an AI-Thinker OV2640 snapshot analyzed via Ultralytics YOLOv8n.
            </p>
            <div className="bg-slate-50 rounded-xl p-3 text-xs space-y-1 font-mono text-slate-700">
              <div>Telemetry Node: JEEP-NCR-0482</div>
              <div>Route ID: route-novaliches-valenzuela</div>
              <div>Net Boarding Count: {occupiedSeats}</div>
              <div>Watchdog Status: Active</div>
            </div>
            <button
              type="button"
              onClick={() => setShowAuditModal(false)}
              className="w-full py-2.5 rounded-xl bg-[#800020] text-white text-xs font-bold hover:bg-[#660019] cursor-pointer"
            >
              Close
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
