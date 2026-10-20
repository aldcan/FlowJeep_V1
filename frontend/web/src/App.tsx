/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { useState, useEffect } from 'react';
import { OnboardingFlow } from './components/OnboardingFlow';
import { AuthScreen } from './components/AuthScreen';
import { MainInterface } from './components/MainInterface';
import { OperatorInterface } from './components/OperatorInterface';
import { DriverInterface } from './components/driver/DriverInterface';
import { WaitingScreen } from './components/waiting/WaitingScreen';
import { ForecastScreen } from './components/forecast/ForecastScreen';
import { DriverDashboard } from './components/driver/DriverDashboard';
import { DriverMapScreen } from './components/driver/DriverMapScreen';
import { DriverProfileScreen } from './components/driver/DriverProfileScreen';
import { OperatorSplashScreen } from './components/operator/OperatorSplashScreen';
import { OperatorLogin } from './components/operator/OperatorLogin';
import { OperatorDemandMapView } from './components/operator/OperatorDemandMapView';
import { AdminPortal } from './components/admin/AdminPortal';
import { AuthUser } from './types/auth';
import { logoutUser } from './services/authService';
import { initializeDatabaseDefaults, subscribeUserProfile } from './services/databaseService';

type AppScreen = 'onboarding' | 'auth' | 'main';

