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

  // URL query parameter router for standalone iframe panels & automated captures
  const queryParams = typeof window !== 'undefined' ? new URLSearchParams(window.location.search) : null;
  const initialScreenParam = queryParams?.get('screen');
  const isSingleParam = queryParams?.get('single') === '1';

  const [iframeScreen, setIframeScreen] = useState<string | null>(initialScreenParam);
  const [iframeCustomUser, setIframeCustomUser] = useState<AuthUser | null>(null);

  // Triple-screen Demo State (Passenger, Driver, Operator side-by-side)
  const [isTripleView] = useState<boolean>(() => {
    if (typeof window === 'undefined') return false;
    if (initialScreenParam || isSingleParam) return false;
    return true;
  });

  const PHONE_W = 410;
  const PHONE_H = 700;
  const [phoneScale, setPhoneScale] = useState<number>(0.95);

  useEffect(() => {
    if (!isTripleView || typeof window === 'undefined') return;
    const updateScale = () => {
      const availH = window.innerHeight - 110;
      const availW = window.innerWidth - 120;
      const scaleH = availH / PHONE_H;
      const scaleW = availW / (PHONE_W * 3);
      const computed = Math.max(0.5, Math.min(scaleH, scaleW, 1));
      setPhoneScale(computed);
    };
    updateScale();
    window.addEventListener('resize', updateScale);
    return () => window.removeEventListener('resize', updateScale);
  }, [isTripleView]);

  // 1. Inside an individual Phone Frame (?screen=...)
  if (iframeScreen) {
    const savedCommuter = currentUser && (!currentUser.role || currentUser.role === 'commuter') ? currentUser : null;
    const defaultCommuter: AuthUser = savedCommuter || {
      uid: 'commuter_live',
      email: 'commuter@flowjeep.ph',
      name: 'Commuter',
      displayName: 'Commuter',
      role: 'commuter',
    };
    const defaultDriver: AuthUser = {
      uid: 'd1',
      email: 'driver@flowjeep.ph',
      name: 'Kuya Carding Dimaculangan',
      displayName: 'Kuya Carding',
      role: 'driver',
      driverId: 'DRV-2026-014',
      cooperative: 'MAVANODA Transport Service Cooperative',
      assignedJeepneyId: 'JEEP-NCR-0482',
      assignedPlate: 'NDL-8421',
      licenseNumber: 'N02-18-049281',
      phone: '+63 917 842 1904',
    };
    const defaultOperator: any = {
      uid: 'op1',
      email: 'operator@flowjeep.ph',
      name: 'MAVANODA Operations Officer',
      displayName: 'MAVANODA Operations',
      role: 'operator',
    };

    const handleIframeLogout = () => {
      setIframeCustomUser(null);
      setIframeScreen('auth');
    };

    const handleIframeAuthSuccess = (loggedInUser: AuthUser) => {
      setIframeCustomUser(loggedInUser);
      if (loggedInUser.role === 'driver') {
        setIframeScreen('driver_map');
      } else if (loggedInUser.role === 'operator' || loggedInUser.role === 'admin') {
        setIframeScreen('operator_dashboard');
      } else {
        setIframeScreen('commuter_map');
      }
    };

    return (
      <div className="w-full h-screen min-h-screen bg-white flex flex-col overflow-hidden relative">
        {iframeScreen === 'onboarding' && <OnboardingFlow onComplete={() => setIframeScreen('auth')} />}
        {iframeScreen === 'auth' && <AuthScreen onSuccess={handleIframeAuthSuccess} />}
        {iframeScreen === 'commuter_map' && (
          <MainInterface user={(iframeCustomUser || defaultCommuter) as any} onLogout={handleIframeLogout} initialTab="home" />
        )}
        {iframeScreen === 'commuter_wait' && (
          <MainInterface user={(iframeCustomUser || defaultCommuter) as any} onLogout={handleIframeLogout} initialTab="waiting" />
        )}
        {iframeScreen === 'commuter_forecast' && (
          <MainInterface user={(iframeCustomUser || defaultCommuter) as any} onLogout={handleIframeLogout} initialTab="forecast" />
        )}
        {iframeScreen === 'commuter_drawer' && (
          <MainInterface user={(iframeCustomUser || defaultCommuter) as any} onLogout={handleIframeLogout} initialTab="home" initialMenuOpen={true} />
        )}
        {iframeScreen === 'driver_dashboard' && (
          <DriverInterface user={iframeCustomUser || defaultDriver} onLogout={handleIframeLogout} initialTab="dashboard" />
        )}
        {iframeScreen === 'driver_map' && (
          <DriverInterface user={iframeCustomUser || defaultDriver} onLogout={handleIframeLogout} initialTab="map" />
        )}
        {iframeScreen === 'driver_forecast' && (
          <DriverInterface user={iframeCustomUser || defaultDriver} onLogout={handleIframeLogout} initialTab="forecast" />
        )}
        {iframeScreen === 'driver_profile' && (
          <DriverInterface user={iframeCustomUser || defaultDriver} onLogout={handleIframeLogout} initialTab="profile" />
        )}
        {iframeScreen === 'operator_splash' && (
          <OperatorSplashScreen onDismiss={() => setIframeScreen('operator_dashboard')} />
        )}
        {iframeScreen === 'operator_login' && (
          <OperatorLogin onLoginSuccess={() => setIframeScreen('operator_dashboard')} onSwitchToCommuter={() => setIframeScreen('commuter_map')} />
        )}
        {iframeScreen === 'operator_dashboard' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="dashboard" initialSubView="none" />
        )}
        {iframeScreen === 'operator_map' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="map" initialSubView="none" />
        )}
        {iframeScreen === 'operator_forecast' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="forecast" initialSubView="none" />
        )}
        {iframeScreen === 'operator_tracking' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="dashboard" initialSubView="tracking" />
        )}
        {iframeScreen === 'operator_load' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="dashboard" initialSubView="passenger_load" />
        )}
        {iframeScreen === 'operator_demand' && (
          <OperatorDemandMapView onBack={() => setIframeScreen('operator_dashboard')} />
        )}
        {iframeScreen === 'operator_accounts' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="accounts" />
        )}
        {iframeScreen === 'operator_settings' && (
          <OperatorInterface user={iframeCustomUser || defaultOperator} onLogout={handleIframeLogout} initialTab="profile" />
        )}
        {iframeScreen === 'admin_portal' && (
          <AdminPortal user={{ uid: 'admin1', email: 'admin@flowjeep.ph', name: 'Super Admin', role: 'admin' }} onLogout={handleIframeLogout} />
        )}
      </div>
    );
  }

  // 2. Unified Symmetrical 3-in-1 Screen (PASSENGER • DRIVER • OPERATOR on pure white background)
  if (isTripleView) {
    const scaledW = Math.round(PHONE_W * phoneScale);
    const scaledH = Math.round(PHONE_H * phoneScale);

    return (
      <div className="h-screen w-screen bg-white text-slate-900 grid grid-cols-3 place-items-center px-6 py-3 overflow-hidden select-none font-sans">
        {/* Column 1: PASSENGER */}
        <div className="w-full h-full flex flex-col items-center justify-center">
          <div className="mb-2.5 text-center">
            <span className="text-sm font-extrabold tracking-widest text-slate-900 uppercase">
              PASSENGER
            </span>
          </div>
          <div
            style={{ width: `${scaledW}px`, height: `${scaledH}px` }}
            className="relative rounded-[40px] bg-white shadow-[0_10px_35px_rgba(0,0,0,0.12)] border border-neutral-300 overflow-hidden shrink-0"
          >
            <div
              style={{
                width: `${PHONE_W}px`,
                height: `${PHONE_H}px`,
                transform: `scale(${phoneScale})`,
                transformOrigin: 'top left',
              }}
              className="bg-white absolute top-0 left-0 overflow-hidden"
            >
              <iframe
                title="PASSENGER"
                src="/?screen=commuter_map"
                allow="geolocation"
                style={{ width: `${PHONE_W}px`, height: `${PHONE_H}px` }} className="border-0 overflow-hidden" scrolling="no"
              />
            </div>
          </div>
        </div>

        {/* Column 2: DRIVER */}
        <div className="w-full h-full flex flex-col items-center justify-center">
          <div className="mb-2.5 text-center">
            <span className="text-sm font-extrabold tracking-widest text-slate-900 uppercase">
              DRIVER
            </span>
          </div>
          <div
            style={{ width: `${scaledW}px`, height: `${scaledH}px` }}
            className="relative rounded-[40px] bg-white shadow-[0_10px_35px_rgba(0,0,0,0.12)] border border-neutral-300 overflow-hidden shrink-0"
          >
            <div
              style={{
                width: `${PHONE_W}px`,
                height: `${PHONE_H}px`,
                transform: `scale(${phoneScale})`,
                transformOrigin: 'top left',
              }}
              className="bg-white absolute top-0 left-0 overflow-hidden"
            >
              <iframe
                title="DRIVER"
                src="/?screen=driver_map"
                allow="geolocation"
                style={{ width: `${PHONE_W}px`, height: `${PHONE_H}px` }} className="border-0 overflow-hidden" scrolling="no"
              />
            </div>
          </div>
        </div>

        {/* Column 3: OPERATOR */}
        <div className="w-full h-full flex flex-col items-center justify-center">
          <div className="mb-2.5 text-center">
            <span className="text-sm font-extrabold tracking-widest text-slate-900 uppercase">
              OPERATOR
            </span>
          </div>
          <div
            style={{ width: `${scaledW}px`, height: `${scaledH}px` }}
            className="relative rounded-[40px] bg-white shadow-[0_10px_35px_rgba(0,0,0,0.12)] border border-neutral-300 overflow-hidden shrink-0"
          >
            <div
              style={{
                width: `${PHONE_W}px`,
                height: `${PHONE_H}px`,
                transform: `scale(${phoneScale})`,
                transformOrigin: 'top left',
              }}
              className="bg-white absolute top-0 left-0 overflow-hidden"
            >
              <iframe
                title="OPERATOR"
                src="/?screen=operator_map"
                allow="geolocation"
                style={{ width: `${PHONE_W}px`, height: `${PHONE_H}px` }} className="border-0 overflow-hidden" scrolling="no"
              />
            </div>
          </div>
        </div>
      </div>
    );
  }

  // 3. Standard Single-Phone View (?single=1)
  return (
    <main className="min-h-screen w-full flex flex-col items-center justify-center bg-white sm:bg-neutral-100 p-0 sm:p-4 relative">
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
