# Script to generate Chapter 3 Revisions Needed document
import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

chapter_3_revisions_text = """# FLOWJEEP CHAPTER 3: METHODOLOGY - REQUIRED REVISIONS REPORT

## Comprehensive Audit and Revision Blueprint for Chapter 3

This document specifies the exact modifications required in Chapter 3 (Methodology) of the FlowJeep thesis manuscript (*Final Manuscript - 3101 - page number.docx*). It reconciles the original thesis proposal with the actual implemented software codebase, edge IoT hardware, machine learning pipelines, and the MAVANODA cooperative deployment agreement.

---

## 1. Executive Summary of Required Revisions

The research team engineered major architectural improvements during system development that the original manuscript does not reflect:

1. **Frontend Client Stack**: The system runs as a responsive Progressive Web Application (PWA) built with React 19, TypeScript, Vite, and Leaflet (`src/`), rather than a mobile Flutter application. This web architecture eliminates app store installation barriers for commuters on mobile browsers.
2. **Edge Hardware and Telematics**: The on-board vehicle unit uses the AI Thinker ESP32-CAM with a LuatOS Air780E LTE Cat-1 cellular module (`flowjeep_esp32cam.ino`, `bridge.py`), replacing the proposed ESP32-S3 and SIM7600 module.
3. **Computer Vision Architecture**: The vision pipeline operates on event-triggered JPEG snapshot bursts using Ultralytics YOLOv8n in `bridge.py`, rather than continuous video streaming with ByteTrack. This change reduces cellular data consumption while eliminating grouped boarding errors.
4. **Cloud Database Schema**: The database runs on a normalized Google Firebase Realtime Database structure (`/live_telemetry`, `/waiting_commuters`, `/doorway_events`, `/demand_hotspots`, `/forecast_records`), deprecating the legacy `/vehicles` node.
5. **Cost-Benefit Analysis and Mechanism for Sustainability**: Following panel instructions, Chapter 3 incorporates a dedicated Bill of Materials (BOM) cost table (2,400 pesos per unit vs 25,000 pesos commercial systems) and a four-pillar operational sustainability framework.
6. **Alignment with Chapter 1 Assumptions**: Statistical evaluation procedures now evaluate empirical field metrics against the six quantitative engineering Assumptions of the Study rather than null hypotheses.

---

## 2. Section-by-Section Revision Specifications

### 2.1 Research Design (Manuscript pp. 60-63)

#### Current Text in Manuscript
The manuscript specifies an applied and developmental research design developing a Flutter mobile application and deploying the SIM7600 4G LTE module with continuous ByteTrack tracking. It frames system evaluation around testing null hypotheses.

#### Required Modifications
- **Update Client Framework Description**: Replace all references to the Flutter mobile application with a cross-platform Progressive Web Application (PWA) developed using React 19, TypeScript, and Leaflet. Document the engineering rationale: web delivery provides instant browser access on smartphones without operating system restrictions or app store installation barriers.
- **Update Microcontroller and Cellular Telematics**: Replace references to the ESP32-S3 and SIM7600 module with the AI Thinker ESP32-CAM and LuatOS Air780E LTE Cat-1 modem. Explain that the Air780E provides stable 4G connectivity at lower power draw and hardware cost.
- **Update Vision Verification Model**: Replace continuous ByteTrack video tracking with event-triggered snapshot burst verification using YOLOv8n. Document that the optical sensor beam-break triggers two to three QVGA snapshots over MQTT, where YOLOv8n extracts person bounding boxes to confirm passenger counts.
- **Align Evaluation Terminology**: Replace references to testing null hypotheses with empirical validation against the six quantitative engineering Assumptions of the Study established in Chapter 1.

---

### 2.2 Process Flowchart and Agile Development Sprints (Manuscript pp. 63-68)

#### Current Text in Manuscript
The process flowchart and Agile development cycle describe six sprints culminating in a Flutter mobile app and a Blynk operator dashboard.

#### Required Modifications
- **Sprint 1 (GPS Telemetry Pipeline)**: Update the data path to document satellite NMEA parsing from the u-blox NEO-6M receiver through the ESP32-CAM hardware serial pins, transmitting MQTT telemetry packets via the Air780E modem to the HiveMQ broker and `bridge.py`.
- **Sprint 2 (Doorway Sensor Direction Logic)**: Document the dual E18-D80NK infrared sensors connected to GPIO 2 and GPIO 4 on the ESP32-CAM, executing an active-low finite state machine to classify ingress and egress direction.
- **Sprint 3 (Vision Verification Pipeline)**: Document the triggered image capture pipeline. When passengers trip the optical beams, the ESP32-CAM uploads JPEG snapshot bursts over MQTT. The Python bridge executes YOLOv8n person detection to reconcile optical counts with detected passenger bodies, eliminating grouped boarding errors.
- **Sprint 4 (Random Forest Model Training and Inference)**: Document model training on historical trip logs, time intervals, and weather indicators from the OpenWeatherMap and Open-Meteo Historical Archive interfaces. Document batch prediction writing to `/forecast_records` in Firebase RTDB.
- **Sprint 5 (Dynamic ETA and Road-Snapping)**: Document the R-Tree (RBush) spatial indexing engine in `jeepneyCorridors.ts`. The algorithm projects arbitrary user coordinates to feasible roadside stops along the corridor polyline and computes travel minutes using live speeds and segment historical profiles.
- **Sprint 6 (Client Interfaces and Dispatcher Portal)**: Replace Flutter and Blynk references. Document the React 19 web interfaces: commuter live tracking (`MainInterface.tsx`), waiting coordinate broadcast (`WaitingScreen.tsx`), driver radar map (`DriverMapScreen.tsx`), and the administrative fleet dashboard (`AdminPortal.tsx`).

---

### 2.3 Description of Research Instruments (Manuscript pp. 69-78)

#### Current Text in Manuscript
The instruments describe manual checklists and user survey questionnaires benchmarked against null hypotheses.

#### Required Modifications
- **Field Performance Evaluation Checklist**: Structure data collection tables to benchmark field observations against the six Assumptions of the Study:
  - GPS Spatial Accuracy: Mean Haversine error tested against the 13.0-meter urban canyon benchmark across ten fixed reference points along General Luis Street.
  - Passenger Counting Accuracy: Fused optical-vision counts tested against manual observer tallies, targeting error under 2.0 persons per trip segment.
  - ETA Calculation Accuracy: Absolute deviation between predicted minutes and vehicle arrival times tested against the 90-second operational threshold across twenty test points.
  - Commuter Demand Marker Latency: Signal delivery delay tested against the 3.0-second network benchmark and 90 percent display success rate.
  - Random Forest Occupancy Fit: Predictive performance evaluated through Mean Absolute Error (MAE), Root Mean Square Error (RMSE), and coefficient of determination (R² ≥ 0.50).
- **User Acceptance Survey Questionnaire**: Confirm five-point Likert scale administration across the five ISO/IEC 25010:2023 quality characteristics (Functional Suitability, Usability, Reliability, Performance Efficiency, Security) and the two TAM constructs (Perceived Usefulness and Perceived Ease of Use).
- **Accessible Population and Sample Size**: Retain the sampling calculation: N = 600 commuters each day across the two MAVANODA units, yielding n = 240 respondents via Slovin's formula (margin of error e = 0.05), with a statistical floor of n = 34 derived via G*Power.

---

### 2.4 Material Requirements: Hardware Specifications (Manuscript pp. 78-84, Table 1)

#### Required Table 1 Updates
Replace Table 1 in the manuscript with the verified production hardware bill of materials:

| Component Category | Component Name & Specification | Operational Function in FlowJeep | Unit Cost (PHP) |
| :--- | :--- | :--- | :--- |
| **Microcontroller Board** | AI Thinker ESP32-CAM (Espressif dual-core 32-bit LX6, 520 KB SRAM, 4 MB PSRAM, Wi-Fi / BLE) | Coordinates sensor reads, executes directional FSM, captures doorway images, manages serial modem | 280.00 |
| **Image Sensor** | OmniVision OV2640 (2-Megapixel CMOS Sensor, 68-degree lens, QVGA snapshot mode) | Captures doorway passenger crossings during optical beam interrupt events | Included w/ board |
| **Satellite Receiver** | u-blox NEO-6M GPS Module (50-channel engine, ceramic patch antenna, UART interface) | Captures vehicle latitude, longitude, ground speed, and compass heading | 220.00 |
| **Cellular Modem** | LuatOS Air780E LTE Cat-1 Module (4G LTE bands B1/B3/B5/B8/B34/B39/B40/B41, UART AT interface) | Streams telemetry packets and uploads image bursts to cloud MQTT broker | 380.00 |
| **Photoelectric Sensors** | Dual E18-D80NK Infrared Sensors (Adjustable range 3cm-80cm, NPN open-collector output) | Detects passenger doorway crossings; triggers directional interrupt logic | 360.00 (pair) |
| **Voltage Regulator** | XL4016 Step-Down Buck Converter (DC 8V-40V input to stable 5V DC output, 8A max) | Regulates fluctuating vehicle battery voltage to protect embedded electronics | 150.00 |
| **Power Protection** | In-line 3A Automotive Fuse Holder & 1000uF Filter Capacitor | Protects system against vehicle alternator voltage spikes | 60.00 |
| **Enclosure & Wiring** | Custom 3D-Printed Weatherproof ABS Enclosure, mounting brackets, shielded cabling | Houses electronics on vehicle cab and doorway; withstands tropical rain and heat | 450.00 |
| **SIM Card & Storage** | Micro-SD Card (16GB Class 10) & Commercial Prepaid 4G LTE SIM Card | Stores offline event logs; connects to cellular network | 500.00 |
| **Total Hardware Cost** | **Complete FlowJeep On-Board Vehicle Telematics Unit** | **Complete Vehicle Hardware Unit** | **2,400.00** |

---

### 2.5 Material Requirements: Software and Cloud Specifications (Manuscript pp. 85-93, Table 2)

#### Required Table 2 Updates
Replace Table 2 in the manuscript with the actual software and cloud architecture:

| Software Layer | Component & Technology | Specific Function in FlowJeep | License / Service Tier |
| :--- | :--- | :--- | :--- |
| **Client Frontend** | React 19.0.1, TypeScript 7.0.2, Vite 8.3.0, Tailwind CSS 4.3.3 | Renders responsive commuter map, wait broadcast, and driver radar interfaces | Open Source (MIT) |
| **Mapping Engine** | Leaflet 1.9.4 & OpenStreetMap Vector Tiles | Displays vehicle markers, route polylines, and passenger queue pings | Open Source (BSD-2) |
| **Spatial Indexing** | RBush R-Tree Indexing Engine (`jeepneyCorridors.ts`) | Snaps user coordinate pins to corridor road vectors in sub-millisecond time | Open Source (MIT) |
| **Cloud Database** | Google Firebase Realtime Database (Singapore region) | Synchronizes vehicle telemetry, doorway events, and waiting markers across clients | Free Spark / Blaze PayG |
| **Message Broker** | HiveMQ Cloud MQTT Broker (Port 8883 TLS) | Relays telemetry packets and snapshot bursts from on-board modems to bridge | Free Cloud Tier |
| **Edge Vision Daemon** | Python 3.12, OpenCV 4.9.0, Paho-MQTT (`bridge.py`) | Receives image bursts, executes detection, reconciles counts, writes to database | Custom Python Script |
| **Object Detection** | Ultralytics YOLOv8n (`yolov8n.pt`, 3.2M parameters) | Detects human bodies in doorway snapshot frames to eliminate grouped count errors | Open Source (AGPL-3.0) |
| **Machine Learning** | Scikit-learn Random Forest Regressor (`rf_model_service.py`) | Forecasts corridor occupancy from temporal indicators and weather variables | Open Source (BSD-3) |
| **Live Weather API** | OpenWeatherMap OneCall API | Queries live ambient temperature, humidity, and precipitation for ML load inference | Free Developer Tier |
| **Historical Weather** | Open-Meteo Historical Archive API | Queries multi-year climate records to build training baselines for passenger demand | Open Access (Non-commercial) |
| **Administrative UI** | FlowJeep Admin Management Portal (`AdminPortal.tsx`) | Allows cooperative managers to register vehicles, assign hardware, and track drivers | Custom Enterprise Portal |

---

### 2.6 Normalized Cloud Database Architecture

#### Required Content to Add
Document the normalized schema structure established in the database handoff documentation:

1. `/live_telemetry/{jeepneyId}`: High-frequency vehicle stream updated every three seconds. Fields include `currentCoord` (latitude, longitude), `speedKmh`, `headingDegrees`, `satellites`, `hdop`, `occupiedSeats`, `capacityPct`, `loadCategory` (`Seats Available`, `Near-Full`, `Full`), and `lastUpdate`.
2. `/waiting_commuters/{pingId}`: Crowdsourced pickup pings submitted by waiting commuters. Fields include `pickupCoord`, `status` (`active`, `picked_up`, `expired`), `timestamp`, and `expirationTimestamp` (20-minute auto-expiry).
3. `/doorway_events/{eventId}`: Chronological log of passenger crossings. Fields include `jeepneyId`, `direction` (`entry` or `exit`), `irCount`, `visionCount`, `fusedCount`, and `timestamp`.
4. `/demand_hotspots/{stopId}`: Aggregated spatial clusters identifying heavy commuter wait zones along General Luis Street.
5. `/forecast_records/{routeId}`: Precomputed occupancy predictions generated by the Random Forest model across scheduled departure windows.
6. `/users/{userId}`: User account profiles and role authorizations (`commuter`, `driver`, `operator`, `admin`).
7. `/jeepneys/{jeepneyId}`: Fleet vehicle registry storing plate numbers, MAVANODA body numbers, total seating capacity, and assigned route codes.
8. `/devices/{deviceId}`: Hardware tracking registry linking ESP32-CAM MAC addresses and cellular modem IMEI numbers to specific vehicle units.
9. `/routes/{routeId}`: Vector geometry polylines and stop coordinates for the Malinta to Novaliches corridor.
10. `/system_config`: Operational system variables, including timeout thresholds, alert parameters, and API configuration flags.

---

### 2.7 Cost-Benefit Analysis and Economic Feasibility

#### Required Content to Add (Transferred from Chapter 1)
Insert a dedicated Cost-Benefit Analysis subsection into Chapter 3 to justify operational viability for paratransit operators:

1. **Capital Expenditure Comparison**: Commercial fleet management units in the Philippines cost upwards of 25,000 pesos per vehicle, with recurring server subscription charges of 800 pesos per unit each month. FlowJeep cuts total hardware fabrication cost to 2,400 pesos per unit by integrating modular consumer components.
2. **Cellular Operating Expenditure**: Streaming continuous video over cellular modems consumes dozens of gigabytes per month, requiring prohibitive corporate data plans. FlowJeep uses event-driven MQTT telemetry packets and triggered snapshot bursts, keeping data consumption under 1.5 gigabytes and cellular SIM expenditure below 100 pesos per vehicle each month.
3. **Payback Period**: Traditional jeepney drivers along General Luis Street waste two to three liters of fuel each day cruising empty road segments. By using the commuter demand radar map to locate waiting passenger clusters, drivers increase passenger pickup yield and save an estimated 120 to 180 pesos in fuel expenses each day. This operational saving enables drivers to recover the 2,400-peso hardware cost within two months of active route service.

---

### 2.8 Mechanism for Sustainability

#### Required Content to Add (Transferred from Chapter 1)
Insert a dedicated Mechanism for Sustainability subsection into Chapter 3 detailing the four operational pillars:

1. **Pillar 1: Modular Maintainability**: The hardware uses standardized, commercial off-the-shelf electronic components. If an E18-D80NK optical sensor or ESP32-CAM board fails, replacement modules cost below 500 pesos and local automotive mechanics or electronics repair technicians can replace them without proprietary tools.
2. **Pillar 2: Electrical Vehicle Protection**: Traditional jeepney electrical systems suffer from unregulated voltage spikes from heavy alternators. FlowJeep routes battery power through an XL4016 DC-DC step-down buck converter with reverse polarity protection and filtering capacitors. The unit draws under 5 watts of DC power, eliminating alternator overload and battery drain.
3. **Pillar 3: Open Browser Delivery**: Commuters access the platform through open web standards using React and Leaflet on mobile browsers. This design avoids third-party app store commissions, developer account renewal fees, and forced operating system updates that render legacy mobile devices obsolete.
4. **Pillar 4: Institutional Cooperative Ownership**: MAVANODA cooperative personnel can manage the cloud backend using entry-level Firebase and Python hosting tiers. Open documentation and modular database schemas enable the cooperative to sustain system operations without dependency on the original student engineering team.

---

### 2.9 MAVANODA Transport Cooperative Partnership and Deployment Protocol

#### Required Content to Add
Document the institutional framework and pilot deployment protocol on the Malinta to Novaliches corridor:

1. **Institutional Agreement**: The research team established a formal deployment partnership with the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Cooperative (MAVANODA), authorizing prototype installation across active franchised units.
2. **Pilot Vehicle Installation**: Mechanics mount the hardware enclosure on the vehicle cab roof, positioning the u-blox GPS antenna with an unobstructed view of the sky. Electricians wire the XL4016 power converter to the vehicle ignition switch. Technicians mount the dual E18-D80NK infrared sensors across the passenger rear doorway at a height of 1.1 meters, aligning the optical beams across the entrance.
3. **Driver Radar Operation**: Drivers mount a smartphone on the dashboard running the driver radar screen (`DriverMapScreen.tsx`). The screen displays approaching commuter wait markers along General Luis Street without requiring manual driver interaction during transit.
4. **Dispatcher Fleet Management**: MAVANODA dispatchers at the Malinta terminal operate the administrative portal (`AdminPortal.tsx`) to track vehicle headways, monitor passenger loads, and assign vehicles during peak commuting periods.

---

### 2.10 Statistical Treatment of Data (Manuscript pp. 96-112)

#### Required Modifications
- **Re-anchor Benchmarks to Assumptions**: Align the statistical treatment section with the six Assumptions of the Study established in Chapter 1:
  - Assumption 1: One-sample t-test evaluating ISO/IEC 25010 mean software quality ratings against the Good benchmark of 3.50.
  - Assumption 2: One-sample t-test evaluating mean GPS Haversine error against the 13.0-meter urban multipath ceiling.
  - Assumption 3: One-sample t-test evaluating ETA absolute deviation against the 90-second operational ceiling.
  - Assumption 4: Repeated measures ANOVA comparing IR-only counts, fused IR-vision counts, and field observer ground truth counts, testing error bounds under 2.0 persons per segment; alongside Pearson r and R² evaluating Random Forest predictive fit (R² ≥ 0.50).
  - Assumption 5: One-sample t-test evaluating TAM Perceived Usefulness and Perceived Ease of Use mean scores against the 3.50 threshold.
  - Assumption 6: Descriptive statistics measuring mean cellular packet delivery latency against the 3.0-second network benchmark and marker display success rate against the 90 percent standard.

---

## 3. Master Checklist of Actionable Text Updates for Chapter 3

Use this checklist during final manuscript editing:

- [ ] **Section 3.1 Research Design**: Replace Flutter references with React 19 PWA; replace SIM7600 with Air780E; replace continuous ByteTrack with snapshot-burst YOLOv8n; align evaluation with the 6 Assumptions.
- [ ] **Section 3.2 Process Flowchart**: Update the six Agile sprint descriptions to reflect MQTT telemetry, directional optical FSM, YOLOv8n doorway verification, R-Tree spatial snapping, and React interfaces.
- [ ] **Section 3.3 Research Instruments**: Update field checklist tables and survey scoring benchmarks to evaluate the 6 Assumptions across ten corridor reference points and twenty test positions.
- [ ] **Section 3.4 Table 1 (Hardware)**: Replace the hardware table with the itemized 2,400-peso Bill of Materials listing the ESP32-CAM, Air780E, NEO-6M, dual E18-D80NK, and XL4016 regulator.
- [ ] **Section 3.5 Table 2 (Software)**: Replace the software table with React 19, TypeScript, Vite, Tailwind CSS, Leaflet, RBush R-Tree, Firebase RTDB, Python bridge, YOLOv8n, and Open-Meteo.
- [ ] **Section 3.6 Database Architecture**: Add the ten normalized Firebase RTDB nodes and deprecate the legacy `/vehicles` node.
- [ ] **Section 3.7 Cost-Benefit Analysis**: Insert the full economic feasibility study comparing 2,400-peso modular fabrication with 25,000-peso commercial units, detailing the two-month driver payback period.
- [ ] **Section 3.8 Mechanism for Sustainability**: Insert the complete four-pillar sustainability framework detailing modular parts, sub-5W electrical draw, open web delivery, and cooperative handoff.
- [ ] **Section 3.9 MAVANODA Partnership Protocol**: Document the formal deployment agreement, vehicle installation procedures, and terminal dispatch protocols along General Luis Street.
- [ ] **Section 3.10 Statistical Treatment**: Align statistical tests and decision benchmarks with the six engineering Assumptions of the Study.
"""

