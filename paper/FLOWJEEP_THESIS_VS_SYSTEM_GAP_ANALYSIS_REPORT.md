# FLOWJEEP: Comprehensive System Assessment, Gap Analysis, and Revision Report

**Document Title**: FlowJeep Thesis-to-System Assessment & Gap Analysis  
**Project**: FlowJeep — Public Paratransit Telemetry, Doorway AI Vision & Commuter Demand Platform  
**Target Corridor**: Malinta–Novaliches Route (MAVANODA Transport Cooperative)  
**Evaluation Standard**: ISO/IEC 25010:2023 Software Product Quality Model  
**Date of Audit**: October 15, 2026  
**Status**: Preliminary Assessment (Pre-Modification Phase)

---

## Executive Summary

This report establishes the ground-truth technical comparison between the **FlowJeep Thesis Manuscript** (*"FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load Prediction System with Commuter Demand Mapping"*, PUP Department of Computer Engineering) and the **Actual Implemented Software and Hardware System** present in the FlowJeep repository.

In accordance with the evaluation protocol, the **current implemented system is treated as the primary source of truth** for what has actually been engineered, while the thesis represents the intended baseline of requirements, research questions, hypotheses, and scope.

---

## 1. Current System Summary

Based on a comprehensive inspection across all codebase modules (`src/`, `camera_vision_backend/`, `gps_backend/`, and `iot_architecture/`), the implemented system operates across three core tiers:

### 1.1 Commuter & Operational Web Application (`src/`)
- **Technology Stack**: React 19.0.1, TypeScript 7.0.2, Vite 8.3.0, Tailwind CSS 4.3.3, Leaflet 1.9.4.
- **Commuter Live Map (`MainInterface.tsx`)**:
  - Displays OpenStreetMap tiles centered on Metro Manila transit corridors.
  - Implements sub-millisecond client-side vector corridor snapping using the **RBush R-Tree** spatial indexing engine (`jeepneyCorridors.ts`).
  - Renders live approaching vehicle markers, route paths, dynamic ETA, and 3-tier occupancy status badges (`Seats Available` <80%, `Near-Full` 80–95%, `Full / Standing` >95%).
- **Commuter "I'm Waiting" Broadcast (`WaitingScreen.tsx`)**:
  - Allows waiting commuters to publish their pickup GPS coordinates to `/waiting_commuters` in Firebase Realtime Database.
  - Automatically manages broadcast lifecycle, including timeout expiration (20 minutes) and cancellation on exit.
- **Driver Navigation & Radar Interface (`DriverMapScreen.tsx`, `DriverDashboard.tsx`)**:
  - Provides a dedicated mobile interface for jeepney drivers.
  - Subscribes in real time to `/waiting_commuters` from Firebase RTDB and renders pulsating radar waiting markers for passengers along the corridor.
- **Hybrid Weather Intelligence (`hybridWeatherService.ts`)**:
  - Merges live and 5-day weather forecasts from the **OpenWeatherMap API** with long-term climate baselines from the **Open-Meteo Historical Archive API**.
- **Admin Management Portal (`AdminPortal.tsx`)**:
  - A 975-line enterprise administration dashboard for cooperative fleet dispatchers to register vehicles, manage driver credentials, and assign IoT hardware units.
- **Role-Based Authentication (`authService.ts`)**:
  - Supports Firebase Authentication (Email/Password & Google OAuth) alongside preconfigured offline credentials for Admin, Driver, Operator, and Commuter roles.

### 1.2 Edge Hardware & Computer Vision Pipeline (`camera_vision_backend/`)
- **Firmware (`flowjeep_esp32cam.ino`)**:
  - Runs on the **AI Thinker ESP32-CAM** (OV2640 sensor).
  - Integrates dual **E18-D80NK infrared sensors** (GPIO 2 & 4) running an active-low directional finite state machine (FSM).
  - Connects to a **u-blox NEO-6M GPS module** on GPIO 15 (UART) and an **Air780E LTE Cat-1 cellular module** on GPIO 13/14 (UART).
  - Transmits lightweight telemetry packets (`T;lat;lng;speed;heading;sats;hdop;fix;irEntry;irExit`) and doorway event triggers (`E;`) over MQTT.