export default function App() {
  useEffect(() => {
    // Non-destructive initial database configuration
    initializeDatabaseDefaults();
  }, []);

  const [currentUser, setCurrentUser] = useState<AuthUser | null>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_user');
      if (saved) {
        try {
          const parsed = JSON.parse(saved);
          if (parsed) {
            if (parsed.email && (parsed.email.toLowerCase().includes('operator') || parsed.email.toLowerCase().includes('admin'))) {
              parsed.role = 'operator';
            }
            return parsed;
          }
        } catch {
          // ignore
        }
      }
    }
    return null;
  });

  // Keep currentUser in sync with Firebase RTDB in real time
  useEffect(() => {
    if (!currentUser?.uid && !currentUser?.email) return;
    const unsub = subscribeUserProfile(currentUser?.uid || '', currentUser?.email, (live) => {
      if (live) {
        setCurrentUser((prev) => {
          if (!prev) return null;
          const isOp =
            live.role === 'admin' ||
            live.role === 'operator' ||
            prev.role === 'operator' ||
            prev.role === 'admin' ||
            (live.email && (live.email.toLowerCase().includes('operator') || live.email.toLowerCase().includes('admin'))) ||
            (prev.email && (prev.email.toLowerCase().includes('operator') || prev.email.toLowerCase().includes('admin')));

          const resolvedRole = isOp ? 'operator' : (live.role || prev.role);
          const merged = { ...prev, ...live, role: resolvedRole };
          try {
            localStorage.setItem('flowjeep_user', JSON.stringify(merged));
          } catch {}
          return merged;
        });
      }
    });
    return () => unsub();
  }, [currentUser?.uid, currentUser?.email]);

  // Preserve session if already stored in localStorage; otherwise start on login ('auth')
  const [currentScreen, setCurrentScreen] = useState<AppScreen>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('flowjeep_user');
      if (saved) {
        try {
          const parsed = JSON.parse(saved);
          if (parsed && (parsed.role === 'commuter' || parsed.isGuest || parsed.role === 'driver' || parsed.role === 'admin' || parsed.role === 'operator')) {
            return 'main';
          }
        } catch {
          // ignore
        }
      }
    }
    return 'auth';
  });

  const handleOnboardingComplete = () => {
    setCurrentScreen('auth');
  };

  const handleAuthSuccess = (user: AuthUser) => {
    setCurrentUser(user);
    try {
      localStorage.setItem('flowjeep_user', JSON.stringify(user));
    } catch {
      // ignore
    }
    setCurrentScreen('main');
  };

  const handleLogout = async () => {
    await logoutUser();
    setCurrentUser(null);
    try {
      localStorage.removeItem('flowjeep_user');
    } catch {}
    setCurrentScreen('auth');
  };

  // URL query parameter router for automated screenshots / showcase captures
  const queryParams = typeof window !== 'undefined' ? new URLSearchParams(window.location.search) : null;
  const screenParam = queryParams?.get('screen');

  if (screenParam) {
    const mockCommuter: AuthUser = {
      uid: 'c1',
      email: 'commuter@flowjeep.ph',
      name: 'Maria Santos',
      displayName: 'Maria Santos',
      role: 'commuter',
    };
    const mockDriver: AuthUser = {
      uid: 'd1',
      email: 'driver@flowjeep.ph',
      name: 'Kuya Carding (Driver)',
      displayName: 'Kuya Carding',
      role: 'driver',
    };
    const mockOperator: any = {
      uid: 'op1',
      email: 'operator@flowjeep.ph',
      name: 'MAVANODA Operations Officer',
      displayName: 'MAVANODA Operations',
      role: 'operator',
    };

    return (
      <div className="w-full h-screen min-h-screen bg-white flex flex-col overflow-hidden relative">
        {screenParam === 'onboarding' && <OnboardingFlow onComplete={() => {}} />}
        {screenParam === 'auth' && <AuthScreen onSuccess={() => {}} />}
        {screenParam === 'commuter_map' && (
          <MainInterface user={mockCommuter as any} onLogout={() => {}} initialTab="home" />
        )}
        {screenParam === 'commuter_wait' && (
          <MainInterface user={mockCommuter as any} onLogout={() => {}} initialTab="waiting" />
        )}
        {screenParam === 'commuter_forecast' && (
          <MainInterface user={mockCommuter as any} onLogout={() => {}} initialTab="forecast" />
        )}
        {screenParam === 'commuter_drawer' && (
          <MainInterface user={mockCommuter as any} onLogout={() => {}} initialTab="home" initialMenuOpen={true} />
        )}
        {screenParam === 'driver_dashboard' && (
          <DriverDashboard user={mockDriver} onLogout={() => {}} />
        )}
        {screenParam === 'driver_map' && (
          <DriverMapScreen user={mockDriver} />
        )}
        {screenParam === 'driver_profile' && (
          <DriverProfileScreen user={mockDriver} onLogout={() => {}} />
        )}
        {screenParam === 'operator_splash' && (
          <OperatorSplashScreen onDismiss={() => {}} />
        )}
        {screenParam === 'operator_login' && (
          <OperatorLogin onLoginSuccess={() => {}} onSwitchToCommuter={() => {}} />
        )}
        {screenParam === 'operator_dashboard' && (
          <OperatorInterface user={mockOperator} onLogout={() => {}} initialTab="dashboard" initialSubView="none" />
        )}
        {screenParam === 'operator_tracking' && (
          <OperatorInterface user={mockOperator} onLogout={() => {}} initialTab="dashboard" initialSubView="tracking" />
        )}
        {screenParam === 'operator_load' && (
          <OperatorInterface user={mockOperator} onLogout={() => {}} initialTab="dashboard" initialSubView="passenger_load" />
        )}
        {screenParam === 'operator_demand' && (
          <OperatorDemandMapView onBack={() => {}} />
        )}
        {screenParam === 'operator_accounts' && (
          <OperatorInterface user={mockOperator} onLogout={() => {}} initialTab="accounts" />
        )}
        {screenParam === 'operator_settings' && (
          <OperatorInterface user={mockOperator} onLogout={() => {}} initialTab="profile" />
        )}
        {screenParam === 'admin_portal' && (
          <AdminPortal user={{ uid: 'admin1', email: 'admin@flowjeep.ph', name: 'Super Admin', role: 'admin' }} onLogout={() => {}} />
        )}
      </div>
    );
  }

  return (
    <main className="min-h-screen w-full flex items-center justify-center bg-white sm:bg-neutral-100 p-0 sm:p-4">
      {/* 
        Mobile screens: Full screen edge-to-edge (100dvh).
        Tablet & Desktop screens: Centered mobile phone portrait container with light gray border.
      */}
      <div
        className="w-full h-[100dvh] sm:h-[844px] sm:max-h-[92vh] sm:max-w-[390px] rounded-none sm:rounded-[44px] bg-white border border-neutral-300 sm:shadow-lg overflow-hidden no-scrollbar flex flex-col relative"
        role="region"
        aria-label="FlowJeep Mobile Viewport"
      >
        {currentScreen === 'onboarding' && (
          <OnboardingFlow onComplete={handleOnboardingComplete} />
        )}

        {currentScreen === 'auth' && (
          <AuthScreen onSuccess={handleAuthSuccess} />
        )}

        {currentScreen === 'main' && (
          (currentUser?.role === 'admin' || currentUser?.role === 'operator' || currentUser?.email?.toLowerCase().includes('operator') || currentUser?.email?.toLowerCase().includes('admin')) ? (
            <OperatorInterface user={currentUser as any} onLogout={handleLogout} />
          ) : currentUser?.role === 'driver' ? (
            <DriverInterface user={currentUser} onLogout={handleLogout} />
          ) : (
            <MainInterface user={currentUser} onLogout={handleLogout} />
          )
        )}
      </div>
    </main>
  );
}