# Write Markdown file
md_out = os.path.join('Paper', 'Chapter_3_Revisions_Needed.md')
with open(md_out, 'w', encoding='utf-8') as f:
    f.write(chapter_3_revisions_text)
print(f'Successfully wrote {md_out}')

# Write Word Document
doc = docx.Document()
for s in doc.sections:
    s.top_margin = Inches(1)
    s.bottom_margin = Inches(1)
    s.left_margin = Inches(1)
    s.right_margin = Inches(1)

def set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def add_header(text, level=1):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(4)
    run = h.runs[0]
    run.font.name = 'Arial'
    if level == 1:
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)
    elif level == 2:
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(30, 41, 59)
    elif level == 3:
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.color.rgb = RGBColor(51, 65, 85)
    return h

def add_p(text, bold_prefix=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Arial'
        r_bold.font.size = Pt(10)
        r_bold.font.bold = True
        r_bold.font.color.rgb = RGBColor(30, 41, 59)
    r = p.add_run(text)
    r.font.name = 'Arial'
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)
    return p

# Parse Markdown lines into docx
lines = chapter_3_revisions_text.split('\n')
in_table = False
table_rows = []

for line in lines:
    line = line.strip()
    if not line:
        continue
    if line.startswith('|') and line.endswith('|'):
        if '---' in line:
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        table_rows.append(cells)
        in_table = True
        continue
    else:
        if in_table and table_rows:
            # Render Table
            cols_count = len(table_rows[0])
            t = doc.add_table(rows=len(table_rows), cols=cols_count)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for r_idx, row in enumerate(t.rows):
                is_header = (r_idx == 0)
                for c_idx, cell in enumerate(row.cells):
                    text = table_rows[r_idx][c_idx]
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    run = p.add_run(text)
                    run.font.name = 'Arial'
                    run.font.size = Pt(8.5)
                    if is_header:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
                        set_cell_bg(cell, '0F172A')
                    else:
                        run.font.color.rgb = RGBColor(30, 41, 59)
                        if r_idx % 2 == 1:
                            set_cell_bg(cell, 'FFFFFF')
                        else:
                            set_cell_bg(cell, 'F8FAFC')
            table_rows = []
            in_table = False

    if line.startswith('# '):
        add_header(line[2:], level=1)
    elif line.startswith('## '):
        add_header(line[3:], level=1)
    elif line.startswith('### '):
        add_header(line[4:], level=2)
    elif line.startswith('#### '):
        add_header(line[5:], level=3)
    elif line.startswith('- [ ] ') or line.startswith('- [x] '):
        checked = '[X] ' if '- [x] ' in line else '[ ] '
        content = line[6:]
        add_p(content, bold_prefix=checked, space_after=3)
    elif line.startswith('- ') or line.startswith('* '):
        content = line[2:]
        if ':' in content and len(content.split(':')[0]) < 40:
            parts = content.split(':', 1)
            add_p(parts[1], bold_prefix=parts[0] + ':', space_after=3)
        else:
            add_p(content, bold_prefix='• ', space_after=3)
    elif line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. ') or line.startswith('6. '):
        prefix = line[:3]
        content = line[3:]
        if ':' in content and len(content.split(':')[0]) < 50:
            parts = content.split(':', 1)
            add_p(parts[1], bold_prefix=f'{prefix}{parts[0]}:', space_after=3)
        else:
            add_p(content, bold_prefix=prefix, space_after=3)
    elif line.startswith('---'):
        continue
    else:
        add_p(line)