- **Cellular Telemetry & Vision Bridge (`bridge.py`)**:
  - Connects via MQTT (HiveMQ broker).
  - When an optical beam-break event occurs, receives a burst of QVGA JPEG snapshots from the camera.
  - Executes **Ultralytics YOLOv8n** (`yolov8n.pt`) person detection to verify whether actual passengers passed through the doorway.
  - Reconciles IR beam counts with vision detections and atomically updates `/live_telemetry/{jeepneyId}` in Firebase RTDB without clobbering real GPS coordinates.

### 1.3 Cloud Synchronization & Database Tier
- **Database Engine**: Google Firebase Realtime Database (RTDB), Singapore region (`asia-southeast1`).
- **Normalized Schema**:
  - `/live_telemetry/{jeepneyId}`: High-frequency telemetry (coordinates, speed, heading, occupied seats, capacity percentage, load category).
  - `/doorway_events/{eventId}`: Chronological audit trail of boarding/alighting events with vision verification logs.
  - `/waiting_commuters/{pingId}`: Active passenger broadcast pings with pickup coordinates and status.
  - `/demand_hotspots/{corridorId}`: Aggregated spatial clusters for dispatchers.
  - `/users/{uid}`, `/jeepneys/{id}`, `/devices/{id}`, `/routes/{id}`, `/system_config`.

---

## 2. Thesis Requirements Summary

Extracted from Chapters 1, 2, and 3 of the thesis manuscript (*Final Manuscript - 3101 - page number.docx*):

- **Research Title**: *FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load Prediction System with Commuter Demand Mapping*
- **Problem Statement (SOP)**: Addresses the lack of real-time passenger information infrastructure in paratransit, reducing commuter wait times and overcrowding.
- **Operational Scope**:
  - Target Route: **Malinta–Novaliches** jeepney corridor in Metro Manila.
  - Fleet Deployment: **Two prototype traditional jeepney units** operated by **MAVANODA Transport Cooperative**.
  - Evaluation Window: Academic Year 2026–2027.
- **Hardware Specifications (Chapter 3, Table 1)**:
  - Microcontroller: ESP32-S3-WROOM-1 (N8R8)
  - Camera: Arducam OV2640 via native DVP interface
  - Optical Sensors: Dual E18-D80NK infrared sensors
  - GPS Module: u-blox NEO-6M
  - Cellular Transceiver: SIMCom SIM7600 4G LTE module (MQTT)
  - Power: 12V to 5V XL4016 Buck Converter with 5A inline fuse and toggle switch
- **Software & Cloud Specifications (Chapter 3, Table 2)**:
  - Commuter Client: **Flutter SDK** (Dart) for Android and iOS using OpenStreetMap tiles
  - Operator Dashboard: **Blynk IoT** mobile platform (Virtual Pins V0–V13)
  - Backend Inference Server: **Python / Flask**
  - Machine Learning: **Scikit-learn Random Forest Regressor** predicting passenger load using temporal, weather, and ridership features ($R^2 \ge 0.50$ acceptance threshold)
  - Computer Vision: **Ultralytics YOLOv8n + ByteTrack** multi-object tracking
  - External APIs: **OpenWeatherMap API** (temperature, humidity, condition code), **OSRM** (snapping & routing), **Nominatim** (reverse geocoding)
  - Database: **Firebase Realtime Database** with Firebase Authentication
- **Core Hypotheses**:
  - **Hypothesis 1**: ISO/IEC 25010:2023 system acceptability reaches at least "Good".
  - **Hypothesis 2**: Mean Haversine GPS positional error $<13\text{ meters}$.
  - **Hypothesis 3**: Mean absolute ETA calculation deviation $<90\text{ seconds}$.
  - **Hypothesis 4**: Fused IR-vision counting agreement with ground-truth observers.
  - **Hypothesis 5**: TAM Perceived Usefulness and Ease of Use reach at least "Good".
  - **Hypothesis 6**: Commuter waiting location marker display reliability $\ge 90\%$.

---

## 3. Thesis vs. Current System Gap Analysis

