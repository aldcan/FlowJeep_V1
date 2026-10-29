import React, { useState } from 'react';
import { Home, Map as MapIcon, BarChart2, User, Users } from 'lucide-react';
import { FlowJeepUser } from '../types/user';
import { OperatorDashboardView } from './operator/OperatorDashboardView';
import { OperatorMapScreen } from './operator/OperatorMapScreen';
import { OperatorLiveTrackingView } from './operator/OperatorLiveTrackingView';
import { OperatorPassengerLoadView } from './operator/OperatorPassengerLoadView';
import { OperatorDemandMapView } from './operator/OperatorDemandMapView';
import { OperatorSettingsView } from './operator/OperatorSettingsView';
import { OperatorSplashScreen } from './operator/OperatorSplashScreen';
import { ForecastScreen } from './forecast/ForecastScreen';
import { OperatorAccountManagementScreen } from './operator/OperatorAccountManagementScreen';

interface OperatorInterfaceProps {
  user?: FlowJeepUser | null;
  onLogout?: () => void;
  initialTab?: OperatorTab;
  initialSubView?: OperatorSubView;
  initialShowSplash?: boolean;
}

export type OperatorTab = 'dashboard' | 'map' | 'forecast' | 'accounts' | 'profile';
type OperatorSubView = 'none' | 'tracking' | 'passenger_load';