# Handle trailing table if any
if in_table and table_rows:
    cols_count = len(table_rows[0])
    t = doc.add_table(rows=len(table_rows), cols=cols_count)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            text = table_rows[r_idx][c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(text)
            run.font.name = 'Arial'
            run.font.size = Pt(8.5)
            if is_header:
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                set_cell_bg(cell, '0F172A')
            else:
                run.font.color.rgb = RGBColor(30, 41, 59)
                if r_idx % 2 == 1:
                    set_cell_bg(cell, 'FFFFFF')
                else:
                    set_cell_bg(cell, 'F8FAFC')

def safe_save(doc_obj, base_name):
    candidates = [f"{base_name}.docx", f"{base_name}_Updated.docx"] + [f"{base_name}_v{i}.docx" for i in range(2, 10)]
    for c in candidates:
        target = os.path.join('Paper', c)
        try:
            doc_obj.save(target)
            print(f'Saved docx to: {target}')
            return target
        except PermissionError:
            continue
    raise PermissionError(f"Could not save {base_name}")

saved_docx = safe_save(doc, "Chapter_3_Revisions_Needed")

# Audit check
with open(md_out, encoding='utf-8') as f:
    text = f.read()
em_count = text.count('—') + len(re.findall(r'[^\-]--[^\-]', text))
words = re.findall(r'\b[a-zA-Z]+ly\b', text, re.I)
allowed = {'early', 'family', 'apply', 'supply', 'rely', 'rally', 'july', 'poly', 'only'}
flagged = [w for w in words if w.lower() not in allowed]
print(f'Chapter 3 Revisions Em dashes count: {em_count}')
print(f'Chapter 3 Revisions Flagged -ly words count: {len(flagged)} ({set(flagged)})')