| Feature / Dimension | Thesis Manuscript Specification | Current Implemented System | Gap Category | Target Action |
| :--- | :--- | :--- | :--- | :--- |
| **Commuter Frontend Framework** | Flutter SDK (Dart) compiling to native Android / iOS app | Responsive React 19 + TypeScript + Vite 8 Web App (`src/`) with PWA capabilities | **D. IMPLEMENTED DIFFERENTLY** | **THESIS → SYSTEM**<br>Update thesis to reflect the zero-install web application. |
| **Operator Interface** | Blynk IoT mobile dashboard with virtual pins (V0–V13) | Integrated Web Portals: Driver Radar (`DriverMapScreen.tsx`) & Operator Portal (`OperatorPortal.tsx`) | **D. IMPLEMENTED DIFFERENTLY** | **THESIS → SYSTEM**<br>Document native web dashboards; keep Blynk as optional relay. |
| **Edge Microcontroller & Board** | ESP32-S3-WROOM-1 (N8R8) with native DVP camera interface | AI Thinker ESP32-CAM board with OV2640 sensor (`flowjeep_esp32cam.ino`) | **D. IMPLEMENTED DIFFERENTLY** | **THESIS → SYSTEM**<br>Document both hardware variants in Chapter 3 Table 1. |
| **Cellular Modem** | SIMCom SIM7600 4G LTE module | LuatOS Air780E LTE Cat-1 cellular module (`flowjeep_esp32cam.ino`, `bridge.py`) | **D. IMPLEMENTED DIFFERENTLY** | **THESIS → SYSTEM**<br>Document Air780E as the cost-effective Cat-1 modem. |
| **Corridor & Route Designation** | Malinta–Novaliches corridor (MAVANODA) | In `ForecastScreen.tsx`: Malinta–Novaliches. In `MainInterface.tsx`, `config.py`, `bridge.py`: Baclaran–Monumento (Route 1) | **F. POTENTIAL ISSUE** | **SYSTEM → THESIS & CONFIG**<br>Standardize default route constants to Malinta–Novaliches across all config files. |
| **Fused Passenger Counting** | Dual E18-D80NK IR beams cross-validated by YOLOv8n doorway snapshots | Verified implemented in `flowjeep_esp32cam.ino` + `bridge.py` via MQTT image bursts | **A. MATCHING** | **SYSTEM → SYSTEM**<br>Deprecate legacy `main.py` in favor of `bridge.py`. |
| **Passenger Load Prediction Model** | Scikit-learn Random Forest regression using temporal and weather features | Model implemented in Python (`rf_model_service.py`), but frontend `forecastService.ts` returns empty values | **D. IMPLEMENTED DIFFERENTLY / PARTIAL** | **BOTH**<br>Connect the ML inference endpoint to the frontend forecast views. |
| **Weather API Integration** | OpenWeatherMap API (Current weather) | Hybrid Weather Engine: OpenWeatherMap (live + 5-day) + Open-Meteo Historical Archive | **B. IMPLEMENTED BUT NOT DOCUMENTED** | **THESIS → SYSTEM**<br>Update thesis to document historical weather data fusion. |
| **Commuter Demand Mapping ("I'm Waiting")** | One-tap GPS coordinate submission; real-time marker on driver map | Fully implemented: Commuter submits via `WaitingScreen.tsx`; Driver sees pulsating radar pings in `DriverMapScreen.tsx` | **A. MATCHING** | None (Fully functional). |
| **Route-Constrained Geospatial Snapping** | Snap raw pin to nearest roadside stop; label offset distance | Implemented via RBush R-Tree in `jeepneyCorridors.ts`. Lacks exact offset label format | **D. IMPLEMENTED DIFFERENTLY** | **SYSTEM → THESIS**<br>Add exact offset label *"Nearest stop point selected (Xm from chosen location)"*. |
| **ETA Calculation** | Real-time GPS speed + historical profile + OSRM road distance | In `MainInterface.tsx` (L1185): Flat formula `(distKm / 22) * 60`. Backend OSRM engine exists in `osrm_service.py` | **D. IMPLEMENTED DIFFERENTLY** | **SYSTEM → THESIS**<br>Upgrade frontend ETA calculation using corridor travel profiles. |
| **Database Architecture** | Firebase Realtime Database NoSQL | Standardized production schema (`/live_telemetry`, `/waiting_commuters`, `/doorway_events`, etc.) | **A. MATCHING** | **THESIS → SYSTEM**<br>Update Chapter 3 database tables to match handoff schema. |
| **Authentication & Access Control** | Firebase Authentication for commuter GPS data access | Fully implemented: Firebase Auth + Google OAuth + role profiles in `authService.ts` | **A. MATCHING** | None. |

