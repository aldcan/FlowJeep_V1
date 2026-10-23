import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_report():
    doc = docx.Document()

    # Page Margins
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

    # Title & Metadata
    title = doc.add_paragraph()
    title.paragraph_format.space_before = Pt(0)
    title.paragraph_format.space_after = Pt(2)
    t_run = title.add_run('FLOWJEEP: Comprehensive System Assessment, Gap Analysis, and Revision Report')
    t_run.font.name = 'Arial'
    t_run.font.size = Pt(17)
    t_run.font.bold = True
    t_run.font.color.rgb = RGBColor(15, 23, 42)

    sub = doc.add_paragraph()
    sub.paragraph_format.space_after = Pt(12)
    s_run = sub.add_run('Thesis Manuscript vs. Actual Implemented System Evaluation | PUP College of Engineering')
    s_run.font.name = 'Arial'
    s_run.font.size = Pt(10.5)
    s_run.font.bold = True
    s_run.font.color.rgb = RGBColor(227, 27, 35)

    add_p('October 15, 2026', 'Date of Audit: ')
    add_p('Malinta–Novaliches Route (MAVANODA Transport Cooperative)', 'Target Corridor: ')
    add_p('ISO/IEC 25010:2023 Software Product Quality Model', 'Evaluation Standard: ')
    add_p('Pre-Modification System Audit & Requirement Verification', 'Phase: ')

    # Executive Summary
    add_header('Executive Summary', level=1)
    add_p('This report establishes the ground-truth technical comparison between the FlowJeep Thesis Manuscript ("FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load Prediction System with Commuter Demand Mapping") and the Actual Implemented Software and Hardware System present in the project repository.')
    add_p('The current implemented system serves as the primary source of truth for what has actually been engineered, while the thesis represents the intended baseline of requirements, research questions, hypotheses, and scope.')

    # 1. Current System Summary
    add_header('1. Current System Summary', level=1)
    add_p('Built with React 19, TypeScript, Vite 8, Tailwind CSS 4, and Leaflet. Features interactive map tracking, client-side RBush R-Tree corridor snapping, live approaching vehicle feeds with 3-tier capacity badges, commuter "I\'m Waiting" broadcast pings, driver radar navigation map, admin fleet management portal, and hybrid weather forecasting (OpenWeather + Open-Meteo).', '1. Frontend Web Application (src/): ')
    add_p('Firmware runs on the AI Thinker ESP32-CAM board with an OV2640 sensor, dual E18-D80NK infrared sensors, u-blox NEO-6M GPS, and an Air780E LTE Cat-1 cellular module. Uses bridge.py via HiveMQ MQTT to receive camera snapshot bursts upon doorway beam events, executes Ultralytics YOLOv8n person detection to verify boarding/alighting counts, and syncs occupancy to Firebase RTDB.', '2. Edge Hardware & AI Vision Pipeline (camera_vision_backend/): ')
    add_p('Firebase Realtime Database (flowjeep-bf08a, Singapore region) with normalized nodes: /live_telemetry, /doorway_events, /waiting_commuters, /demand_hotspots, /forecast_records, /users, /jeepneys, /devices, /routes, and /system_config.', '3. Cloud Synchronization Layer: ')

    # 2. Thesis Requirements Summary
    add_header('2. Thesis Requirements Summary', level=1)
    add_p('Malinta–Novaliches jeepney corridor, 2 prototype traditional units operated by MAVANODA.', 'Target Corridor & Fleet: ')
    add_p('ESP32-S3 microcontroller, Arducam OV2640, dual E18-D80NK infrared sensors, u-blox NEO-6M GPS, SIM7600 4G LTE module, XL4016 Buck converter.', 'Hardware Materials (Table 1): ')
    add_p('Flutter SDK (commuter mobile app), Blynk IoT (operator dashboard), Python Flask backend, YOLOv8n + ByteTrack vision, Scikit-learn Random Forest regression (R2 >= 0.50), OpenWeatherMap API, OSRM routing, Nominatim, Firebase RTDB.', 'Software Stack (Table 2): ')
    add_p('RQ 2.1-2.3 (Hardware, Software, Cloud status); RQ 4.1 (Location tracking < 13m error); RQ 4.2 (Automated IR+vision counting with 3-tier status); RQ 4.3 (Random Forest load prediction); RQ 4.4 (ETA via snapping to nearest stop with offset distance); RQ 4.5 (Commuter waiting marker display reliability >= 90%).', 'Core Research Questions: ')

    # 3. Gap Analysis Table
    add_header('3. Thesis vs. Current System Gap Analysis', level=1)

    table_data = [
        ('Feature / Dimension', 'Thesis Manuscript Specification', 'Current Implemented System', 'Gap Category', 'Target Action'),
        ('Commuter Frontend Framework', 'Flutter SDK (Dart) for Android and iOS', 'React 19 + TypeScript + Vite 8 Web Application (PWA)', 'IMPLEMENTED DIFFERENTLY', 'THESIS -> SYSTEM (Update manuscript to document web app)'),
        ('Operator Interface', 'Blynk IoT mobile dashboard (Virtual Pins V0-V13)', 'Built-in Web Portals: Driver Radar & Operator/Admin Portal', 'IMPLEMENTED DIFFERENTLY', 'THESIS -> SYSTEM (Document native web dashboards)'),
        ('Edge Hardware Board', 'ESP32-S3-WROOM-1 (N8R8) with native DVP', 'AI Thinker ESP32-CAM board with OV2640', 'IMPLEMENTED DIFFERENTLY', 'THESIS -> SYSTEM (Document ESP32-CAM in Chapter 3 Table 1)'),
        ('Cellular Modem', 'SIMCom SIM7600 4G LTE module', 'LuatOS Air780E LTE Cat-1 cellular module', 'IMPLEMENTED DIFFERENTLY', 'THESIS -> SYSTEM (Document Air780E as evaluated Cat-1 modem)'),
        ('Corridor Designation', 'Malinta–Novaliches corridor (MAVANODA)', 'Forecast uses Malinta; Main map and configs default to Route 1 EDSA', 'POTENTIAL ISSUE', 'SYSTEM -> THESIS & CONFIG (Standardize to Malinta-Novaliches)'),
        ('Fused Passenger Counting', 'Dual E18-D80NK IR beams cross-validated by YOLOv8n', 'Verified in bridge.py and flowjeep_esp32cam.ino via MQTT', 'MATCHING', 'SYSTEM -> SYSTEM (Deprecate legacy main.py)'),
        ('Passenger Load ML Model', 'Scikit-learn Random Forest regression', 'Python model implemented in rf_model_service.py; UI disconnected', 'IMPLEMENTED DIFFERENTLY / PARTIAL', 'BOTH (Connect ML output to frontend forecast views)'),
        ('Weather API Integration', 'OpenWeatherMap API', 'Hybrid Engine: OpenWeatherMap (live) + Open-Meteo Historical Archive', 'IMPLEMENTED BUT NOT DOCUMENTED', 'THESIS -> SYSTEM (Document Open-Meteo historical fusion)'),
        ('Commuter Demand Mapping', 'One-tap "I\'m Waiting" broadcast; live marker on driver map', 'Fully functional via WaitingScreen.tsx and DriverMapScreen.tsx', 'MATCHING', 'None (Fully verified functional)'),
        ('Geospatial Stop Snapping', 'Snap to nearest roadside stop; show offset distance label', 'RBush R-Tree snapping works; missing exact offset distance label', 'IMPLEMENTED DIFFERENTLY', 'SYSTEM -> THESIS (Add exact offset distance label to UI)'),
        ('ETA Calculation', 'Real-time GPS speed + historical profile + OSRM distance', 'MainInterface uses flat formula (distKm / 22)*60; OSRM in backend', 'IMPLEMENTED DIFFERENTLY', 'SYSTEM -> THESIS (Upgrade frontend ETA to use corridor profiles)'),
        ('Database Architecture', 'Firebase Realtime Database NoSQL', 'Standardized production schema (/live_telemetry, /waiting_commuters)', 'MATCHING', 'THESIS -> SYSTEM (Update Chapter 3 database tables)'),
    ]

    table = doc.add_table(rows=len(table_data), cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_widths = [Inches(1.2), Inches(1.4), Inches(1.6), Inches(1.1), Inches(1.2)]

    for r_idx, row in enumerate(table.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths[c_idx]
            text = table_data[r_idx][c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(text)
            run.font.name = 'Arial'
            run.font.size = Pt(8)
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

    # 4. Technical Issues
    add_header('4. Technical Issues & Internal System Inconsistencies', level=1)
    add_p('Running "npm run lint" revealed 15 TypeScript errors in AdminPortal.tsx and databaseService.ts due to schema property mismatches (e.g. ipAddress vs esp32CamIp, capacity vs totalSeats). This caused AdminPortal.tsx to be commented out and replaced with a blank screen in App.tsx.', '1. TypeScript Compilation Errors in AdminPortal.tsx: ')
    add_p('In camera_vision_backend/main.py (lines 208-223), camera detection events patch hardcoded coordinates [14.6544, 120.9839], overwriting real GPS coordinates from the GPS module. bridge.py resolves this, but main.py remains active.', '2. Telemetry Overwriting in Legacy main.py: ')
    add_p('While the thesis evaluates Malinta–Novaliches with MAVANODA, camera_vision_backend/config.py, gps_backend/config.py, and MainInterface.tsx default to Baclaran–Monumento (Route 1).', '3. Route Configuration Inconsistency: ')

    # 5. Objective Compliance
    add_header('5. Objective Compliance Matrix', level=1)
    obj_data = [
        ('Thesis Objective', 'Current Implementation', 'Status', 'Evidence / Location', 'Required Action'),
        ('RQ 2.1 Hardware Integration', 'ESP32-CAM with Air780E/SIM7600, NEO-6M, dual E18-D80NK', 'Fully Implemented', 'flowjeep_esp32cam.ino, gps.ino', 'Document Air780E/ESP32-CAM in thesis'),
        ('RQ 2.2 Software & ML Model', 'React app functional; Random Forest exists in Python', 'Partially Implemented', 'ForecastScreen.tsx, rf_model_service.py', 'Connect ML predictions to frontend view'),
        ('RQ 2.3 Cloud Infrastructure', 'HiveMQ MQTT to bridge.py syncing to Firebase RTDB', 'Fully Implemented', 'bridge.py, firebase.ts', 'Document bridge architecture in thesis'),
        ('RQ 4.1 Vehicle Location Tracking', 'Real-time GPS stream on Leaflet map over corridor', 'Fully Implemented', 'MainInterface.tsx, jeepneyCorridors.ts', 'Verify field GPS accuracy (< 13m)'),
        ('RQ 4.2 Fused Passenger Counting', 'Dual IR beams triggering YOLOv8n doorway verification', 'Fully Implemented', 'bridge.py, flowjeep_esp32cam.ino', 'Clean up legacy main.py script'),
        ('RQ 4.3 Random Forest Prediction', 'Scikit-learn model calibrated on temporal/weather data', 'Partially Implemented', 'train_rf_model.py, rf_model_service.py', 'Populate /forecast_records in Firebase'),
        ('RQ 4.4 Dynamic ETA & Snapping', 'R-Tree snapping functional; ETA uses flat speed formula', 'Partially Implemented', 'jeepneyCorridors.ts, MainInterface.tsx', 'Add offset distance label to UI'),
        ('RQ 4.5 Commuter Demand Markers', 'One-tap broadcast rendering radar markers on driver map', 'Fully Implemented', 'WaitingScreen.tsx, DriverMapScreen.tsx', 'Benchmark latency for Hypothesis 6'),
    ]

    t_obj = doc.add_table(rows=len(obj_data), cols=5)
    t_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t_obj.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths[c_idx]
            text = obj_data[r_idx][c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(text)
            run.font.name = 'Arial'
            run.font.size = Pt(8)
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

    # 6. Recommended Priorities
    add_header('6. Recommended Action Plan & Priority Order', level=1)
    add_p('Fix 15 TypeScript compilation errors in AdminPortal.tsx and databaseService.ts, and restore <AdminPortal /> in App.tsx so npm run lint and npm run build pass cleanly.', 'Priority 1 (Critical - Code Bug): ')
    add_p('Standardize corridor constants in camera_vision_backend/config.py, gps_backend/config.py, and MainInterface.tsx to default to Malinta–Novaliches (MAVANODA).', 'Priority 2 (High - Research Alignment): ')
    add_p('Update MainInterface.tsx to display the snapped stopping point offset distance label: "Nearest stop point selected (Xm from chosen location)".', 'Priority 3 (High - Thesis RQ 4.4): ')
    add_p('Connect the Random Forest load prediction service to /forecast_records in Firebase RTDB so the commuter forecast view displays model predictions.', 'Priority 4 (Medium - Thesis RQ 4.3): ')
    add_p('Remove fake coordinate overwriting from main.py and update README.md to document bridge.py and flowjeep_esp32cam.ino.', 'Priority 5 (Medium - Technical Debt): ')
    add_p('Update Chapters 1, 2, and 3 of the thesis manuscript Word document to reflect the final implemented software technologies, hardware variants, and database schema.', 'Priority 6 (Documentation): ')

    # 7. Master Checklist
    add_header('7. Master Paper Revision & System Action Checklist', level=1)
    add_header('7.1 Completed Paper Revisions (Chapter 1)', level=2)
    add_p('Replaced research hypotheses with 6 quantitative engineering/operational assumptions mapped to SOP research questions.', '[X] Assumptions of the Study: ')
    add_p('Designated MAVANODA Transport Cooperative as the primary institutional beneficiary under its formal research/deployment agreement.', '[X] Primary Institutional Partner: ')
    add_p('Documented four strategic operational reasons for selecting the Malinta to Novaliches corridor in Scope & Limitations.', '[X] Corridor Rationale: ')
    add_p('Wove operational problem validation directly into the Input-Process-Output conceptual narrative without creating an isolated heading.', '[X] Problem Validation: ')
    add_p('Updated technical terms for AI Thinker ESP32-CAM, LuatOS Air780E, R-Tree snapping, and Firebase RTDB.', '[X] Definition of Terms: ')
    add_p('Relocated Cost-Benefit Analysis and Sustainability to Chapters 3 and 4 to provide complete engineering schematics and financial data.', '[X] Structure Realignment: ')
    add_p('Rebuilt text into active human voice with zero adverbs and zero em dashes.', '[X] Prose Editing: ')

    add_header('7.2 Pending Paper Revisions (Chapters 2 to 5)', level=2)
    add_p('Review LTE Cat-1 telematics, React/TypeScript PWA paratransit access, hybrid OpenWeather/Open-Meteo services, and IR-triggered image bursts.', '[ ] Chapter 2 (Literature Review): ')
    add_p('Document React/TypeScript PWA stack, ESP32-CAM + Air780E IoT modem, YOLOv8n burst verification, normalized Firebase RTDB schema, R-Tree snapping, itemized Cost-Benefit Analysis (BOM), 4-pillar Mechanism for Sustainability, and MAVANODA deployment protocol.', '[ ] Chapter 3 (Methodology & Architecture): ')
    add_p('Present empirical results for GPS spatial error (<13m), optical-vision passenger counting accuracy, Random Forest occupancy prediction, marker latency, cost-benefit savings, durability logs, ISO/IEC 25010 scores, and TAM survey ratings.', '[ ] Chapter 4 (Results & Discussion): ')
    add_p('Formulate conclusions aligned with the 6 Assumptions and 5 SOP questions, fleetwide scaling roadmap for MAVANODA, and LTFRB modernization recommendations.', '[ ] Chapter 5 (Conclusions & Recommendations): ')

    add_header('7.3 Pending System Codebase Actions', level=2)
    add_p('Resolve property mismatches in AdminPortal.tsx and databaseService.ts, and re-enable <AdminPortal /> in App.tsx.', '[ ] Fix 15 TypeScript Errors: ')
    add_p('Update fallback corridor constants in backend and frontend configurations to default to Malinta - Novaliches.', '[ ] Standardize Corridor Route: ')
    add_p('Add offset distance feedback string to MainInterface.tsx: "Nearest stop point selected (Xm from chosen location)".', '[ ] UI Stopping Point Offset: ')
    add_p('Populate /forecast_records in Firebase RTDB from the Random Forest service to feed ForecastScreen.tsx.', '[ ] Connect ML Model to Forecast UI: ')
    add_p('Remove fake coordinate overwriting in main.py and standardize on bridge.py.', '[ ] Deprecate Legacy Telemetry Patch: ')

    out_path = os.path.join('Paper', 'FLOWJEEP_THESIS_VS_SYSTEM_GAP_ANALYSIS_REPORT.docx')
    try:
        doc.save(out_path)
        print(f'Successfully generated {out_path}')
    except PermissionError:
        out_path = os.path.join('Paper', 'FLOWJEEP_THESIS_VS_SYSTEM_GAP_ANALYSIS_REPORT_Updated.docx')
        doc.save(out_path)
        print(f'Original file locked by Word. Successfully generated fallback {out_path}')

if __name__ == '__main__':
    create_report()