export const OperatorInterface: React.FC<OperatorInterfaceProps> = ({ user, onLogout, initialTab, initialSubView, initialShowSplash }) => {
  const [activeTab, setActiveTab] = useState<OperatorTab>(initialTab || 'dashboard');
  const [activeSubView, setActiveSubView] = useState<OperatorSubView>(initialSubView || 'none');
  const [selectedJeepneyId, setSelectedJeepneyId] = useState<string | null>(null);
  const [selectedRoute, setSelectedRoute] = useState<{ id: string; code: string; name: string }>({
    id: 'route-novaliches-valenzuela',
    code: 'Route NV',
    name: 'Novaliches – Valenzuela via Gen. Luis',
  });
  const [showSplash, setShowSplash] = useState(initialShowSplash || false);

  const handleSelectRoute = (routeId: string) => {
    if (routeId === 'route-2') {
      setSelectedRoute({ id: 'route-2', code: 'Route 2', name: 'Cubao – Pasay' });
    } else if (routeId === 'route-3') {
      setSelectedRoute({ id: 'route-3', code: 'Route 3', name: 'Cubao – Guadalupe' });
    } else {
      setSelectedRoute({ id: 'route-novaliches-valenzuela', code: 'Route NV', name: 'Novaliches – Valenzuela via Gen. Luis' });
    }
    setActiveTab('map');
  };

  const handleSelectJeepneyFromDashboard = (jeepneyId: string, routeId?: string) => {
    setSelectedJeepneyId(jeepneyId);
    if (routeId) {
      handleSelectRoute(routeId);
    }
    setActiveTab('map');
  };

  if (showSplash) {
    return <OperatorSplashScreen onDismiss={() => setShowSplash(false)} />;
  }

  return (
    <div className="w-full h-full flex flex-col bg-white relative overflow-hidden select-none font-sans">
      {/* Active Screen Rendering */}
      <div className="flex-1 w-full overflow-hidden flex flex-col relative">
        {/* Sub-view: Passenger Load (Screen 5) */}
        {activeSubView === 'passenger_load' ? (
          <OperatorPassengerLoadView
            onBack={() => setActiveSubView('tracking')}
            routeCode={selectedRoute.code}
            routeName={selectedRoute.name}
          />
        ) : activeSubView === 'tracking' ? (
          /* Sub-view: Live Tracking (Screen 4) */
          <OperatorLiveTrackingView
            onBack={() => setActiveSubView('none')}
            onOpenPassengerLoad={() => setActiveSubView('passenger_load')}
            routeCode={selectedRoute.code}
            routeName={selectedRoute.name}
          />
        ) : (
          /* Main Tab Views */
          <>
            {activeTab === 'dashboard' && (
              <OperatorDashboardView
                user={user}
                onSelectRoute={handleSelectRoute}
                onSelectJeepney={(jId, rId) => handleSelectJeepneyFromDashboard(jId, rId)}
                onNavigateTab={(tab: any) => {
                  if (tab === 'routes') setActiveTab('map');
                  else setActiveTab(tab);
                  setActiveSubView('none');
                }}
              />
            )}

            {activeTab === 'map' && (
              <OperatorMapScreen
                initialJeepneyId={selectedJeepneyId}
                initialRouteId={selectedRoute.id}
                onSelectJeepney={(jId) => setSelectedJeepneyId(jId)}
              />
            )}

            {activeTab === 'forecast' && (
              <div className="w-full h-full overflow-y-auto no-scrollbar">
                <ForecastScreen
                  userPickupName={selectedRoute.name || "Baclaran – Monumento Corridor"}
                />
              </div>
            )}

            {activeTab === 'accounts' && (
              <OperatorAccountManagementScreen />
            )}

            {activeTab === 'profile' && (
              <OperatorSettingsView
                user={user}
                onLogout={onLogout}
                onBack={() => setActiveTab('dashboard')}
              />
            )}
          </>
        )}
      </div>

      {/* 
        Bottom Navigation Bar (4 Tabs)
        Exactly matching Driver navigation bar:
        - Dashboard
        - Map
        - Forecast
        - Profile
      */}
      {activeSubView === 'none' && (
        <nav
          className="w-full h-16 bg-white border-t border-slate-200/90 grid grid-cols-5 items-center z-[1001] px-1 shrink-0 shadow-xs"
          role="navigation"
          aria-label="Operator Navigation"
        >
          {/* Tab 1: Dashboard */}
          <button
            type="button"
            onClick={() => {
              setActiveTab('dashboard');
              setActiveSubView('none');
            }}
            className="flex flex-col items-center justify-center py-1 transition-colors cursor-pointer group"
            aria-label="Dashboard"
            aria-selected={activeTab === 'dashboard'}
          >
            <Home
              className={`w-5 h-5 transition-colors ${
                activeTab === 'dashboard'
                  ? 'text-[#800020]'
                  : 'text-slate-400 group-hover:text-slate-600'
              }`}
            />
            <span
              className={`text-[10px] mt-0.5 tracking-tight transition-colors ${
                activeTab === 'dashboard'
                  ? 'font-bold text-[#800020]'
                  : 'font-medium text-slate-400 group-hover:text-slate-600'
              }`}
            >
              Dashboard
            </span>
            {activeTab === 'dashboard' && (
              <div className="w-5 h-[2.5px] bg-[#800020] rounded-full mx-auto mt-0.5 animate-in fade-in duration-150" />
            )}
          </button>

          {/* Tab 2: Map */}
          <button
            type="button"
            onClick={() => {
              setActiveTab('map');
              setActiveSubView('none');
            }}
            className="flex flex-col items-center justify-center py-1 transition-colors cursor-pointer group"
            aria-label="Map"
            aria-selected={activeTab === 'map'}
          >
            <MapIcon
              className={`w-5 h-5 transition-colors ${
                activeTab === 'map'
                  ? 'text-[#800020]'
                  : 'text-slate-400 group-hover:text-slate-600'
              }`}
            />
            <span
              className={`text-[10px] mt-0.5 tracking-tight transition-colors ${
                activeTab === 'map'
                  ? 'font-bold text-[#800020]'
                  : 'font-medium text-slate-400 group-hover:text-slate-600'
              }`}
            >
              Map
            </span>
            {activeTab === 'map' && (
              <div className="w-5 h-[2.5px] bg-[#800020] rounded-full mx-auto mt-0.5 animate-in fade-in duration-150" />
            )}
          </button>

          {/* Tab 3: Forecast */}
          <button
            type="button"
            onClick={() => {
              setActiveTab('forecast');
              setActiveSubView('none');
            }}
            className="flex flex-col items-center justify-center py-1 transition-colors cursor-pointer group"
            aria-label="Forecast"
            aria-selected={activeTab === 'forecast'}
          >
            <BarChart2
              className={`w-5 h-5 transition-colors ${
                activeTab === 'forecast'
                  ? 'text-[#800020]'
                  : 'text-slate-400 group-hover:text-slate-600'
              }`}
            />
            <span
              className={`text-[10px] mt-0.5 tracking-tight transition-colors ${
                activeTab === 'forecast'
                  ? 'font-bold text-[#800020]'
                  : 'font-medium text-slate-400 group-hover:text-slate-600'
              }`}
            >
              Forecast
            </span>
            {activeTab === 'forecast' && (
              <div className="w-5 h-[2.5px] bg-[#800020] rounded-full mx-auto mt-0.5 animate-in fade-in duration-150" />
            )}
          </button>

          {/* Tab 4: Accounts & Assets */}
          <button
            type="button"
            onClick={() => {
              setActiveTab('accounts');
              setActiveSubView('none');
            }}
            className="flex flex-col items-center justify-center py-1 transition-colors cursor-pointer group"
            aria-label="Accounts"
            aria-selected={activeTab === 'accounts'}
          >
            <Users
              className={`w-5 h-5 transition-colors ${
                activeTab === 'accounts'
                  ? 'text-[#800020]'
                  : 'text-slate-400 group-hover:text-slate-600'
              }`}
            />
            <span
              className={`text-[10px] mt-0.5 tracking-tight transition-colors ${
                activeTab === 'accounts'
                  ? 'font-bold text-[#800020]'
                  : 'font-medium text-slate-400 group-hover:text-slate-600'
              }`}
            >
              Accounts
            </span>
            {activeTab === 'accounts' && (
              <div className="w-5 h-[2.5px] bg-[#800020] rounded-full mx-auto mt-0.5 animate-in fade-in duration-150" />
            )}
          </button>

          {/* Tab 5: Profile */}
          <button
            type="button"
            onClick={() => {
              setActiveTab('profile');
              setActiveSubView('none');
            }}
            className="flex flex-col items-center justify-center py-1 transition-colors cursor-pointer group"
            aria-label="Profile"
            aria-selected={activeTab === 'profile'}
          >
            <User
              className={`w-5 h-5 transition-colors ${
                activeTab === 'profile'
                  ? 'text-[#800020]'
                  : 'text-slate-400 group-hover:text-slate-600'
              }`}
            />
            <span
              className={`text-[10px] mt-0.5 tracking-tight transition-colors ${
                activeTab === 'profile'
                  ? 'font-bold text-[#800020]'
                  : 'font-medium text-slate-400 group-hover:text-slate-600'
              }`}
            >
              Profile
            </span>
            {activeTab === 'profile' && (
              <div className="w-5 h-[2.5px] bg-[#800020] rounded-full mx-auto mt-0.5 animate-in fade-in duration-150" />
            )}
          </button>
        </nav>
      )}
    </div>
  );
};