---

## 4. Missing Features (Documented but Not Fully Implemented in Active Web App)

1. **Active ML Inference Endpoint in Commuter UI**:
   - The Random Forest regression model exists in Python (`iot_architecture/backend_server/rf_model_service.py`), but the frontend forecast service (`src/services/forecastService.ts`, L61–64) explicitly returns `undefined` because the API link is not connected to the live UI.
2. **Explicit "Nearest Stop Snapped Distance" Notification**:
   - The system snaps coordinates using RBush in `jeepneyCorridors.ts`, but the commuter map UI does not display the exact feedback label mandated in the manuscript: *"Nearest stop point selected (Xm from chosen location)"*.
3. **OSRM-Driven Congestion ETA in Frontend**:
   - The backend server has an OSRM client (`osrm_service.py`), but `MainInterface.tsx` (L1185) computes ETA using a flat formula: `Math.max(1, Math.round((distKm / 22) * 60))`.

---

## 5. Undocumented Features (Implemented but Missing from Thesis)

1. **React 19 / TypeScript / Vite Modern Web Architecture**:
   - The entire responsive PWA web client (`src/`), which replaced the mobile-only Flutter app for ease of deployment on commuter mobile browsers without app store distribution.
2. **Open-Meteo Historical Climate Archive Integration**:
   - `hybridWeatherService.ts` and `openMeteoHistoricalService.ts` query Open-Meteo for multi-year historical Manila rainfall and temperature baselines to complement OpenWeather live feeds.
3. **Driver Radar Navigation Screen**:
   - `DriverMapScreen.tsx` provides a dedicated mobile interface for drivers showing pulsating radar markers of commuters waiting along the route with destination tags.
4. **Comprehensive Admin Fleet Assignment Portal**:
   - `AdminPortal.tsx` provides driver credential creation, jeepney registration, and IoT device association.
5. **Air780E Cat-1 Cellular Hardware Integration**:
   - Use of the ultra-low-cost Air780E module over the SIM7600 for MQTT telemetry in `flowjeep_esp32cam.ino`.
6. **Sub-millisecond Client-Side R-Tree Spatial Indexing**:
   - Use of the RBush R-Tree data structure in `jeepneyCorridors.ts` to execute 2D segment projections in JavaScript without network round trips.

---

## 6. Changed Features (Implemented Differently)

1. **Flutter Mobile App $\rightarrow$ React 19 Responsive Web App**:
   - *Rationale*: A progressive web application running on mobile Chrome/Safari eliminates app store installation barriers for paratransit commuters, directly accelerating crowdsourced "I'm Waiting" adoption.
2. **Blynk IoT App $\rightarrow$ Built-in React Driver & Operator Portals**:
   - *Rationale*: Replaced commercial closed-source third-party software (Blynk) with custom web dashboards directly connected to Firebase RTDB.
3. **ESP32-S3 + DVP Camera $\rightarrow$ AI Thinker ESP32-CAM**:
   - *Rationale*: The AI Thinker ESP32-CAM is more widely available and affordable in local electronics markets, lowering deployment costs for jeepney operators.
4. **YOLOv8 Doorway Pipeline Architecture**:
   - *Evolution*: The original concept required streaming high-bandwidth video over 4G. The implemented system in `flowjeep_esp32cam.ino` captures small QVGA JPEG snapshots triggered *only* upon IR beam-break events and sends them over MQTT, drastically conserving cellular data.

---

## 7. Technical Issues & Internal System Inconsistencies

