# Build Script for Chapter 3 Revised (Methodology)
import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

chapter_3_text = """# CHAPTER 3

## METHODOLOGY

This chapter details the applied engineering design, iterative development sprints, research instruments, hardware and software material requirements, database architecture, cost-benefit analysis, sustainability mechanisms, field deployment protocols, and statistical analysis procedures used to build and evaluate FlowJeep.

### Research Design

The research team adopts an applied and developmental engineering design. The investigation solves a concrete paratransit operational problem: the lack of real-time vehicle tracking, passenger occupancy indicators, and commuter demand coordination across traditional jeepney routes. The primary research output is a functional paratransit telematics and passenger load prediction platform operating under actual road conditions on the Malinta to Novaliches corridor.

The study applies a concurrent mixed-methods approach, combining quantitative performance benchmarks with qualitative field observations. The quantitative strand evaluates system engineering metrics and commuter adoption ratings. The team measures satellite tracking accuracy, doorway counting error, arrival time deviation, cellular transmission delay, and commuter marker display success rates against ground-truth baselines recorded aboard instrumented jeepneys. Commuter respondents evaluate software quality under the ISO/IEC 25010:2023 product quality standard and the Technology Acceptance Model (TAM). The qualitative strand documents pre-deployment transit conditions, capturing passenger queue behavior, driver headway patterns, and terminal dispatch practices along General Luis Street.

System development follows an Agile lifecycle structured into six sequential sprints. Early sprints establish edge microcontroller data acquisition and cellular transmission pipelines. Subsequent sprints build optical doorway counting logic, camera vision verification, machine learning occupancy prediction, road-snapped arrival calculations, and responsive browser interfaces. Agile iterations allow the engineering team to adjust sensor alignment, recalibrate camera triggers, and optimize database payloads based on physical road tests before freezing final configurations (Pargaonkar, 2023).

The evaluation phase measures system performance against the six engineering and operational Assumptions of the Study established in Chapter 1:
1. System Quality Acceptability: Evaluators score the five ISO/IEC 25010:2023 characteristics at or above the 3.50 Good threshold.
2. GPS Spatial Accuracy: The satellite receiver maintains mean positional error below 13.0 meters along the corridor polyline.
3. Arrival Time Computation: The routing engine calculates arrival times within 90 seconds of actual vehicle arrivals at designated stops.
4. Sensor Fusion and Load Prediction: The fused optical-vision pipeline holds passenger counting error below 2.0 persons per trip segment, while the Random Forest regressor achieves a coefficient of determination of at least 0.50.
5. Commuter Technology Adoption: Commuter survey respondents rate Perceived Usefulness and Perceived Ease of Use at or above 3.50 on five-point Likert scales.
6. Network Connectivity and Cellular Latency: The cellular modem sustains packet delivery within 3.0 seconds with a 90 percent marker display success rate.

### Flowchart of Research Design

Figure 2. Process Flowchart of the FlowJeep Research Design

The research progresses across eight sequential phases:

Phase 1: Field Observation. Researchers conduct structured field observations along General Luis Street to document passenger wait times, vehicle overcrowding frequency, and dispatch communication practices. These baseline observations provide the operational requirements for system design.

Phase 2: Literature and Technology Review. The team examines published research covering paratransit telematics, optical passenger counting, edge computer vision, machine learning occupancy models, cellular IoT communications, and progressive web architectures. This review identifies technical gaps and justifies component selection.

Phase 3: Requirements Analysis and System Specification. Researchers formulate functional and software quality requirements. The team selects hardware components based on electrical compatibility, paratransit durability, and low fabrication cost.

Phase 4: Software-Hardware Assembly and Agile Development Sprints. The engineering team builds hardware prototypes and develops software across six sprints:
- Sprint 1 (Satellite Telemetry Pipeline): Program the AI Thinker ESP32-CAM to parse satellite NMEA strings from the u-blox NEO-6M receiver and stream MQTT telemetry packets to the cloud broker over the LuatOS Air780E LTE Cat-1 modem.
- Sprint 2 (Doorway Sensor Direction Logic): Wire dual E18-D80NK photoelectric infrared sensors across the passenger entrance and program an active-low finite state machine on the ESP32-CAM to classify passenger ingress and egress.
- Sprint 3 (Edge Vision Verification Pipeline): Program the ESP32-CAM to capture JPEG snapshot bursts during optical beam breaks and upload frames over MQTT. Build the Python bridge to execute Ultralytics YOLOv8n person detection, cross-checking optical counts with detected passenger bodies to eliminate grouped boarding errors.
- Sprint 4 (Random Forest Model Training): Train a Random Forest regression script on route trip logs, temporal features, and weather variables from the OpenWeatherMap and Open-Meteo Historical Archive interfaces. Deploy model predictions to cloud database nodes.
- Sprint 5 (Dynamic Arrival Calculation and R-Tree Road Snapping): Implement an RBush R-Tree spatial indexing engine to snap arbitrary user coordinates to corridor polyline vectors and compute arrival minutes from vehicle speed and historical segment profiles.
- Sprint 6 (Web Application and Fleet Portals): Build responsive browser interfaces using React 19, TypeScript, Vite, and Leaflet, creating the commuter live map, waiting coordinate broadcast, driver radar display, and administrative fleet management portal.

Advancement requires passing objective sprint gates: Sprint 1 sustains a 95 percent packet delivery rate with database write latency under 3.0 seconds; Sprint 2 achieves 90 percent direction accuracy across 200 bench test crossings; Sprint 3 achieves 85 percent person detection accuracy across 50 doorway test frames; Sprint 4 achieves R² of at least 0.50 on five-fold cross-validation; Sprint 5 achieves arrival deviation under 90 seconds on corridor test runs; and Sprint 6 renders all interface layers with update latency under 3.0 seconds.

Phase 5: System Integration Testing. The team tests integrated hardware and software components across complete communication loops, verifying sensor trigger speeds, MQTT message routing, and browser map updates under concurrent network traffic.

Phase 6: Pilot Field Deployment. Technicians mount hardware prototypes on two traditional jeepneys operated by the MAVANODA Transport Cooperative along the Malinta to Novaliches route, collecting initial operational data.

Phase 7: System Evaluation. Evaluators collect field telemetry, optical vision counts, and commuter survey ratings across ten evaluation days distributed among morning peak hours (6:00 to 9:00 AM), afternoon off-peak periods (12:00 to 2:00 PM), and evening peak hours (5:00 to 8:00 PM) on weekdays and weekends.

Phase 8: Statistical Analysis. Researchers analyze empirical field logs and survey datasets using inferential and descriptive statistical tests, evaluating findings against the six engineering Assumptions of the Study.

### Description of Research Instruments

The research team uses three data gathering instruments:

1. Field Performance Evaluation Checklist. Researchers use this instrument during vehicle test runs to record quantitative hardware and spatial metrics:
- GPS Spatial Accuracy Dimension: Two researchers record system-reported coordinates and secondary reference GPS coordinates at ten designated reference points along General Luis Street. Researchers compute the Haversine error distance in meters to evaluate Assumption 2.
- Passenger Counting Accuracy Dimension: An observer aboard the instrumented vehicle records boarding and alighting tallies with a mechanical hand counter, timestamped to Philippine Standard Time. The observer compares manual counts with the running vehicle count shown on the web application to evaluate Assumption 4.
- Dynamic Arrival Accuracy Dimension: Researchers activate arrival calculations from twenty designated test points along the route. An observer on the jeepney logs the vehicle arrival timestamp at each snapped stop, measuring arrival deviation in seconds to evaluate Assumption 3.
- Commuter Demand Marker Performance Dimension: Researchers broadcast waiting coordinates from twenty test positions, while an observer monitors the driver radar screen to record marker appearance success and display latency in seconds to evaluate Assumption 6.

2. Structured Field Observation Checklist. Observers record pre-deployment transit conditions along General Luis Street across three dimensions: vehicle arrival intervals, passenger queue size, and verbal driver dispatch interactions at terminal loading bays.

3. User Acceptance Survey Questionnaire. The survey captures commuter evaluation ratings across three sections:
- Part I: Commuter demographic background, route usage frequency, and travel duration along General Luis Street.
- Part II: System quality ratings under ISO/IEC 25010:2023 across Functional Suitability, Usability, Reliability, Performance Efficiency, and Security. Respondents rate items on five-point Likert scales: Excellent (4.21 to 5.00), Good (3.41 to 4.20), Fair (2.61 to 3.40), Poor (1.81 to 2.60), and Very Poor (1.00 to 1.80).
- Part III: Technology Acceptance Model ratings measuring Perceived Usefulness and Perceived Ease of Use on five-point Likert scales to evaluate commuter adoption under Assumption 5.

Expert faculty members in transport systems and computer engineering review survey instruments to confirm face and content validity. Survey administration uses digital forms distributed via QR codes to commuters alighting at the Malinta and Novaliches terminals.

The accessible population comprises the commuter volume of the two instrumented MAVANODA jeepney units. Applying the baseline ridership figure of 300 passengers per vehicle each day produces an accessible population of N = 600 commuters each day. Applying Slovin's formula at a margin of error of e = 0.05 yields a target sample of n = 240 commuter respondents. A statistical power analysis using G*Power 3.1 for a one-sample t-test at alpha = 0.05, power = 0.80, and medium effect size (d = 0.50) establishes a minimum statistical floor of n = 34 respondents, which the sample of 240 respondents exceeds.

### Ethical Considerations

The research team conducts all data collection under Republic Act No. 10173 (Data Privacy Act of 2012) and institutional ethical guidelines:
- Commuter survey participation is voluntary, requiring informed consent before questionnaire administration.
- The on-board camera captures doorway snapshots for passenger count verification without storing general video. The vision pipeline processes frames in server memory to extract person bounding boxes and deletes image files within twenty-four hours of evaluation runs. The system executes no facial recognition algorithms and logs no personal identity markers.
- Commuter waiting coordinates submitted through the web application operate as anonymous spatial markers that expire after twenty minutes, without linking to user identities, device phone numbers, or account profiles.
- Survey response forms receive numeric identification codes. Data files reside on encrypted storage media accessible to the research team alone.

### Material Requirements

#### Hardware Components

The on-board vehicle unit combines five modular electronic components into a protective enclosure mounted on the jeepney cab:

Table 1. Hardware Materials Required for the FlowJeep System

| Component Category | Component Name & Specification | Operational Function in FlowJeep | Unit Cost (PHP) |
| :--- | :--- | :--- | :--- |
| Microcontroller Board | AI Thinker ESP32-CAM (Espressif dual-core 32-bit LX6, 520 KB SRAM, 4 MB PSRAM, Wi-Fi / BLE) | Coordinates sensor reads, executes directional FSM, captures doorway images, manages serial modem | 280.00 |
| Image Sensor | OmniVision OV2640 (2-Megapixel CMOS Sensor, 68-degree lens, QVGA snapshot mode) | Captures doorway passenger crossings during optical beam interrupt events | Included w/ board |
| Satellite Receiver | u-blox NEO-6M GPS Module (50-channel engine, ceramic patch antenna, UART interface) | Captures vehicle latitude, longitude, ground speed, and compass heading | 220.00 |
| Cellular Modem | LuatOS Air780E LTE Cat-1 Module (4G LTE bands B1/B3/B5/B8/B34/B39/B40/B41, UART AT interface) | Streams telemetry packets and uploads image bursts to cloud MQTT broker | 380.00 |
| Photoelectric Sensors | Dual E18-D80NK Infrared Sensors (Adjustable range 3cm-80cm, NPN open-collector output) | Detects passenger doorway crossings; triggers directional interrupt logic | 360.00 (pair) |
| Voltage Regulator | XL4016 Step-Down Buck Converter (DC 8V-40V input to stable 5V DC output, 8A max) | Regulates fluctuating vehicle battery voltage to protect embedded electronics | 150.00 |
| Power Protection | In-line 3A Automotive Fuse Holder & 1000uF Filter Capacitor | Protects system against vehicle alternator voltage spikes | 60.00 |
| Enclosure & Wiring | Custom 3D-Printed Weatherproof ABS Enclosure, mounting brackets, shielded cabling | Houses electronics on vehicle cab and doorway; withstands tropical rain and heat | 450.00 |
| SIM Card & Storage | Micro-SD Card (16GB Class 10) & Commercial Prepaid 4G LTE SIM Card | Stores offline event logs; connects to cellular network | 500.00 |
| Total Hardware Cost | Complete FlowJeep On-Board Vehicle Telematics Unit | Complete Vehicle Hardware Unit | 2,400.00 |

#### Software, Cloud, and Machine Learning Components

The platform operates across modern web technologies, cloud databases, and machine learning libraries:

Table 2. Software, Cloud, and Machine Learning Components of FlowJeep

| Software Layer | Component & Technology | Specific Function in FlowJeep | License / Service Tier |
| :--- | :--- | :--- | :--- |
| Client Frontend | React 19.0.1, TypeScript 7.0.2, Vite 8.3.0, Tailwind CSS 4.3.3 | Renders responsive commuter map, wait broadcast, and driver radar interfaces | Open Source (MIT) |
| Mapping Engine | Leaflet 1.9.4 & OpenStreetMap Vector Tiles | Displays vehicle markers, route polylines, and passenger queue pings | Open Source (BSD-2) |
| Spatial Indexing | RBush R-Tree Indexing Engine (jeepneyCorridors.ts) | Snaps user coordinate pins to corridor road vectors in sub-millisecond time | Open Source (MIT) |
| Cloud Database | Google Firebase Realtime Database (Singapore region) | Synchronizes vehicle telemetry, doorway events, and waiting markers across clients | Free Spark / Blaze PayG |
| Message Broker | HiveMQ Cloud MQTT Broker (Port 8883 TLS) | Relays telemetry packets and snapshot bursts from on-board modems to bridge | Free Cloud Tier |
| Edge Vision Daemon | Python 3.12, OpenCV 4.9.0, Paho-MQTT (bridge.py) | Receives image bursts, executes detection, reconciles counts, writes to database | Custom Python Script |
| Object Detection | Ultralytics YOLOv8n (yolov8n.pt, 3.2M parameters) | Detects human bodies in doorway snapshot frames to eliminate grouped count errors | Open Source (AGPL-3.0) |
| Machine Learning | Scikit-learn Random Forest Regressor (rf_model_service.py) | Forecasts corridor occupancy from temporal indicators and weather variables | Open Source (BSD-3) |
| Live Weather API | OpenWeatherMap OneCall API | Queries live ambient temperature, humidity, and precipitation for ML load inference | Free Developer Tier |
| Historical Weather | Open-Meteo Historical Archive API | Queries multi-year climate records to build training baselines for passenger demand | Open Access (Non-commercial) |
| Administrative UI | FlowJeep Admin Management Portal (AdminPortal.tsx) | Allows cooperative managers to register vehicles, assign hardware, and track drivers | Custom Enterprise Portal |

### Normalized Cloud Database Architecture

FlowJeep organizes data across ten normalized nodes in the Google Firebase Realtime Database:
1. `/live_telemetry/{jeepneyId}`: Stores current vehicle coordinates, ground speed, heading, satellite lock metrics, occupied seats, capacity percentage, three-tier load badges, and timestamps updated every three seconds.
2. `/waiting_commuters/{pingId}`: Stores crowdsourced passenger waiting coordinates, pickup status flags, submission timestamps, and automatic expiration cutoffs set to twenty minutes.
3. `/doorway_events/{eventId}`: Records chronological boarding and alighting transitions, storing direction flags, optical trip counts, vision detection tallies, and fused passenger totals.
4. `/demand_hotspots/{stopId}`: Aggregates passenger waiting requests into spatial clusters along General Luis Street to inform dispatch decisions.
5. `/forecast_records/{routeId}`: Stores Random Forest occupancy predictions across scheduled departure windows.
6. `/users/{userId}`: Stores user profile records and security role authorizations for commuters, drivers, dispatchers, and administrators.
7. `/jeepneys/{jeepneyId}`: Stores fleet vehicle attributes, including license plate numbers, cooperative body numbers, total seat capacities, and route assignments.
8. `/devices/{deviceId}`: Stores hardware unit metadata, mapping ESP32-CAM MAC addresses and cellular modem IMEI numbers to assigned vehicles.
9. `/routes/{routeId}`: Stores vector coordinates, stop sequences, and road segment lengths for the Malinta to Novaliches corridor.
10. `/system_config`: Stores platform operational parameters, including timeout durations, notification thresholds, and external API connection keys.

### Cost-Benefit Analysis and Economic Feasibility

Traditional paratransit operators face narrow operating margins that prevent the adoption of commercial fleet systems:
1. Capital Expenditure Comparison: Commercial transit telematics systems in Metro Manila require capital investments exceeding 25,000 pesos per vehicle, with mandatory recurring server charges of 800 pesos per unit each month. FlowJeep integrates modular consumer electronics to reduce hardware fabrication costs to 2,400 pesos per unit.
2. Cellular Data Operating Costs: Streaming continuous video over cellular networks consumes dozens of gigabytes per month, requiring expensive corporate data subscriptions. FlowJeep uses event-driven MQTT telemetry packets and triggered snapshot bursts, keeping data consumption under 1.5 gigabytes and cellular SIM expenditure below 100 pesos per vehicle each month.
3. Driver Payback Period: Traditional jeepney drivers along General Luis Street waste two to three liters of diesel each day cruising empty road stretches. Using the commuter demand radar map, drivers locate waiting passenger clusters, increasing passenger pickups and saving an estimated 120 to 180 pesos in fuel expenses each day. These fuel savings allow drivers to recover the 2,400-peso unit cost within two months of active route service.

### Mechanism for Sustainability

FlowJeep ensures long-term operational viability across four engineering and institutional pillars:
1. Modular Hardware Maintainability: The system uses standard commercial off-the-shelf components. If an E18-D80NK optical sensor or ESP32-CAM board fails, replacement modules cost below 500 pesos. Local automotive electricians can replace damaged components using standard hand tools without factory assistance.
2. Electrical Vehicle Protection: The vehicle unit draws under 5 watts of DC power from the jeepney battery through an XL4016 step-down converter equipped with transient voltage suppression and reverse polarity protection. This low electrical load prevents battery drain and shields sensitive microcontroller circuits from alternator voltage spikes.
3. Open Browser Delivery: Commuters access the tracking application through open web standards using React and Leaflet on mobile browsers. This architecture eliminates app store commissions, developer account renewals, and operating system update incompatibilities.
4. Institutional Cooperative Ownership: The research team transfers backend management procedures to MAVANODA cooperative personnel. Operating the platform on entry-level Firebase and Python hosting tiers ensures system continuity after the academic research phase concludes.

### MAVANODA Transport Cooperative Partnership and Deployment Protocol

The research team established a formal deployment partnership with the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Cooperative (MAVANODA):
1. Pilot Vehicle Installation: Technicians mount the weatherproof ABS enclosure on the vehicle cab roof, positioning the u-blox GPS antenna with an unobstructed view of the sky. Electricians connect the power converter to the vehicle ignition switch. Mechanics mount the dual E18-D80NK optical sensors across the rear doorway at a height of 1.1 meters, aligning the optical beams across the passenger entrance.
2. Driver Radar Interface: Drivers position a mobile phone on the dashboard running the driver radar screen (`DriverMapScreen.tsx`). The interface displays approaching passenger wait markers along General Luis Street without requiring manual driver inputs during transit.
3. Dispatcher Fleet Management: Cooperative dispatchers at the Malinta terminal monitor vehicle headways, passenger volumes, and hardware health flags through the administrative portal (`AdminPortal.tsx`), adjusting vehicle dispatch intervals during peak morning and evening travel periods.

### Statistical Treatment of Data

Statistical evaluations test empirical field data against the six engineering Assumptions of the Study:

1. System Quality Evaluation (Assumption 1): The one-sample t-test determines whether mean commuter and evaluator ratings across the five ISO/IEC 25010:2023 quality characteristics exceed the Good benchmark of 3.50 at alpha = 0.05.
2. GPS Spatial Accuracy (Assumption 2): The one-sample t-test determines whether mean Haversine positional error across reference points remains below the 13.0-meter urban multipath ceiling at alpha = 0.05.
3. Dynamic Arrival Accuracy (Assumption 3): The one-sample t-test determines whether mean absolute arrival deviation remains below the 90-second operational threshold at alpha = 0.05.
4. Passenger Counting and Occupancy Prediction (Assumption 4): A one-way repeated measures ANOVA compares standalone infrared counts, fused optical-vision counts, and field observer ground-truth tallies across trip segments, verifying error reduction under 2.0 persons. Pearson correlation (r), coefficient of determination (R²), Mean Absolute Error (MAE), and Root Mean Square Error (RMSE) evaluate Random Forest load prediction fit against observer counts, testing whether R² reaches or exceeds 0.50.
5. Commuter Technology Adoption (Assumption 5): The one-sample t-test evaluates whether mean Likert scores for Perceived Usefulness and Perceived Ease of Use exceed the adoption benchmark of 3.50 at alpha = 0.05.
6. Network Connectivity and Cellular Latency (Assumption 6): Descriptive statistics compute mean packet transmission latency and percentage marker display success rates against the 3.0-second delay benchmark and 90 percent success standard.
"""

