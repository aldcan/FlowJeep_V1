import React, { useState, useEffect, useMemo } from 'react';
import {
  Users,
  User,
  Truck,
  Cpu,
  Plus,
  Search,
  X,
  CheckCircle2,
  AlertCircle,
  Phone,
  Mail,
  Shield,
  Eye,
  EyeOff,
  Pencil,
  Trash2,
  Signal,
  Save,
  MapPin,
} from 'lucide-react';
import { OperatorVanIcon } from './OperatorLogo';
import {
  subscribeJeepneys,
  subscribeDrivers,
  subscribeDevices,
  getAllRoutes,
  createDriverAccount,
  updateDriverAccount,
  deleteDriverAccount,
  registerJeepney,
  updateJeepney,
  deleteJeepney,
  registerDevice,
  assignDriverToJeepney,
  unassignDriverFromJeepney,
  assignDeviceToJeepney,
  unassignDeviceFromJeepney,
} from '../../services/databaseService';
import { JeepneyRecord, UserRecord, DeviceRecord, RouteRecord } from '../../types/database';

export const OperatorAccountManagementScreen: React.FC = () => {
  // Master Firebase RTDB Data
  const [jeepneys, setJeepneys] = useState<JeepneyRecord[]>([]);
  const [drivers, setDrivers] = useState<UserRecord[]>([]);
  const [devices, setDevices] = useState<DeviceRecord[]>([]);
  const [routes, setRoutes] = useState<RouteRecord[]>([]);

  // Section switcher: 'accounts' (Driver Accounts) vs 'jeeps' (Jeep Configuration)
  const [activeSection, setActiveSection] = useState<'accounts' | 'jeeps'>('accounts');

  // Search & Modals state
  const [driverSearchQuery, setDriverSearchQuery] = useState('');
  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [showAddDriverModal, setShowAddDriverModal] = useState(false);
  const [showAddVehicleModal, setShowAddVehicleModal] = useState(false);

  // Form states: New Driver
  const [driverName, setDriverName] = useState('');
  const [driverEmail, setDriverEmail] = useState('');
  const [driverPassword, setDriverPassword] = useState('');
  const [showDriverPassword, setShowDriverPassword] = useState(false);
  const [isSubmittingDriver, setIsSubmittingDriver] = useState(false);
  const [driverPhone, setDriverPhone] = useState('');
  const [driverLicense, setDriverLicense] = useState('');
  const [driverCoop, setDriverCoop] = useState('MAVANODA Transport Cooperative');
  const [driverAssignedJeepId, setDriverAssignedJeepId] = useState('');
  const [newJeepPlateForDriver, setNewJeepPlateForDriver] = useState('');

  // Form states: Edit Driver (Accounts Configuration)
  const [editingDriver, setEditingDriver] = useState<UserRecord | null>(null);
  const [editDriverName, setEditDriverName] = useState('');
  const [editDriverPhone, setEditDriverPhone] = useState('');
  const [editDriverLicense, setEditDriverLicense] = useState('');
  const [editDriverCoop, setEditDriverCoop] = useState('MAVANODA Transport Cooperative');
  const [editDriverPassword, setEditDriverPassword] = useState('');
  const [showEditDriverPassword, setShowEditDriverPassword] = useState(false);
  const [editDriverAssignedJeepId, setEditDriverAssignedJeepId] = useState('');
  const [isSavingDriver, setIsSavingDriver] = useState(false);
  const [isDeletingDriver, setIsDeletingDriver] = useState(false);

  // Form states: New Vehicle
  const [jeepId, setJeepId] = useState('');
  const [jeepPlate, setJeepPlate] = useState('');
  const [jeepModel, setJeepModel] = useState('Modern PUV Class 2');
  const [jeepCapacity, setJeepCapacity] = useState('22');
  const [jeepRoute, setJeepRoute] = useState('');
  const [jeepDeviceId, setJeepDeviceId] = useState('');
  const [jeepNewHardwareId, setJeepNewHardwareId] = useState('');
  const [jeepNewHardwareModel, setJeepNewHardwareModel] = useState<'AIR7800E' | 'ESP32'>('AIR7800E');
  const [jeepNewHardwareCarrier, setJeepNewHardwareCarrier] = useState('Smart / Globe 4G LTE');
  const [jeepNewHardwareIp, setJeepNewHardwareIp] = useState('192.168.100.173');

  // Form states: Vehicle & ESP Hardware Configuration (Edit Jeepney Modal)
  const [editingJeepney, setEditingJeepney] = useState<JeepneyRecord | null>(null);
  const [editJeepPlate, setEditJeepPlate] = useState('');
  const [editJeepModel, setEditJeepModel] = useState('Modern PUV Class 2');
  const [editJeepCapacity, setEditJeepCapacity] = useState('22');
  const [editJeepRoute, setEditJeepRoute] = useState('');
  const [editJeepStatus, setEditJeepStatus] = useState<JeepneyRecord['status']>('IN_SERVICE');
  
  // Assigned Driver for Jeepney
  const [editJeepDriverUid, setEditJeepDriverUid] = useState('');

  // Configured ESP / Air7800E Hardware for Jeepney
  const [editJeepDeviceId, setEditJeepDeviceId] = useState('');
  const [editJeepNewHardwareId, setEditJeepNewHardwareId] = useState('');
  const [editJeepNewHardwareModel, setEditJeepNewHardwareModel] = useState<'AIR7800E' | 'ESP32'>('AIR7800E');
  const [editJeepNewHardwareCarrier, setEditJeepNewHardwareCarrier] = useState('Smart / Globe 4G LTE');
  const [editJeepNewHardwareIp, setEditJeepNewHardwareIp] = useState('192.168.100.173');

  const [isSavingJeepney, setIsSavingJeepney] = useState(false);
  const [isDeletingJeepney, setIsDeletingJeepney] = useState(false);


  // Toast / Action Feedback
  const [feedback, setFeedback] = useState<{ message: string; isError?: boolean } | null>(null);
  const [now, setNow] = useState(Date.now());

  const showToast = (message: string, isError = false) => {
    setFeedback({ message, isError });
    setTimeout(() => setFeedback(null), 3200);
  };

  // Keep heartbeat freshness updated every 10 seconds
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 10000);
    return () => clearInterval(timer);
  }, []);

  // Real-time Subscriptions
  useEffect(() => {
    const unsubJeeps = subscribeJeepneys((j) => setJeepneys(j || []));
    const unsubDrivers = subscribeDrivers((d) => setDrivers(d || []));
    const unsubDevices = subscribeDevices((dev) => setDevices(dev || []));
    getAllRoutes()
      .then((r) => {
        setRoutes(r || []);
        if (r && r.length > 0) {
          setJeepRoute(r[0].id);
        }
      })
      .catch(() => {});

    return () => {
      unsubJeeps();
      unsubDrivers();
      unsubDevices();
    };
  }, []);

  // Filtered Drivers for Selection & Roster
  const filteredDrivers = useMemo(() => {
    if (!driverSearchQuery.trim()) return drivers;
    const q = driverSearchQuery.toLowerCase().trim();
    return drivers.filter(
      (d) =>
        d.name?.toLowerCase().includes(q) ||
        d.email?.toLowerCase().includes(q) ||
        d.phone?.toLowerCase().includes(q) ||
        d.licenseNumber?.toLowerCase().includes(q) ||
        d.assignedPlate?.toLowerCase().includes(q)
    );
  }, [drivers, driverSearchQuery]);

  // Filtered Jeepneys for Fleet Management Screen
  const filteredJeepneys = useMemo(() => {
    if (!driverSearchQuery.trim()) return jeepneys;
    const q = driverSearchQuery.toLowerCase().trim();
    return jeepneys.filter((j) => {
      const matchedDriver = drivers.find((d) => d.uid === j.currentDriverUid);
      const matchedRoute = routes.find((r) => r.id === j.assignedRouteId);
      return (
        j.plateNumber?.toLowerCase().includes(q) ||
        j.id?.toLowerCase().includes(q) ||
        j.model?.toLowerCase().includes(q) ||
        j.deviceId?.toLowerCase().includes(q) ||
        j.currentDriverName?.toLowerCase().includes(q) ||
        matchedDriver?.name?.toLowerCase().includes(q) ||
        matchedDriver?.email?.toLowerCase().includes(q) ||
        matchedDriver?.phone?.toLowerCase().includes(q) ||
        matchedRoute?.name?.toLowerCase().includes(q)
      );
    });
  }, [jeepneys, drivers, routes, driverSearchQuery]);

  // Handler: Create Driver Account
  const handleCreateDriver = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!driverName.trim() || !driverEmail.trim()) {
      showToast('Driver name and email are required.', true);
      return;
    }
    if (!driverPassword.trim() || driverPassword.length < 6) {
      showToast('Password must be at least 6 characters long.', true);
      return;
    }

    setIsSubmittingDriver(true);
    try {
      await createDriverAccount({
        name: driverName.trim(),
        email: driverEmail.trim().toLowerCase(),
        password: driverPassword,
        phone: driverPhone.trim() || '0917-000-0000',
        licenseNumber: driverLicense.trim() || 'N01-18-091234',
        cooperative: driverCoop.trim() || 'MAVANODA Transport Cooperative',
      });

      showToast(`Driver account created for ${driverName}`);
      setDriverName('');
      setDriverEmail('');
      setDriverPassword('');
      setShowDriverPassword(false);
      setDriverPhone('');
      setDriverLicense('');
      setDriverAssignedJeepId('');
      setNewJeepPlateForDriver('');
      setShowAddDriverModal(false);
    } catch (err: any) {
      let errorMsg = err?.message || 'Failed to create driver account';
      if (err?.code === 'auth/email-already-in-use') {
        errorMsg = 'This email address is already registered in Firebase.';
      } else if (err?.code === 'auth/invalid-email') {
        errorMsg = 'The email address is formatted incorrectly.';
      } else if (err?.code === 'auth/weak-password') {
        errorMsg = 'Password is too weak. Please use at least 6 characters.';
      }
      showToast(errorMsg, true);
    } finally {
      setIsSubmittingDriver(false);
    }
  };

  // Handler: Register Vehicle
  const handleRegisterVehicle = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!jeepPlate.trim()) {
      showToast('Plate number is required.', true);
      return;
    }
    const cleanPlate = jeepPlate.trim().toUpperCase();
    const finalId = jeepId.trim() || `JEEP-NCR-${cleanPlate.replace(/[^A-Z0-9]/g, '')}`;

    try {
      await registerJeepney({
        id: finalId,
        plateNumber: cleanPlate,
        cooperative: 'MAVANODA Transport Cooperative',
        assignedRouteId: jeepRoute || (routes[0]?.id ?? 'route-1'),
        model: jeepModel.trim() || 'Modern PUV Class 2',
        isAircon: true,
        totalSeats: parseInt(jeepCapacity, 10) || 22,
        standingAllowed: true,
        status: 'OFF_DUTY',
      });

      // Handle Hardware Registration & Linking
      if (jeepDeviceId === '__NEW__') {
        if (!jeepNewHardwareId.trim()) {
          throw new Error('Please enter a Device ID or IMEI for the new hardware.');
        }
        const cleanDevId = jeepNewHardwareId.trim().toUpperCase();
        await registerDevice({
          deviceId: cleanDevId,
          jeepneyId: finalId,
          hardwareType: jeepNewHardwareModel,
          simCarrier: jeepNewHardwareCarrier,
          cellularSignal: -72,
          firmwareVersion: jeepNewHardwareModel === 'AIR7800E' ? 'v2.2.0-air7800e-gnss' : 'v2.1.0-esp32-cam',
          esp32CamIp: jeepNewHardwareIp.trim() || undefined,
          cameraStatus: 'STREAMING',
          dualBeamStatus: 'CONNECTED',
          lastHeartbeat: Date.now(),
        });
        await assignDeviceToJeepney(finalId, cleanDevId);
      } else if (jeepDeviceId) {
        await assignDeviceToJeepney(finalId, jeepDeviceId);
      }

      showToast(`Vehicle ${cleanPlate} registered with hardware configuration!`);
      setJeepPlate('');
      setJeepId('');
      setJeepDeviceId('');
      setJeepNewHardwareId('');
      setShowAddVehicleModal(false);
    } catch (err: any) {
      showToast(err?.message || 'Failed to register vehicle', true);
    }
  };


  // Handler: Open Edit Driver Modal (Accounts Configuration)
  const handleOpenEditDriver = (driver: UserRecord) => {
    setEditingDriver(driver);
    setEditDriverName(driver.name || '');
    setEditDriverPhone(driver.phone || '');
    setEditDriverLicense(driver.licenseNumber || '');
    setEditDriverCoop(driver.cooperative || 'MAVANODA Transport Cooperative');
    setEditDriverPassword('');
    setShowEditDriverPassword(false);

    // Resolve if driver is assigned to a jeepney
    const matchedJeep = jeepneys.find(
      (j) =>
        j.currentDriverUid === driver.uid ||
        j.id === driver.assignedJeepneyId ||
        (driver.assignedPlate && j.plateNumber === driver.assignedPlate)
    );
    setEditDriverAssignedJeepId(matchedJeep?.id || '');
  };

  // Handler: Save Driver Account & Fleet Unit Assignment
  const handleSaveDriverEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingDriver) return;
    setIsSavingDriver(true);

    try {
      // 1. Update Driver Account Profile
      const updates: Partial<UserRecord> = {
        name: editDriverName.trim(),
        phone: editDriverPhone.trim() || undefined,
        licenseNumber: editDriverLicense.trim() || undefined,
        cooperative: editDriverCoop.trim() || 'MAVANODA Transport Cooperative',
      };
      if (editDriverPassword.trim() && editDriverPassword.length >= 6) {
        updates.password = editDriverPassword.trim();
      }
      await updateDriverAccount(editingDriver.uid, updates);

      showToast(`Driver profile for ${editDriverName} updated!`);
      setEditingDriver(null);
    } catch (err: any) {
      showToast(err?.message || 'Failed to update driver account', true);
    } finally {
      setIsSavingDriver(false);
    }
  };

  // Handler: Delete Driver Account
  const handleDeleteDriverAccount = async () => {
    if (!editingDriver) return;
    if (!window.confirm(`Are you sure you want to delete driver account for ${editingDriver.name}?`)) {
      return;
    }
    setIsDeletingDriver(true);
    try {
      await deleteDriverAccount(editingDriver.uid);
      showToast(`Driver account for ${editingDriver.name} deleted`);
      setEditingDriver(null);
    } catch (err: any) {
      showToast(err?.message || 'Failed to delete driver account', true);
    } finally {
      setIsDeletingDriver(false);
    }
  };

  // Handler: Open Edit Jeepney Modal (Vehicle & ESP Hardware)
  const handleOpenEditJeepney = (jeepney: JeepneyRecord) => {
    setEditingJeepney(jeepney);
    setEditJeepPlate(jeepney.plateNumber || '');
    setEditJeepModel(jeepney.model || 'Modern PUV Class 2');
    setEditJeepCapacity(String(jeepney.totalSeats || 22));
    setEditJeepRoute(jeepney.assignedRouteId || (routes[0]?.id ?? 'route-1'));
    setEditJeepStatus(jeepney.status || 'IN_SERVICE');

    // Resolve assigned driver
    const currentDriver = drivers.find(
      (d) => d.uid === jeepney.currentDriverUid || (d.assignedPlate && d.assignedPlate === jeepney.plateNumber)
    );
    setEditJeepDriverUid(currentDriver?.uid || '');

    // Resolve configured hardware
    setEditJeepDeviceId(jeepney.deviceId || '');
    setEditJeepNewHardwareId('');
    setEditJeepNewHardwareModel('AIR7800E');
    setEditJeepNewHardwareCarrier('Smart / Globe 4G LTE');
    setEditJeepNewHardwareIp('192.168.100.173');
  };

  // Handler: Save Vehicle Specifications, ESP Hardware, & Driver Assignment
  const handleSaveJeepneyEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingJeepney) return;
    setIsSavingJeepney(true);

    try {
      const cleanPlate = editJeepPlate.trim().toUpperCase();
      const cap = parseInt(editJeepCapacity, 10) || 22;

      // 1. Update Vehicle Specifications
      await updateJeepney(editingJeepney.id, {
        plateNumber: cleanPlate,
        model: editJeepModel.trim() || 'Modern PUV Class 2',
        totalSeats: cap,
        assignedRouteId: editJeepRoute || (routes[0]?.id ?? 'route-1'),
        status: editJeepStatus,
      });

      // 2. Handle Driver Assignment
      const prevDriverUid = editingJeepney.currentDriverUid;
      if (editJeepDriverUid !== (prevDriverUid || '')) {
        if (!editJeepDriverUid) {
          // Vacate / unassign driver
          await unassignDriverFromJeepney(editingJeepney.id);
        } else {
          const selectedDriver = drivers.find((d) => d.uid === editJeepDriverUid);
          await assignDriverToJeepney(editingJeepney.id, editJeepDriverUid, selectedDriver?.name);
        }
      }

      // 3. Handle ESP / Air7800E Hardware Configuration
      const prevDevId = editingJeepney.deviceId;
      if (editJeepDeviceId === '__NEW__') {
        if (!editJeepNewHardwareId.trim()) {
          throw new Error('Please enter a Device ID or IMEI.');
        }
        const cleanDevId = editJeepNewHardwareId.trim().toUpperCase();
        await registerDevice({
          deviceId: cleanDevId,
          jeepneyId: editingJeepney.id,
          hardwareType: editJeepNewHardwareModel,
          simCarrier: editJeepNewHardwareCarrier,
          cellularSignal: -72,
          firmwareVersion: editJeepNewHardwareModel === 'AIR7800E' ? 'v2.2.0-air7800e-gnss' : 'v2.1.0-esp32-cam',
          esp32CamIp: editJeepNewHardwareIp.trim() || undefined,
          cameraStatus: 'STREAMING',
          dualBeamStatus: 'CONNECTED',
          lastHeartbeat: Date.now(),
        });
        await assignDeviceToJeepney(editingJeepney.id, cleanDevId);
      } else if (editJeepDeviceId !== (prevDevId || '')) {
        if (!editJeepDeviceId) {
          if (prevDevId) {
            await unassignDeviceFromJeepney(editingJeepney.id, prevDevId);
          }
        } else {
          await assignDeviceToJeepney(editingJeepney.id, editJeepDeviceId);
        }
      }

      showToast(`Vehicle ${cleanPlate} specifications, ESP, & driver updated!`);
      setEditingJeepney(null);
    } catch (err: any) {
      showToast(err?.message || 'Failed to update vehicle', true);
    } finally {
      setIsSavingJeepney(false);
    }
  };

  // Handler: Delete Vehicle from Fleet
  const handleDeleteJeepney = async () => {
    if (!editingJeepney) return;
    if (!window.confirm(`Are you sure you want to remove vehicle ${editingJeepney.plateNumber} from the fleet?`)) {
      return;
    }
    setIsDeletingJeepney(true);
    try {
      await deleteJeepney(editingJeepney.id);
      showToast(`Vehicle ${editingJeepney.plateNumber} removed from fleet`);
      setEditingJeepney(null);
    } catch (err: any) {
      showToast(err?.message || 'Failed to delete vehicle', true);
    } finally {
      setIsDeletingJeepney(false);
    }
  };


  return (
    <div className="w-full flex-1 flex flex-col overflow-y-auto no-scrollbar bg-slate-50/50 pb-24 select-none relative">
      {/* Toast Notification */}
      {feedback && (
        <div className="fixed top-4 left-1/2 -translate-x-1/2 z-[2000] px-4 py-2.5 rounded-2xl shadow-xl border flex items-center space-x-2 text-xs font-semibold animate-in fade-in slide-in-from-top-2 duration-200 bg-white border-slate-200 text-slate-800">
          {feedback.isError ? (
            <AlertCircle className="w-4 h-4 text-rose-600 shrink-0" />
          ) : (
            <CheckCircle2 className="w-4 h-4 text-[#800020] shrink-0" />
          )}
          <span>{feedback.message}</span>
        </div>
      )}

      {/* Top Header Bar */}
      <header className="w-full px-5 pt-5 pb-2.5 flex items-center justify-between shrink-0">
        <div className="pl-1.5">
          <p className="text-[12px] text-slate-500 leading-tight">
            Fleet Operations
          </p>
          <h1 className="text-base font-bold text-slate-900 leading-tight mt-0.5">
            Fleet & Accounts
          </h1>
        </div>

        <div className="flex items-center space-x-1.5">
          <button
            type="button"
            onClick={() => setIsSearchOpen(!isSearchOpen)}
            className={`w-8 h-8 rounded-full flex items-center justify-center transition cursor-pointer ${
              isSearchOpen || driverSearchQuery
                ? 'bg-rose-50 text-[#800020] border border-[#800020]/20'
                : 'bg-white border border-slate-200 text-slate-500 hover:text-slate-800'
            }`}
            title="Search"
          >
            <Search className="w-4 h-4" />
          </button>
          {activeSection === 'jeeps' ? (
            <button
              type="button"
              onClick={() => setShowAddVehicleModal(true)}
              className="px-3 py-1.5 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl flex items-center space-x-1.5 shadow-xs transition active:scale-95 cursor-pointer"
              title="Register Vehicle"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Jeep</span>
            </button>
          ) : (
            <button
              type="button"
              onClick={() => setShowAddDriverModal(true)}
              className="px-3 py-1.5 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl flex items-center space-x-1.5 shadow-xs transition active:scale-95 cursor-pointer"
              title="Create Driver Account"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Driver</span>
            </button>
          )}
        </div>
      </header>

      {/* Mobile-Native Segmented Control */}
      <div className="px-5 pb-2.5 shrink-0">
        <div className="bg-slate-200/60 p-1 rounded-2xl flex items-center gap-1 border border-slate-200/40">
          <button
            type="button"
            onClick={() => setActiveSection('jeeps')}
            className={`flex-1 py-1.5 px-3 rounded-xl text-xs font-bold transition-all flex items-center justify-center space-x-1.5 cursor-pointer ${
              activeSection === 'jeeps'
                ? 'bg-white text-slate-900 shadow-xs'
                : 'text-slate-500 hover:text-slate-800'
            }`}
          >
            <OperatorVanIcon
              className="w-4 h-4 shrink-0"
              color={activeSection === 'jeeps' ? '#800020' : '#64748B'}
            />
            <span>Units</span>
            <span
              className={`text-[10px] px-1.5 py-0.2 rounded-full font-black ${
                activeSection === 'jeeps'
                  ? 'bg-[#800020]/10 text-[#800020]'
                  : 'bg-slate-300/60 text-slate-600'
              }`}
            >
              {jeepneys.length}
            </span>
          </button>

          <button
            type="button"
            onClick={() => setActiveSection('accounts')}
            className={`flex-1 py-1.5 px-3 rounded-xl text-xs font-bold transition-all flex items-center justify-center space-x-1.5 cursor-pointer ${
              activeSection === 'accounts'
                ? 'bg-white text-slate-900 shadow-xs'
                : 'text-slate-500 hover:text-slate-800'
            }`}
          >
            <Users
              className={`w-3.5 h-3.5 shrink-0 ${
                activeSection === 'accounts' ? 'text-[#800020]' : 'text-slate-400'
              }`}
            />
            <span>Drivers</span>
            <span
              className={`text-[10px] px-1.5 py-0.2 rounded-full font-black ${
                activeSection === 'accounts'
                  ? 'bg-[#800020]/10 text-[#800020]'
                  : 'bg-slate-300/60 text-slate-600'
              }`}
            >
              {drivers.length}
            </span>
          </button>
        </div>
      </div>

      {/* Expandable Search Input */}
      {isSearchOpen && (
        <div className="px-5 pb-2.5 animate-in fade-in slide-in-from-top-1 duration-150 shrink-0">
          <div className="relative">
            <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={driverSearchQuery}
              onChange={(e) => setDriverSearchQuery(e.target.value)}
              placeholder={
                activeSection === 'jeeps'
                  ? 'Search plate number, model, route, device...'
                  : 'Search driver name, email, phone, license, plate...'
              }
              className="w-full pl-9 pr-8 py-2 text-xs bg-white border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden shadow-2xs"
              autoFocus
            />
            {driverSearchQuery && (
              <button
                type="button"
                onClick={() => setDriverSearchQuery('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 cursor-pointer"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        </div>
      )}

      {/* MAIN CONTENT AREA */}
      {activeSection === 'jeeps' ? (
        /* SECTION: Jeep Fleet Management */
        <div className="px-5 space-y-2.5 pt-0.5">
          {filteredJeepneys.length === 0 ? (
            <div className="bg-white rounded-2xl border border-dashed border-slate-300 p-8 text-center space-y-3">
              <div className="w-12 h-12 rounded-full bg-[#800020]/10 text-[#800020] flex items-center justify-center mx-auto">
                <Truck className="w-6 h-6" />
              </div>
              <div>
                <p className="text-sm font-bold text-slate-800">No Fleet Vehicles Found</p>
                <p className="text-xs text-slate-500 mt-0.5">
                  {driverSearchQuery
                    ? 'Try clearing your search query.'
                    : 'Register your first vehicle or link an ESP32 / Air7800E hardware device.'}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setShowAddVehicleModal(true)}
                className="inline-flex items-center space-x-1.5 px-3.5 py-2 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-semibold rounded-xl shadow-xs transition cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Register New Jeepney</span>
              </button>
            </div>
          ) : (
            filteredJeepneys.map((j) => {
              const assignedDriver = drivers.find(
                (d) => d.uid === j.currentDriverUid || (d.assignedPlate && d.assignedPlate === j.plateNumber)
              );
              const linkedDevice = j.deviceId
                ? devices.find((d) => d.deviceId === j.deviceId)
                : null;
              const assignedRoute = routes.find((r) => r.id === j.assignedRouteId);
              const isHardwareOnline = Boolean(
                linkedDevice?.lastHeartbeat && (now - linkedDevice.lastHeartbeat) < 60000
              );

              return (
                <div
                  key={j.id}
                  className="bg-white rounded-2xl border border-slate-200/90 p-3.5 shadow-2xs hover:border-[#800020]/30 transition space-y-2.5"
                >
                  {/* Top Bar: Van Icon, Plate Number, Status & Edit Action */}
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-2.5 min-w-0">
                      <div className="w-9 h-9 rounded-xl bg-[#800020] shadow-xs flex items-center justify-center shrink-0">
                        <OperatorVanIcon
                          className="w-5 h-5"
                          color="white"
                        />
                      </div>
                      <div className="min-w-0">
                        <div className="flex items-center space-x-1.5">
                          <h4 className="text-sm font-black text-slate-900 tracking-tight font-mono leading-none">
                            {j.plateNumber}
                          </h4>
                          {j.status === 'IN_SERVICE' ? (
                            <span className="inline-flex items-center space-x-1.5 text-[9.5px] font-bold text-emerald-700 leading-none uppercase tracking-wide">
                              <span className="relative flex h-1.5 w-1.5 shrink-0">
                                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-500 opacity-75" />
                                <span className="relative inline-flex rounded-full h-1.5 w-1.5 bg-emerald-600" />
                              </span>
                              <span>In Service</span>
                            </span>
                          ) : j.status === 'MAINTENANCE' ? (
                            <span className="inline-flex items-center space-x-1.5 text-[9.5px] font-bold text-amber-600 leading-none uppercase tracking-wide">
                              <span className="w-1.5 h-1.5 rounded-full bg-amber-500 shrink-0" />
                              <span>Maintenance</span>
                            </span>
                          ) : (
                            <span className="inline-flex items-center space-x-1.5 text-[9.5px] font-bold text-slate-400 leading-none uppercase tracking-wide">
                              <span className="w-1.5 h-1.5 rounded-full bg-slate-400 shrink-0" />
                              <span>Off Duty</span>
                            </span>
                          )}
                        </div>
                        <p className="text-[10.5px] text-slate-500 mt-0.5 truncate">
                          {j.model || 'Modern PUV Class 2'} • {j.totalSeats || 22} seats
                        </p>
                      </div>
                    </div>

                    {/* Clean Action Button */}
                    <button
                      type="button"
                      onClick={() => handleOpenEditJeepney(j)}
                      className="px-2.5 py-1 bg-slate-100 hover:bg-[#800020]/10 text-slate-700 hover:text-[#800020] text-xs font-bold rounded-xl border border-slate-200/80 hover:border-[#800020]/30 flex items-center space-x-1 transition cursor-pointer shrink-0"
                      title="Configure Vehicle, ESP Hardware, and Assigned Driver"
                    >
                      <Pencil className="w-3 h-3 text-[#800020]" />
                      <span>Edit</span>
                    </button>
                  </div>

                  {/* Route Corridor Pill */}
                  <div className="flex items-center space-x-1.5 px-2.5 py-1.5 bg-slate-50 rounded-xl border border-slate-100 text-[11px] text-slate-600">
                    <MapPin className="w-3.5 h-3.5 text-[#800020] shrink-0" />
                    <span className="font-semibold truncate">
                      {assignedRoute?.name || 'Baclaran – Monumento Corridor'}
                    </span>
                  </div>

                  {/* Integrated Operations Shelf: Hardware & Driver Tiles (Fixes the ugly division!) */}
                  <div className="grid grid-cols-2 gap-2 pt-0.5">
                    {/* Hardware Tile */}
                    <div className="p-2.5 rounded-xl bg-slate-50/80 border border-slate-100 flex flex-col justify-between space-y-1">
                      <div className="flex items-center justify-between">
                        <span className="text-[9.5px] font-bold uppercase tracking-wider text-slate-400 flex items-center space-x-1">
                          <Cpu className="w-3 h-3 text-[#800020]" />
                          <span>Hardware</span>
                        </span>
                        {j.deviceId ? (
                          isHardwareOnline ? (
                            <span className="w-2 h-2 rounded-full bg-emerald-500 shrink-0 animate-pulse" title="Hardware Online" />
                          ) : (
                            <span className="w-2 h-2 rounded-full bg-slate-300 shrink-0" title="Hardware Offline / Powered Off" />
                          )
                        ) : (
                          <span className="w-2 h-2 rounded-full bg-slate-300 shrink-0" title="Unlinked" />
                        )}
                      </div>
                      <div className="min-w-0">
                        <p className="font-mono font-bold text-slate-800 text-[11px] truncate leading-tight">
                          {j.deviceId || 'No ESP Linked'}
                        </p>
                        <p className="text-[9.5px] text-slate-400 truncate mt-0.5 leading-none">
                          {j.deviceId
                            ? isHardwareOnline
                              ? `${linkedDevice?.hardwareType || 'AIR7800E'} Online`
                              : `${linkedDevice?.hardwareType || 'AIR7800E'} Offline (Powered Off)`
                            : 'Tap edit to link'}
                        </p>
                      </div>
                    </div>

                    {/* Driver Tile */}
                    <div className="p-2.5 rounded-xl bg-slate-50/80 border border-slate-100 flex flex-col justify-between space-y-1">
                      <div className="flex items-center justify-between">
                        <span className="text-[9.5px] font-bold uppercase tracking-wider text-slate-400 flex items-center space-x-1">
                          <Users className="w-3 h-3 text-slate-500" />
                          <span>Driver</span>
                        </span>
                        {assignedDriver || j.currentDriverName ? (
                          <span className="inline-flex items-center space-x-1 text-[9.5px] font-bold text-emerald-700 leading-none">
                            <span className="relative flex h-1.5 w-1.5 shrink-0">
                              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-500 opacity-75" />
                              <span className="relative inline-flex rounded-full h-1.5 w-1.5 bg-emerald-600" />
                            </span>
                            <span>Assigned</span>
                          </span>
                        ) : (
                          <span className="inline-flex items-center space-x-1 text-[9.5px] font-medium text-slate-400 leading-none">
                            <span className="w-1.5 h-1.5 rounded-full bg-slate-300 shrink-0" />
                            <span>Vacant</span>
                          </span>
                        )}
                      </div>
                      <div className="min-w-0">
                        <p className="font-semibold text-slate-900 text-[11px] truncate leading-tight">
                          {assignedDriver?.name || j.currentDriverName || 'Vacant / Standby'}
                        </p>
                        <p className="text-[9.5px] text-slate-400 truncate mt-0.5 leading-none">
                          {assignedDriver?.phone || 'No driver linked'}
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              );
            })
          )}
        </div>
      ) : (
        /* SECTION: Driver Accounts Roster */
        <div className="px-5 space-y-2.5 pt-0.5">
          {filteredDrivers.length === 0 ? (
            <div className="bg-white rounded-2xl border border-dashed border-slate-300 p-8 text-center space-y-3">
              <div className="w-12 h-12 rounded-full bg-[#800020]/10 text-[#800020] flex items-center justify-center mx-auto">
                <Users className="w-6 h-6" />
              </div>
              <div>
                <p className="text-sm font-bold text-slate-800">No Driver Accounts Found</p>
                <p className="text-xs text-slate-500 mt-0.5">
                  {driverSearchQuery
                    ? 'Try clearing your search query.'
                    : 'Create driver accounts and assign them to your fleet vehicles.'}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setShowAddDriverModal(true)}
                className="inline-flex items-center space-x-1.5 px-3.5 py-2 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-semibold rounded-xl shadow-xs transition cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Create Driver Account</span>
              </button>
            </div>
          ) : (
            filteredDrivers.map((d) => {
              const assignedJeep = jeepneys.find(
                (j) =>
                  j.currentDriverUid === d.uid ||
                  j.id === d.assignedJeepneyId ||
                  (d.assignedPlate && j.plateNumber === d.assignedPlate)
              );
              const linkedDevice = assignedJeep?.deviceId
                ? devices.find((dev) => dev.deviceId === assignedJeep.deviceId)
                : null;
              const assignedRoute = assignedJeep?.assignedRouteId
                ? routes.find((r) => r.id === assignedJeep.assignedRouteId)
                : null;

              return (
                <div
                  key={d.uid}
                  className="bg-white rounded-2xl border border-slate-200/90 p-3.5 shadow-2xs hover:border-[#800020]/30 transition space-y-2.5"
                >
                  {/* Top Bar: Driver Avatar, Name, Role & Edit Action */}
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-2.5 min-w-0">
                      <div className="w-9 h-9 rounded-xl bg-[#800020] shadow-xs flex items-center justify-center shrink-0">
                        <User className="w-5 h-5 text-white" />
                      </div>
                      <div className="min-w-0">
                        <div className="flex items-center space-x-1.5">
                          <h4 className="text-sm font-black text-slate-900 tracking-tight leading-none truncate">
                            {d.name}
                          </h4>
                          <span className="px-1.5 py-0.5 text-[9px] font-bold rounded-md bg-slate-100 text-slate-700 uppercase tracking-wide leading-none">
                            {d.role || 'driver'}
                          </span>
                        </div>
                        <p className="text-[10.5px] text-slate-400 mt-0.5 truncate">
                          {d.email}
                        </p>
                      </div>
                    </div>

                    {/* Clean Action Button */}
                    <button
                      type="button"
                      onClick={() => handleOpenEditDriver(d)}
                      className="px-2.5 py-1 bg-slate-100 hover:bg-[#800020]/10 text-slate-700 hover:text-[#800020] text-xs font-bold rounded-xl border border-slate-200/80 hover:border-[#800020]/30 flex items-center space-x-1 transition cursor-pointer shrink-0"
                      title="Configure Driver Account & Assign Fleet Unit"
                    >
                      <Pencil className="w-3 h-3 text-[#800020]" />
                      <span>Edit</span>
                    </button>
                  </div>

                  {/* Driver Meta Strip (Phone & License) */}
                  <div className="flex items-center justify-between text-[11px] text-slate-500 px-2.5 py-1.5 bg-slate-50 rounded-xl border border-slate-100">
                    <div className="flex items-center space-x-1 truncate">
                      <Phone className="w-3 h-3 text-slate-400 shrink-0" />
                      <span className="truncate">{d.phone || 'No phone set'}</span>
                    </div>
                    <div className="flex items-center space-x-1 truncate text-slate-600 font-mono text-[10px]">
                      <Shield className="w-3 h-3 text-slate-400 shrink-0" />
                      <span>Lic: {d.licenseNumber || 'Active'}</span>
                    </div>
                  </div>

                  {/* Assigned Fleet Unit Card Shelf */}
                  <div className="p-2.5 rounded-xl bg-slate-50/80 border border-slate-100 space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="text-[9.5px] font-bold uppercase tracking-wider text-slate-400 flex items-center space-x-1">
                        <Truck className="w-3 h-3 text-[#800020]" />
                        <span>Assigned Fleet Unit</span>
                      </span>
                      {assignedJeep ? (
                        <span className="inline-flex items-center space-x-1.5 text-[10px] font-bold text-emerald-700 leading-none">
                          <span className="relative flex h-2 w-2 shrink-0">
                            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-500 opacity-75" />
                            <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-600" />
                          </span>
                          <span>Linked & Synced</span>
                        </span>
                      ) : (
                        <span className="inline-flex items-center space-x-1.5 text-[10px] font-bold text-amber-600 leading-none">
                          <span className="w-2 h-2 rounded-full bg-amber-500 shrink-0" />
                          <span>Unassigned</span>
                        </span>
                      )}
                    </div>

                    {assignedJeep ? (
                      <div className="space-y-1.5 pt-0.5">
                        {/* Vehicle License Plate & Hardware Status (Single Clean Line) */}
                        <div className="flex items-center justify-between text-[11px]">
                          <span className="font-mono font-bold text-slate-900 text-xs tracking-tight">
                            {assignedJeep.plateNumber}
                          </span>
                          <div className="flex items-center space-x-1 font-mono text-[10px] text-slate-500 shrink-0">
                            <Cpu className="w-3 h-3 text-[#800020]" />
                            <span>{assignedJeep.deviceId || 'No ESP'}</span>
                            {linkedDevice && (
                              <span className={`text-[9px] font-sans ${
                                Boolean(linkedDevice.lastHeartbeat && (now - linkedDevice.lastHeartbeat) < 60000)
                                  ? 'text-emerald-700 font-semibold'
                                  : 'text-slate-400'
                              }`}>
                                ({Boolean(linkedDevice.lastHeartbeat && (now - linkedDevice.lastHeartbeat) < 60000) ? 'Online' : 'Offline'})
                              </span>
                            )}
                          </div>
                        </div>

                        {/* Full Route Corridor (Left) & Vehicle Model (Right) - Symmetrical Layout */}
                        <div className="pt-1.5 border-t border-slate-200/60 flex items-center justify-between text-[10.5px]">
                          <div className="flex items-center space-x-1.5 text-slate-700 min-w-0">
                            <MapPin className="w-3 h-3 text-[#800020] shrink-0" />
                            <span className="font-semibold leading-snug truncate">
                              {assignedRoute?.name || 'Baclaran – Monumento Corridor'}
                            </span>
                          </div>
                          {assignedJeep.model && (
                            <span className="text-[10px] text-slate-500 font-medium shrink-0 ml-2">
                              {assignedJeep.model}
                            </span>
                          )}
                        </div>
                      </div>
                    ) : (
                      <p className="text-[10.5px] text-slate-400 italic">
                        No vehicle assigned. Assign a unit to this driver under the Units tab.
                      </p>
                    )}
                  </div>
                </div>
              );
            })
          )}
        </div>
      )}

      {/* ======================================================================== */}
      {/* MODAL 1: Create Driver Account                                           */}
      {/* ======================================================================== */}
      {showAddDriverModal && (
        <div className="fixed inset-0 z-[2500] bg-black/40 backdrop-blur-xs flex items-center justify-center p-4 animate-in fade-in duration-200">
          <div className="bg-white rounded-3xl w-full max-w-sm shadow-2xl border border-slate-200 overflow-hidden flex flex-col animate-in zoom-in-95 duration-150">
            <div className="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-50/50">
              <div className="flex items-center space-x-2">
                <div className="w-7 h-7 rounded-lg bg-[#800020] text-white shadow-2xs flex items-center justify-center">
                  <Users className="w-4 h-4" />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-slate-900">New Driver Account</h3>
                  <p className="text-[11px] text-slate-500">Provide driver login credentials</p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setShowAddDriverModal(false)}
                className="w-7 h-7 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-500 cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleCreateDriver} className="p-4 space-y-3">
              <div>
                <label className="block text-[11px] font-bold text-slate-700 mb-1">
                  Driver Full Name *
                </label>
                <input
                  type="text"
                  required
                  value={driverName}
                  onChange={(e) => setDriverName(e.target.value)}
                  placeholder="Enter full name"
                  className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden"
                />
              </div>

              <div>
                <label className="block text-[11px] font-bold text-slate-700 mb-1">
                  Driver Email / Login ID *
                </label>
                <input
                  type="email"
                  required
                  value={driverEmail}
                  onChange={(e) => setDriverEmail(e.target.value)}
                  placeholder="driver@example.com"
                  className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden"
                />
              </div>

              <div>
                <label className="block text-[11px] font-bold text-slate-700 mb-1">
                  Password *
                </label>
                <div className="relative">
                  <input
                    type={showDriverPassword ? 'text' : 'password'}
                    required
                    minLength={6}
                    value={driverPassword}
                    onChange={(e) => setDriverPassword(e.target.value)}
                    placeholder="Min. 6 characters"
                    className="w-full text-xs px-3 py-2 pr-9 border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden"
                  />
                  <button
                    type="button"
                    onClick={() => setShowDriverPassword(!showDriverPassword)}
                    className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 cursor-pointer"
                    tabIndex={-1}
                  >
                    {showDriverPassword ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                  </button>
                </div>
                <p className="text-[10px] text-slate-400 mt-1">
                  The driver will use this email and password to log in to the Driver App.
                </p>
              </div>

              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Mobile Phone
                  </label>
                  <input
                    type="tel"
                    value={driverPhone}
                    onChange={(e) => setDriverPhone(e.target.value)}
                    placeholder="Mobile number"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                  />
                </div>
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Professional License
                  </label>
                  <input
                    type="text"
                    value={driverLicense}
                    onChange={(e) => setDriverLicense(e.target.value)}
                    placeholder="License number"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                  />
                </div>
              </div>

              <div>
                <label className="block text-[11px] font-bold text-slate-700 mb-1">
                  Cooperative / Operator Affiliation
                </label>
                <input
                  type="text"
                  value={driverCoop}
                  onChange={(e) => setDriverCoop(e.target.value)}
                  placeholder="Cooperative name"
                  className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                />
              </div>

              <div className="pt-2 flex items-center justify-end space-x-2">
                <button
                  type="button"
                  onClick={() => setShowAddDriverModal(false)}
                  disabled={isSubmittingDriver}
                  className="px-3 py-2 text-xs font-semibold text-slate-600 hover:text-slate-800 disabled:opacity-50 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={isSubmittingDriver}
                  className="px-4 py-2 bg-[#800020] hover:bg-[#6b001a] disabled:opacity-50 disabled:cursor-not-allowed text-white text-xs font-bold rounded-xl shadow-xs transition cursor-pointer flex items-center space-x-1.5"
                >
                  {isSubmittingDriver && (
                    <div className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                  )}
                  <span>{isSubmittingDriver ? 'Creating...' : 'Create Account'}</span>
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* ======================================================================== */}
      {/* MODAL 2: Register New Vehicle                                            */}
      {/* ======================================================================== */}
      {showAddVehicleModal && (
        <div className="fixed inset-0 z-[2500] bg-black/40 backdrop-blur-xs flex items-center justify-center p-4 animate-in fade-in duration-200">
          <div className="bg-white rounded-3xl w-full max-w-sm shadow-2xl border border-slate-200 overflow-hidden flex flex-col animate-in zoom-in-95 duration-150 max-h-[90vh]">
            <div className="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-50/50">
              <div className="flex items-center space-x-2">
                <div className="w-7 h-7 rounded-lg bg-[#800020] text-white shadow-2xs flex items-center justify-center">
                  <Truck className="w-4 h-4" />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Register New Jeepney</h3>
                  <p className="text-[11px] text-slate-500">Add a modern PUV to the master fleet</p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setShowAddVehicleModal(false)}
                className="w-7 h-7 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-500 cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleRegisterVehicle} className="p-4 space-y-3 overflow-y-auto flex-1">
              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Plate Number *
                  </label>
                  <input
                    type="text"
                    required
                    value={jeepPlate}
                    onChange={(e) => setJeepPlate(e.target.value)}
                    placeholder="NBA-9214"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden uppercase font-bold"
                  />
                </div>
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Fleet Unit ID
                  </label>
                  <input
                    type="text"
                    value={jeepId}
                    onChange={(e) => setJeepId(e.target.value)}
                    placeholder="JEEP-NCR-0519"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden font-mono"
                  />
                </div>
              </div>

              <div>
                <label className="block text-[11px] font-bold text-slate-700 mb-1">
                  Assigned Route Corridor
                </label>
                <select
                  value={jeepRoute}
                  onChange={(e) => setJeepRoute(e.target.value)}
                  className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden bg-white"
                >
                  {routes.map((r) => (
                    <option key={r.id} value={r.id}>
                      {r.name || r.routeCode}
                    </option>
                  ))}
                  {routes.length === 0 && (
                    <option value="route-1">Route 1: Baclaran – Monumento Corridor</option>
                  )}
                </select>
              </div>

              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Class / Model
                  </label>
                  <input
                    type="text"
                    value={jeepModel}
                    onChange={(e) => setJeepModel(e.target.value)}
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl outline-hidden"
                  />
                </div>
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 mb-1">
                    Seating Capacity
                  </label>
                  <input
                    type="number"
                    value={jeepCapacity}
                    onChange={(e) => setJeepCapacity(e.target.value)}
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl outline-hidden"
                  />
                </div>
              </div>

              {/* Hardware Configuration Section */}
              <div className="pt-3 border-t border-slate-100 space-y-2">
                <div className="flex items-center justify-between">
                  <label className="text-[11px] font-bold text-slate-800 flex items-center space-x-1 uppercase tracking-wider">
                    <Cpu className="w-3.5 h-3.5 text-[#800020]" />
                    <span>ESP32 / Air7800E Hardware</span>
                  </label>
                  {jeepDeviceId && (
                    <button
                      type="button"
                      onClick={() => setJeepDeviceId('')}
                      className="text-[10px] text-rose-600 hover:underline font-semibold cursor-pointer"
                    >
                      Clear
                    </button>
                  )}
                </div>

                <select
                  value={jeepDeviceId}
                  onChange={(e) => setJeepDeviceId(e.target.value)}
                  className="w-full text-xs px-2.5 py-2 border border-slate-200 rounded-xl bg-white outline-hidden focus:border-[#800020]"
                >
                  <option value="">-- No Hardware Linked (Add Later) --</option>
                  {devices.map((dev) => (
                    <option key={dev.deviceId} value={dev.deviceId}>
                      {dev.deviceId} ({dev.hardwareType || 'AIR7800E'} • {dev.simCarrier || '4G LTE'})
                    </option>
                  ))}
                  <option value="__NEW__">+ Register & Configure New Hardware...</option>
                </select>

                {/* New Hardware Registration Fields */}
                {jeepDeviceId === '__NEW__' && (
                  <div className="p-2.5 bg-slate-50 border border-slate-200 rounded-xl space-y-2 animate-in fade-in duration-150">
                    <div className="grid grid-cols-2 gap-2">
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Model</label>
                        <select
                          value={jeepNewHardwareModel}
                          onChange={(e) => setJeepNewHardwareModel(e.target.value as any)}
                          className="w-full text-xs px-2 py-1.5 border border-slate-200 rounded-lg bg-white outline-hidden focus:border-[#800020]"
                        >
                          <option value="AIR7800E">Air7800E 4G LTE</option>
                          <option value="ESP32">ESP32-S3 Telematics Unit</option>
                        </select>
                      </div>
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Device ID / IMEI *</label>
                        <input
                          type="text"
                          required
                          placeholder="DEV-AIR7800E-02"
                          value={jeepNewHardwareId}
                          onChange={(e) => setJeepNewHardwareId(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg font-mono uppercase bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    </div>

                    {jeepNewHardwareModel === 'AIR7800E' ? (
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">4G SIM Carrier / APN</label>
                        <input
                          type="text"
                          placeholder="Smart / Globe 4G LTE"
                          value={jeepNewHardwareCarrier}
                          onChange={(e) => setJeepNewHardwareCarrier(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    ) : (
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Camera / ESP32 IP</label>
                        <input
                          type="text"
                          placeholder="192.168.100.173"
                          value={jeepNewHardwareIp}
                          onChange={(e) => setJeepNewHardwareIp(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg font-mono bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    )}
                  </div>
                )}
              </div>

              <div className="pt-2 flex items-center justify-end space-x-2">
                <button
                  type="button"
                  onClick={() => setShowAddVehicleModal(false)}
                  className="px-3 py-2 text-xs font-semibold text-slate-600 hover:text-slate-800 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-4 py-2 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl shadow-xs transition cursor-pointer"
                >
                  Register Jeep
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* ======================================================================== */}
      {/* MODAL 3: Driver Account Configuration (Profile & Jeep Unit Assignment)   */}
      {/* ======================================================================== */}
      {editingDriver && (
        <div className="fixed inset-0 z-[2500] bg-black/40 backdrop-blur-xs flex items-center justify-center p-4 animate-in fade-in duration-200">
          <div className="bg-white rounded-3xl w-full max-w-sm shadow-2xl border border-slate-200 overflow-hidden flex flex-col animate-in zoom-in-95 duration-150 max-h-[90vh]">
            {/* Header */}
            <div className="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-50/50">
              <div className="flex items-center space-x-2">
                <div className="w-7 h-7 rounded-lg bg-[#800020] text-white shadow-2xs flex items-center justify-center">
                  <Pencil className="w-4 h-4" />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Driver Account Config</h3>
                  <p className="text-[11px] text-slate-500 truncate max-w-[200px]">{editingDriver.email}</p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setEditingDriver(null)}
                className="w-7 h-7 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-500 cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Scrollable Form */}
            <form onSubmit={handleSaveDriverEdit} className="p-4 space-y-4 overflow-y-auto flex-1">
              {/* SECTION 1: Driver Profile */}
              <div className="space-y-2.5">
                <label className="text-[11px] font-bold text-slate-800 flex items-center space-x-1 uppercase tracking-wider">
                  <Users className="w-3.5 h-3.5 text-[#800020]" />
                  <span>Driver Profile</span>
                </label>

                <div>
                  <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Full Name *</label>
                  <input
                    type="text"
                    required
                    value={editDriverName}
                    onChange={(e) => setEditDriverName(e.target.value)}
                    placeholder="Enter full name"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden font-semibold"
                  />
                </div>

                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Mobile Phone</label>
                    <input
                      type="tel"
                      value={editDriverPhone}
                      onChange={(e) => setEditDriverPhone(e.target.value)}
                      placeholder="Mobile number"
                      className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                    />
                  </div>
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Driver's License</label>
                    <input
                      type="text"
                      value={editDriverLicense}
                      onChange={(e) => setEditDriverLicense(e.target.value)}
                      placeholder="License number"
                      className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden font-mono"
                    />
                  </div>
                </div>

                <div>
                  <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Cooperative Affiliation</label>
                  <input
                    type="text"
                    value={editDriverCoop}
                    onChange={(e) => setEditDriverCoop(e.target.value)}
                    placeholder="Cooperative name"
                    className="w-full text-xs px-3 py-2 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                  />
                </div>

                <div>
                  <label className="text-[10px] font-bold text-slate-600 block mb-0.5">
                    Reset Password (Optional)
                  </label>
                  <div className="relative">
                    <input
                      type={showEditDriverPassword ? 'text' : 'password'}
                      minLength={6}
                      value={editDriverPassword}
                      onChange={(e) => setEditDriverPassword(e.target.value)}
                      placeholder="Leave blank to keep existing password"
                      className="w-full text-xs px-3 py-2 pr-9 border border-slate-200 rounded-xl focus:border-[#800020] focus:ring-1 focus:ring-[#800020] outline-hidden"
                    />
                    <button
                      type="button"
                      onClick={() => setShowEditDriverPassword(!showEditDriverPassword)}
                      className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 cursor-pointer"
                      tabIndex={-1}
                    >
                      {showEditDriverPassword ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                    </button>
                  </div>
                  <p className="text-[10px] text-slate-400 mt-1">
                    Updates the login password for {editingDriver.email}.
                  </p>
                </div>
              </div>

              {/* Informative Current Unit Assignment Display (Read-Only) */}
              <div className="pt-3 border-t border-slate-100">
                <div className="p-3 bg-slate-50 border border-slate-200 rounded-2xl flex items-center justify-between text-xs">
                  <div className="flex items-center space-x-2.5 min-w-0">
                    <div className="w-8 h-8 rounded-xl bg-slate-200/60 text-slate-700 flex items-center justify-center shrink-0">
                      <Truck className="w-4 h-4 text-[#800020]" />
                    </div>
                    <div className="min-w-0">
                      <p className="text-[10px] font-bold uppercase tracking-wider text-slate-400 leading-none">
                        Current Unit Assignment
                      </p>
                      <p className="text-xs font-bold text-slate-900 font-mono mt-0.5 truncate">
                        {editingDriver.assignedPlate
                          ? `${editingDriver.assignedPlate} (${jeepneys.find((j) => j.plateNumber === editingDriver.assignedPlate)?.model || 'Modern PUV'})`
                          : 'No Unit Assigned (Standby)'}
                      </p>
                    </div>
                  </div>
                  <span className="text-[10px] text-slate-400 italic shrink-0 ml-2">
                    Managed via Units
                  </span>
                </div>
              </div>

              {/* Danger Zone: Delete Driver */}
              <div className="pt-3 border-t border-slate-100">
                <button
                  type="button"
                  disabled={isDeletingDriver}
                  onClick={handleDeleteDriverAccount}
                  className="w-full py-2 px-3 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl shadow-xs transition cursor-pointer flex items-center justify-center space-x-1.5 disabled:opacity-50"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                  <span>{isDeletingDriver ? 'Deleting...' : 'Delete Driver Account'}</span>
                </button>
              </div>

              {/* Footer Actions */}
              <div className="pt-2 flex items-center justify-end space-x-2">
                <button
                  type="button"
                  onClick={() => setEditingDriver(null)}
                  className="px-3.5 py-2 text-xs font-semibold text-slate-600 hover:text-slate-800 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={isSavingDriver}
                  className="px-4 py-2 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl shadow-xs transition cursor-pointer flex items-center space-x-1.5"
                >
                  {isSavingDriver ? (
                    <>
                      <div className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                      <span>Saving...</span>
                    </>
                  ) : (
                    <>
                      <Save className="w-3.5 h-3.5" />
                      <span>Save Changes</span>
                    </>
                  )}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
      {editingJeepney && (
        <div className="fixed inset-0 z-[2500] bg-black/40 backdrop-blur-xs flex items-center justify-center p-4 animate-in fade-in duration-200">
          <div className="bg-white rounded-3xl w-full max-w-sm shadow-2xl border border-slate-200 overflow-hidden flex flex-col animate-in zoom-in-95 duration-150 max-h-[90vh]">
            {/* Header */}
            <div className="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-50/50">
              <div className="flex items-center space-x-2">
                <div className="w-7 h-7 rounded-lg bg-[#800020] text-white shadow-2xs flex items-center justify-center">
                  <Pencil className="w-4 h-4" />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Vehicle Configuration</h3>
                  <p className="text-[11px] text-slate-500">
                    {editingJeepney.plateNumber} • ID: {editingJeepney.id}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setEditingJeepney(null)}
                className="w-7 h-7 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-500 cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Scrollable Form */}
            <form onSubmit={handleSaveJeepneyEdit} className="p-4 space-y-4 overflow-y-auto flex-1">
              {/* SECTION 1: Vehicle Specifications */}
              <div className="space-y-2.5">
                <label className="text-[11px] font-bold text-slate-800 flex items-center space-x-1 uppercase tracking-wider">
                  <Truck className="w-3.5 h-3.5 text-[#800020]" />
                  <span>Vehicle Specifications</span>
                </label>

                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Plate Number *</label>
                    <input
                      type="text"
                      required
                      value={editJeepPlate}
                      onChange={(e) => setEditJeepPlate(e.target.value)}
                      className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-xl focus:border-[#800020] uppercase font-mono font-bold outline-hidden"
                    />
                  </div>
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Seating Capacity</label>
                    <input
                      type="number"
                      required
                      min={8}
                      max={60}
                      value={editJeepCapacity}
                      onChange={(e) => setEditJeepCapacity(e.target.value)}
                      className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden font-medium"
                    />
                  </div>
                </div>

                <div>
                  <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Model / Vehicle Class</label>
                  <input
                    type="text"
                    value={editJeepModel}
                    onChange={(e) => setEditJeepModel(e.target.value)}
                    placeholder="e.g. Modern Isuzu QKR Euro-4"
                    className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-xl focus:border-[#800020] outline-hidden"
                  />
                </div>

                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Route Corridor</label>
                    <select
                      value={editJeepRoute}
                      onChange={(e) => setEditJeepRoute(e.target.value)}
                      className="w-full text-xs px-2 py-1.5 border border-slate-200 rounded-xl bg-white outline-hidden focus:border-[#800020]"
                    >
                      {routes.map((r) => (
                        <option key={r.id} value={r.id}>
                          {r.name || r.routeCode}
                        </option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Fleet Status</label>
                    <select
                      value={editJeepStatus}
                      onChange={(e) => setEditJeepStatus(e.target.value as any)}
                      className="w-full text-xs px-2 py-1.5 border border-slate-200 rounded-xl bg-white outline-hidden focus:border-[#800020]"
                    >
                      <option value="IN_SERVICE">In Service</option>
                      <option value="MAINTENANCE">Maintenance</option>
                      <option value="OFF_DUTY">Off Duty</option>
                    </select>
                  </div>
                </div>
              </div>

              {/* SECTION 2: Configured ESP / Air7800E Hardware */}
              <div className="pt-3 border-t border-slate-100 space-y-2.5">
                <div className="flex items-center justify-between">
                  <label className="text-[11px] font-bold text-slate-800 flex items-center space-x-1 uppercase tracking-wider">
                    <Signal className="w-3.5 h-3.5 text-[#800020]" />
                    <span>Configured Hardware (ESP / Air7800E)</span>
                  </label>
                  {editJeepDeviceId && editJeepDeviceId !== '__NEW__' && (
                    <button
                      type="button"
                      onClick={() => setEditJeepDeviceId('')}
                      className="text-[10px] text-rose-600 hover:underline font-semibold cursor-pointer"
                    >
                      Unlink Hardware
                    </button>
                  )}
                </div>

                <select
                  value={editJeepDeviceId}
                  onChange={(e) => setEditJeepDeviceId(e.target.value)}
                  className="w-full text-xs px-2.5 py-2 border border-slate-200 rounded-xl bg-white outline-hidden focus:border-[#800020]"
                >
                  <option value="">-- No Hardware (Unlinked) --</option>
                  {devices.map((dev) => (
                    <option key={dev.deviceId} value={dev.deviceId}>
                      {dev.deviceId} ({dev.hardwareType || 'AIR7800E'} • {dev.simCarrier || '4G LTE'})
                    </option>
                  ))}
                  <option value="__NEW__">+ Register & Configure New Hardware...</option>
                </select>

                {/* New Hardware Registration Fields */}
                {editJeepDeviceId === '__NEW__' && (
                  <div className="p-2.5 bg-slate-50 border border-slate-200 rounded-xl space-y-2 animate-in fade-in duration-150">
                    <div className="grid grid-cols-2 gap-2">
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Model</label>
                        <select
                          value={editJeepNewHardwareModel}
                          onChange={(e) => setEditJeepNewHardwareModel(e.target.value as any)}
                          className="w-full text-xs px-2 py-1.5 border border-slate-200 rounded-lg bg-white outline-hidden focus:border-[#800020]"
                        >
                          <option value="AIR7800E">Air7800E 4G LTE</option>
                          <option value="ESP32">ESP32-S3 Telematics Unit</option>
                        </select>
                      </div>
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Device ID / IMEI *</label>
                        <input
                          type="text"
                          required
                          placeholder="DEV-AIR7800E-02"
                          value={editJeepNewHardwareId}
                          onChange={(e) => setEditJeepNewHardwareId(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg font-mono uppercase bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    </div>

                    {editJeepNewHardwareModel === 'AIR7800E' ? (
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">4G SIM Carrier / APN</label>
                        <input
                          type="text"
                          placeholder="Smart / Globe 4G LTE"
                          value={editJeepNewHardwareCarrier}
                          onChange={(e) => setEditJeepNewHardwareCarrier(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    ) : (
                      <div>
                        <label className="text-[10px] font-bold text-slate-600 block mb-0.5">Camera / ESP32 IP</label>
                        <input
                          type="text"
                          placeholder="192.168.100.173"
                          value={editJeepNewHardwareIp}
                          onChange={(e) => setEditJeepNewHardwareIp(e.target.value)}
                          className="w-full text-xs px-2.5 py-1.5 border border-slate-200 rounded-lg font-mono bg-white outline-hidden focus:border-[#800020]"
                        />
                      </div>
                    )}
                  </div>
                )}

                {/* Hardware Telemetry Badge */}
                {editJeepDeviceId && editJeepDeviceId !== '__NEW__' && (() => {
                  const dev = devices.find((d) => d.deviceId === editJeepDeviceId);
                  const isDevOnline = Boolean(dev?.lastHeartbeat && (now - dev.lastHeartbeat) < 60000);
                  return (
                    <div className={`p-2.5 rounded-xl flex items-center justify-between text-[11px] border ${
                      isDevOnline
                        ? 'bg-emerald-50/80 border-emerald-200/80 text-emerald-950'
                        : 'bg-slate-50 border-slate-200 text-slate-700'
                    }`}>
                      <div className="flex items-center space-x-2">
                        {isDevOnline ? (
                          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse shrink-0" />
                        ) : (
                          <span className="w-2 h-2 rounded-full bg-slate-300 shrink-0" />
                        )}
                        <span className="font-bold font-mono">
                          {editJeepDeviceId}
                        </span>
                      </div>
                      <span className={`text-[10px] font-semibold ${isDevOnline ? 'text-emerald-800' : 'text-slate-400'}`}>
                        {isDevOnline ? 'Dual-Beam & 4G Online' : 'Hardware Offline (Powered Off)'}
                      </span>
                    </div>
                  );
                })()}
              </div>

              {/* SECTION 3: Assigned Driver */}
              <div className="pt-3 border-t border-slate-100 space-y-2.5">
                <div className="flex items-center justify-between">
                  <label className="text-[11px] font-bold text-slate-800 flex items-center space-x-1 uppercase tracking-wider">
                    <Users className="w-3.5 h-3.5 text-[#800020]" />
                    <span>Assigned Driver</span>
                  </label>
                  {editJeepDriverUid && (
                    <button
                      type="button"
                      onClick={() => setEditJeepDriverUid('')}
                      className="text-[10px] text-rose-600 hover:underline font-semibold cursor-pointer"
                    >
                      Vacate Driver
                    </button>
                  )}
                </div>

                <select
                  value={editJeepDriverUid}
                  onChange={(e) => setEditJeepDriverUid(e.target.value)}
                  className="w-full text-xs px-2.5 py-2 border border-slate-200 rounded-xl bg-white outline-hidden focus:border-[#800020]"
                >
                  <option value="">-- Vacant (No Driver Assigned) --</option>
                  {drivers.map((drv) => {
                    const isCurrent = drv.uid === editingJeepney.currentDriverUid;
                    const otherJeep = drv.assignedPlate && drv.assignedPlate !== editingJeepney.plateNumber
                      ? ` [Reassigns from ${drv.assignedPlate}]`
                      : isCurrent
                      ? ' [Currently Assigned]'
                      : ' [Available]';
                    return (
                      <option key={drv.uid} value={drv.uid}>
                        {drv.name} ({drv.email}){otherJeep}
                      </option>
                    );
                  })}
                </select>

                {/* 1-to-1 driver notice if selected driver is currently driving another jeep */}
                {editJeepDriverUid && (() => {
                  const drv = drivers.find((d) => d.uid === editJeepDriverUid);
                  if (drv?.assignedPlate && drv.assignedPlate !== editingJeepney.plateNumber) {
                    return (
                      <div className="p-2 bg-amber-50 border border-amber-200 rounded-xl text-[10.5px] text-amber-800 flex items-center space-x-1.5">
                        <AlertCircle className="w-3.5 h-3.5 text-amber-600 shrink-0" />
                        <span>
                          <strong>1-to-1 Fleet Rule:</strong> {drv.name} is currently driving <strong>{drv.assignedPlate}</strong>. Saving will move them to {editingJeepney.plateNumber}.
                        </span>
                      </div>
                    );
                  }
                  return null;
                })()}

                {/* Selected Driver Info Card */}
                {editJeepDriverUid && (() => {
                  const drv = drivers.find((d) => d.uid === editJeepDriverUid);
                  if (!drv) return null;
                  return (
                    <div className="p-2.5 bg-slate-50 border border-slate-200 rounded-xl text-[11px] space-y-1">
                      <p className="font-bold text-slate-900">{drv.name}</p>
                      <div className="grid grid-cols-2 gap-1 text-[10px] text-slate-600">
                        <span>Phone: {drv.phone || '0917-000-0000'}</span>
                        <span>License: {drv.licenseNumber || 'Active'}</span>
                      </div>
                    </div>
                  );
                })()}
              </div>

              {/* SECTION 4: Danger Zone - Delete Vehicle */}
              <div className="pt-3 border-t border-slate-100">
                <button
                  type="button"
                  disabled={isDeletingJeepney}
                  onClick={handleDeleteJeepney}
                  className="w-full py-2 px-3 border border-rose-200 text-rose-600 hover:bg-rose-50 text-xs font-bold rounded-xl transition cursor-pointer flex items-center justify-center space-x-1.5"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                  <span>{isDeletingJeepney ? 'Removing...' : 'Remove Vehicle from Fleet'}</span>
                </button>
              </div>

              {/* Footer Actions */}
              <div className="pt-2 flex items-center justify-end space-x-2">
                <button
                  type="button"
                  onClick={() => setEditingJeepney(null)}
                  className="px-3.5 py-2 text-xs font-semibold text-slate-600 hover:text-slate-800 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={isSavingJeepney}
                  className="px-4 py-2 bg-[#800020] hover:bg-[#6b001a] text-white text-xs font-bold rounded-xl shadow-xs transition cursor-pointer flex items-center space-x-1.5"
                >
                  {isSavingJeepney ? (
                    <>
                      <div className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                      <span>Saving...</span>
                    </>
                  ) : (
                    <>
                      <Save className="w-3.5 h-3.5" />
                      <span>Save Changes</span>
                    </>
                  )}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