### A. Critical Technical Issues
1. **TypeScript Build Errors in `AdminPortal.tsx` and `databaseService.ts`**:
   - *Evidence*: Running `npm run lint` failed with 15 TypeScript errors.
   - In `AdminPortal.tsx`:
     - Line 193: Type `'OUT_OF_SERVICE'` is used instead of valid `JeepneyStatus` (`'MAINTENANCE' | 'IN_SERVICE' | 'OFF_DUTY'`).
     - Lines 214, 525, 645: Property `'ipAddress'` does not exist on `DeviceRecord` (schema defines `esp32CamIp`).
     - Lines 396, 404, 718: Property `'capacity'` used instead of `totalSeats`; `'currentPassengerCount'` used instead of `occupiedSeats`.
     - Lines 417, 888: Property `'code'` used instead of `routeCode`.
     - Line 252: Property `'displayName'` used on `AuthUser` instead of `name`.
   - In `databaseService.ts`:
     - Lines 1100, 1116: Property `'timestamp'` does not exist on `LiveTelemetryRecord` (schema defines `lastUpdate`).
   - *Impact*: `AdminPortal.tsx` was completely disabled in `App.tsx` and replaced with `OperatorBlankScreen.tsx` to prevent runtime crashes.

2. **Telemetry Clobbering / Race Condition in `main.py`**:
   - *Evidence*: In `camera_vision_backend/main.py` (L208–223), whenever the camera counts a passenger, it pushes a hardcoded `currentCoord: [14.6544, 120.9839]` to Firebase. If a real GPS device or `gps_bridge.py` is simultaneously transmitting live GPS coordinates, `main.py` overwrites the vehicle location with a static point.
   - *Resolution Note*: `bridge.py` was correctly written on Oct 13, 2026 to update *only* passenger fields, but `main.py` remains in the repository and may confuse evaluators.

3. **Route Name Discrepancy (Malinta–Novaliches vs. Baclaran–Monumento)**:
   - *Evidence*: The thesis title and methodology strictly specify the **Malinta–Novaliches** corridor. While `ForecastScreen.tsx` uses `malinta-novaliches`, `camera_vision_backend/config.py`, `gps_backend/config.py`, and `MainInterface.tsx` (L1153) default to `Baclaran – Monumento via EDSA`.

---

## 8. Objective Compliance Matrix

| Specific Thesis Objective / Research Question | Current Implementation Status | Evaluation Status | Evidence / Location in Codebase | Required Action |
| :--- | :--- | :--- | :--- | :--- |
| **RQ 2.1: Camera Vision, IR Sensors, & GPS Module** | Hardware firmware built for ESP32-CAM with Air780E/SIM7600, NEO-6M, and dual E18-D80NK | **Fully Implemented** | `flowjeep_esp32cam.ino`, `gps.ino`, `hardware_schematic.md` | Update thesis Table 1 to document the Air780E and ESP32-CAM configuration. |
| **RQ 2.2: Software App & ML Prediction Model** | Frontend React app fully functional; ML model implemented in Python but disconnected from UI | **Partially Implemented** | UI: `ForecastScreen.tsx`; ML: `rf_model_service.py`; Service: `forecastService.ts` | Connect the frontend forecast screen to pre-computed forecast records or the Python ML service. |
| **RQ 2.3: Communication & Cloud Infrastructure** | MQTT cellular pipeline to Python bridge syncing to Firebase RTDB in Singapore region | **Fully Implemented** | `bridge.py`, `firebase.ts`, `database.rules.json` | Update thesis Chapter 3 to document the HiveMQ MQTT-to-Firebase bridge. |
| **RQ 4.1: Real-time Location Tracking & Route Path** | Real-time GPS stream displayed as moving marker on Leaflet map over corridor polyline | **Fully Implemented** | `MainInterface.tsx`, `jeepneyCorridors.ts`, `bridge.py` | Verify field GPS error ($<13\text{ m}$) during evaluation runs. |
| **RQ 4.2: Automated Passenger Inflow/Outflow Counting** | Directional IR beam triggering + YOLOv8 person verification with 3-tier occupancy indicator | **Fully Implemented** | `bridge.py`, `flowjeep_esp32cam.ino`, `MainInterface.tsx` | Clean up legacy `main.py` to prevent accidental execution. |
| **RQ 4.3: Random Forest Passenger Load Prediction** | Scikit-learn Random Forest model trained on temporal + weather features ($R^2 \ge 0.50$) | **Partially Implemented** | `train_rf_model.py`, `rf_model_service.py` | Populate `/forecast_records` in Firebase RTDB so the commuter UI displays predicted occupancy graphs. |
| **RQ 4.4: Dynamic ETA & Geospatial Snapping** | R-Tree corridor snapping working, but ETA uses flat speed formula without offset distance label | **Partially Implemented** | `jeepneyCorridors.ts`, `MainInterface.tsx` L1185 | Update `MainInterface.tsx` to display the snapped offset distance ($X\text{ m}$) and calculate ETA dynamically. |
| **RQ 4.5: Commuter Demand Mapping ("I'm Waiting")** | One-tap broadcast from commuter UI rendering live pulsating markers on driver screen | **Fully Implemented** | Commuter: `WaitingScreen.tsx`; Driver: `DriverMapScreen.tsx` | Benchmark latency and reliability for Hypothesis 6 ($\ge 90\%$). |