# Compile to Markdown
md_out = os.path.join('Paper', 'Chapter_3_Revised.md')
with open(md_out, 'w', encoding='utf-8') as f:
    f.write(chapter_3_text)

final_md_out = os.path.join('Paper', 'Chapter_3_Final.md')
with open(final_md_out, 'w', encoding='utf-8') as f:
    f.write(chapter_3_text)

print(f'Successfully compiled {md_out} and {final_md_out}')

# Build Word Document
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

# Parse Markdown into Word document
lines = chapter_3_text.split('\n')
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
    elif line.startswith('- '):
        content = line[2:]
        if ':' in content and len(content.split(':')[0]) < 45:
            parts = content.split(':', 1)
            add_p(parts[1], bold_prefix=parts[0] + ':', space_after=3)
        else:
            add_p(content, bold_prefix='• ', space_after=3)
    elif line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. ') or line.startswith('6. '):
        prefix = line[:3]
        content = line[3:]
        if ':' in content and len(content.split(':')[0]) < 55:
            parts = content.split(':', 1)
            add_p(parts[1], bold_prefix=f'{prefix}{parts[0]}:', space_after=3)
        else:
            add_p(content, bold_prefix=prefix, space_after=3)
    elif line.startswith('---'):
        continue
    else:
        add_p(line)

# Handle trailing table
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

saved_revised_docx = safe_save(doc, "Chapter_3_Revised")
saved_final_docx = safe_save(doc, "Chapter_3_Final")

# Strict audit
with open(md_out, encoding='utf-8') as f:
    text = f.read()
em_count = text.count('—') + len(re.findall(r'[^\-]--[^\-]', text))
words = re.findall(r'\b[a-zA-Z]+ly\b', text, re.I)
allowed = {'early', 'family', 'apply', 'supply', 'rely', 'rally', 'july', 'poly', 'only', 'assembly'}
flagged = [w for w in words if w.lower() not in allowed]
print(f'Chapter 3 Final Em dashes count: {em_count}')
print(f'Chapter 3 Final Flagged -ly words count: {len(flagged)} ({set(flagged)})')