---

## 9. Recommended Changes

### A. System Changes (Code Modifications Required)
1. **Fix `AdminPortal.tsx` TypeScript Type Errors & Restore in `App.tsx`**:
   - Align property names in `AdminPortal.tsx` with `src/types/database.ts` (`esp32CamIp`, `occupiedSeats`, `totalSeats`, `routeCode`, `name`).
   - Fix `timestamp` $\rightarrow$ `lastUpdate` in `databaseService.ts`.
   - Re-enable `<AdminPortal />` in `App.tsx` so administrator users see the management portal instead of the blank screen.
2. **Standardize Target Corridor to Malinta–Novaliches**:
   - Update `camera_vision_backend/config.py`, `gps_backend/config.py`, and fallback strings in `MainInterface.tsx` so default routes represent `Malinta – Novaliches via Gen. Luis` as evaluated with MAVANODA.
3. **Format Snapped Stopping Point Offset Feedback in UI**:
   - In `MainInterface.tsx`, when a commuter drops a pin, format the feedback string as:
     `Nearest stop point selected (${Math.round(distanceMeters)}m from chosen location)`
     directly satisfying the exact thesis specification.
4. **Connect ML Load Prediction to Commuter Forecast View**:
   - Either invoke the Python Flask prediction endpoint or write a scheduled batch script to populate `/forecast_records/malinta-novaliches` in Firebase RTDB, allowing `ForecastScreen.tsx` to render the 6 dispatch time windows with model predictions.
5. **Deprecate or Correct `main.py` GPS Telemetry Patching**:
   - Remove `currentCoord: [14.6544, 120.9839]` from `camera_vision_backend/main.py`, or designate `bridge.py` as the official production edge daemon.

### B. Thesis / Documentation Changes (Manuscript Updates Required)
1. **Document the React 19 / Vite Web Frontend**:
   - Update Table 2, Definition of Terms, and System Architecture in the thesis to reflect that the client interface was implemented as a responsive cross-platform web application (React + Vite + Leaflet) rather than Flutter. (Explain the engineering justification: progressive zero-install access across all mobile operating systems).
2. **Document the Air780E Cat-1 Cellular Hardware & ESP32-CAM Implementation**:
   - Update Table 1 and hardware sections to mention the AI Thinker ESP32-CAM and LuatOS Air780E Cat-1 LTE modem as evaluated field components.
3. **Document Built-in Web Operator & Driver Portals**:
   - Update operator monitoring sections to describe the native web-based driver radar and operator views in addition to the Blynk IoT architecture.
4. **Document Open-Meteo Historical Weather Engine Integration**:
   - Add Open-Meteo Historical Archive API to Chapter 2 literature and Chapter 3 Table 2 alongside OpenWeatherMap.
5. **Align Database Schema Tables with Handoff Document**:
   - Update the database description in Chapter 3 to document the normalized nodes (`/live_telemetry`, `/waiting_commuters`, `/doorway_events`, `/demand_hotspots`, `/forecast_records`).

### C. Changes That Should NOT Be Made
1. **Do NOT force a rewrite of the React frontend into Flutter**:
   - The React web application is mature, feature-complete, responsive, and functioning with live Firebase listeners. Rewriting it into Flutter would discard working code without research benefit. The thesis should adapt to document the React web implementation.
2. **Do NOT remove the Driver Radar or Admin Management Portals**:
   - Even though not explicitly detailed in the original proposal, these interfaces provide substantial practical value for paratransit cooperatives and will strengthen the thesis defense.
3. **Do NOT remove Open-Meteo Historical Weather Services**:
   - The hybrid combination of live OpenWeather forecasts and historical Open-Meteo archives improves data robustness and should be documented in the thesis as an innovation.

---

## 10. Recommended Priority Order

1. **Priority 1 (Critical — Code Bug)**: Fix the 15 TypeScript errors in `AdminPortal.tsx` and `databaseService.ts` and reconnect `<AdminPortal />` in `App.tsx` so `npm run lint` and `npm run build` pass cleanly.
2. **Priority 2 (High — Research Alignment)**: Update corridor constants across `camera_vision_backend/config.py`, `gps_backend/config.py`, and `MainInterface.tsx` to default to `Malinta – Novaliches (MAVANODA)`.
3. **Priority 3 (High — Thesis RQ 4.4)**: Update `MainInterface.tsx` to display the snapped stopping point offset distance label: *"Nearest stop point selected (Xm from chosen location)"*.
4. **Priority 4 (Medium — Thesis RQ 4.3)**: Connect the Random Forest prediction output to `/forecast_records` in Firebase RTDB so the commuter forecast view displays model-generated occupancy predictions.
5. **Priority 5 (Medium — Technical Debt)**: Remove fake coordinate overwriting in `main.py` and update `README.md` to point to `bridge.py` and `flowjeep_esp32cam.ino`.
6. **Priority 6 (Documentation)**: Update the thesis manuscript Word document (Chapters 1, 2, and 3) to reflect the final implemented software technologies, hardware variants, and database schema.

---

## 11. Master Paper Revision & System Action Checklist

This checklist tracks completed revisions and pending actions across the thesis manuscript and system codebase.

### 11.1 Completed Paper Revisions (Chapter 1)
- [x] **Assumptions of the Study**: Replaced research hypotheses with 6 quantitative engineering and operational assumptions aligned with the Statement of the Problem.
- [x] **Primary Institutional Beneficiary**: Designated the MAVANODA Transport Cooperative as the primary institutional beneficiary under its formal research and deployment agreement.
- [x] **Corridor Rationale in Scope & Limitations**: Documented four operational reasons for choosing the Malinta to Novaliches corridor (high-volume franchise, vital cross-district link, severe bottlenecks at Paso de Blas and Bagbag, absence of passenger rail).
- [x] **Problem Validation in Conceptual Framework**: Embedded operational problem validation into the Input-Process-Output narrative (curb delays, empty cruising, verbal headway dispatch) without creating an isolated heading.
- [x] **Definition of Terms Alignment**: Updated technical terms to reflect active hardware, spatial indexing, and cloud components (AI Thinker ESP32-CAM, LuatOS Air780E, R-Tree RBush snapping, Firebase RTDB, MAVANODA).
- [x] **Relocation of CBA and Sustainability**: Moved Cost-Benefit Analysis and Mechanism for Sustainability out of Chapter 1 to establish them with complete engineering and financial data in Chapters 3 and 4.
- [x] **Prose Tone and Structure**: Rebuilt Chapter 1 into active human voice with zero adverbs and zero em dashes.

### 11.2 Pending Paper Revisions (Chapters 2 to 5)
- [ ] **Chapter 2 (Literature Review)**:
  - [ ] Add thematic review of LTE Cat-1 (Air780E) telematics vs legacy 2G/Wi-Fi in urban public transport.
  - [ ] Add comparative literature on Progressive Web Applications (PWA) using React/TypeScript vs native mobile apps (Flutter) for public commuter accessibility.
  - [ ] Add literature on hybrid weather intelligence combining real-time OpenWeatherMap forecasts with Open-Meteo historical climate archives.
  - [ ] Add sensor literature on event-triggered camera vision snapshot bursts vs continuous video streams for low-bandwidth cellular IoT.
- [ ] **Chapter 3 (Methodology & System Architecture)**:
  - [ ] Update frontend software documentation from Flutter to React 19 + TypeScript + Vite + Leaflet PWA.
  - [ ] Update edge hardware specifications from standalone ESP32/SIM7600 to AI Thinker ESP32-CAM with LuatOS Air780E LTE Cat-1 module.
  - [ ] Replace continuous ByteTrack tracking references with event-triggered YOLOv8n doorway verification (`bridge.py`).
  - [ ] Document the normalized Firebase RTDB schema (`/live_telemetry`, `/waiting_commuters`, `/doorway_events`, `/demand_hotspots`, `/forecast_records`, `/users`, `/jeepneys`, `/devices`, `/routes`, `/system_config`) and deprecate `/vehicles`.
  - [ ] Document R-Tree / RBush polyline road-snapping algorithm and ETA calculation formulas.
  - [ ] **Include Dedicated Cost-Benefit Analysis (BOM)**: Provide itemized component pricing table (2,400 PHP unit fabrication vs 25,000 PHP commercial unit, monthly cellular data overhead <100 PHP, 2-month driver payback period).
  - [ ] **Include Dedicated Mechanism for Sustainability**: Document the 4-pillar sustainability framework (500 PHP modular replacement parts, XL4016 <5W power draw, open browser delivery, cooperative cloud hosting handoff).
  - [ ] Detail MAVANODA cooperative operational protocols and formal deployment agreement procedures.
- [ ] **Chapter 4 (Results and Discussion)**:
  - [ ] Present GPS spatial accuracy results benchmarking mean Haversine error against the 13.0-meter urban canyon threshold.
  - [ ] Present doorway counting accuracy comparing fused optical-vision bursts against manual observer tallies.
  - [ ] Report Random Forest passenger load prediction metrics (MAE, RMSE, R²).
  - [ ] Report commuter demand marker display latency and transmission success rates.
  - [ ] Present empirical Cost-Benefit Analysis table and driver fuel savings from reduced empty cruising.
  - [ ] Present hardware durability logs and power consumption test data under live vehicle alternator conditions.
  - [ ] Present ISO/IEC 25010:2023 evaluation scores across the 5 target software quality characteristics.
  - [ ] Present Technology Acceptance Model (TAM) survey scores for Perceived Usefulness and Perceived Ease of Use.
- [ ] **Chapter 5 (Summary, Conclusions, and Recommendations)**:
  - [ ] Formulate conclusions directly addressing the five SOP research questions and evaluating the six Assumptions.
  - [ ] Provide fleetwide scaling roadmap for MAVANODA's remaining active units along General Luis Street.
  - [ ] Detail policy and technical recommendations for LTFRB PUV Modernization Program integration.
  - [ ] Outline institutional handover and maintenance ownership by cooperative technical staff.

### 11.3 Pending System Codebase Actions
- [ ] **Fix 15 TypeScript Type Errors in `AdminPortal.tsx` & `databaseService.ts`**: Resolve property mismatches (`ipAddress`, `capacity`, `code`, `currentPassengerCount`, `timestamp`) and re-enable `<AdminPortal />` in `App.tsx` (replacing `OperatorBlankScreen.tsx`).
- [ ] **Standardize Corridor Constants**: Update fallback route constants across `camera_vision_backend/config.py`, `gps_backend/config.py`, and `MainInterface.tsx` to `Malinta – Novaliches via Gen. Luis`.
- [ ] **Add Snapped Stopping Point Offset Distance in UI**: Update `MainInterface.tsx` to display: *"Nearest stop point selected (Xm from chosen location)"*.
- [ ] **Connect ML Prediction Endpoint to Firebase RTDB**: Populate `/forecast_records/malinta-novaliches` from the Random Forest service to feed `ForecastScreen.tsx`.
- [ ] **Deprecate Fake GPS Coordinate Patching in `main.py`**: Designate `bridge.py` as primary production daemon to prevent overwriting live GPS streams with `[14.6544, 120.9839]`.
