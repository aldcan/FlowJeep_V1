# -*- coding: utf-8 -*-
"""
merge_chapter3_to_final_manuscript.py

Merges vetted sections from Chapter 3_Revised.docx into Final Manuscript - 3101.docx:
1. Follows the complete official BOM from Chapter 3_Revised.docx:
   - Includes TVS diode D1 (1.5KE27CA, PHP 71.17)
   - Includes Rectifier diode D2 (1N5408, PHP 54.00)
   - Includes EXT_BATT (12V standalone unit, PHP 1,000.00) and PROGRAMMER (FTDI, PHP 150.00)
   - Total prototype allocated hardware cost: PHP 4,056.64 (Vehicle-Tapped: PHP 3,056.64)
2. Aligns narrative with the BOM:
   - Power Regulation Subsystem includes TVS diode 1.5KE27CA and 1N5408 diode
   - Health and Safety Constraints include TVS clamp and 1N5408 reverse polarity protection
   - Sustainability spares list includes TVS diode (PHP 71.17)
   - CBA Table 9 uses CapEx PHP 3,056.64 (vehicle-tapped) + PHP 500 installation = PHP 3,556.64 (Payback: 13.6-14 days)
3. Completely removes Blynk IoT across all tables, captions, and narrative paragraphs in Chapter 3.
4. Table 1.1 includes the full 5-column Dual-Stage Sensor Fusion Failure Mitigation Matrix.
5. Table 2 includes the 12 modern software components (React 19, Capacitor, Vite 8, Leaflet, RBush, Flask, Firebase RTDB, OSRM, OpenWeatherMap, YOLOv8n, Random Forest, MQTT).
6. Preserves Chapters 1, 2, 3D Model, and References completely untouched.
"""

import os
import sys
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

sys.stdout.reconfigure(encoding='utf-8')

DOC_PATH = os.path.join("paper", "manuscripts", "Final Manuscript - 3101.docx")
BACKUP_PATH = os.path.join("paper", "manuscripts", "Final Manuscript - 3101_backup.docx")

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def style_paragraph(p, font_name="Times New Roman", size_pt=11.0, line_spacing=1.15, bold=False, italic=False, color_rgb=None, align=WD_ALIGN_PARAGRAPH.LEFT):
    p.alignment = align
    p.paragraph_format.line_spacing = line_spacing
    for r in p.runs:
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.bold = bold
        r.font.italic = italic
        if color_rgb:
            r.font.color.rgb = color_rgb

def main():
    print(f"Loading base manuscript from: {BACKUP_PATH}")
    doc = docx.Document(BACKUP_PATH)

    # =========================================================================
    # STEP 1: TARGETED IN-PLACE UPDATES TO EXISTING PARAGRAPHS IN CHAPTER 3
    # =========================================================================
    print("Executing targeted in-place paragraph updates...")

    # P377: System Development summary
    doc.paragraphs[377].text = (
        "The research will proceed in two sequentially integrated stages. The first will be system development, "
        "conducted under the Agile framework. Development will be organized into iterative sprints, each producing a "
        "testable increment of the integrated system. Early sprints will establish the core GPS tracking and data "
        "transmission pipeline between the ESP32-CAM / ESP32 edge microcontroller, the u-blox GY-NEO6MV2 GPS module, "
        "and Firebase Realtime Database via the Luat Air780E LTE Cat-1 cellular module. Subsequent sprints will layer "
        "in the bidirectional infrared passenger counting module, the YOLOv8n computer vision verification pipeline with "
        "IR directional fusion logic, the Random Forest regression backend, the ETA computation algorithm with route-constrained "
        "geospatial snapping, and the commuter demand mapping feature. Each sprint will conclude with integration testing "
        "and a functional review against the requirements defined in RQ 2. This iterative structure accommodates the "
        "hardware-software co-design nature of the platform, where embedded sensor behavior under live Metro Manila traffic "
        "conditions may require physical adjustment between development cycles before design decisions are locked (Pargaonkar, 2023)."
    )
    style_paragraph(doc.paragraphs[377])
    print("  [P377] Updated System Development stage summary.")

    # P394: Phase 4 Hardware Assembly
    doc.paragraphs[394].text = (
        "Phase 4: Software-Hardware Assembly and Agile Sprint Development. Phase 4 initiates physical assembly "
        "of the on-board vehicle unit — integrating the ESP32 edge microcontroller, u-blox GY-NEO6MV2 GPS module, "
        "dual E18-D80NK infrared sensor pair, Luat Air780E LTE Cat-1 cellular module, OmniVision OV3660 / OV2640 camera, "
        "and XL4015 (5A) buck converter into a ruggedized, weatherproofed 3D-printed enclosure — and configures the "
        "MQTT broker, cloud relay bridge daemon, and Firebase Realtime Database schema before development sprints begin."
    )
    style_paragraph(doc.paragraphs[394])
    print("  [P394] Updated Phase 4 Assembly.")

    # P395: Sprints 1-6
    doc.paragraphs[395].text = (
        "Development will proceed through six sequential sprints: Sprint 1 will establish the GPS cloud pipeline, "
        "validating end-to-end data transmission from the NEO-6M through the ESP32 and Luat Air780E modem to the "
        "MQTT broker and Firebase RTDB bridge daemon. Sprint 2 will implement the dual E18-D80NK infrared sensor "
        "directional state machine on the ESP32 to decode crossing direction (IR1 -> IR2 for boarding, IR2 -> IR1 "
        "for alighting) using falling-edge hardware interrupts. Sprint 3 will integrate the doorway camera module "
        "with the YOLOv8n computer vision pipeline on the Flask backend, deploying the IR-directed vision counting "
        "rule: when the dual IR sensors detect a crossing event, the sequential beam break determines whether the "
        "event is an entry or an exit, while the camera captures an instantaneous doorway snapshot for YOLOv8n to "
        "count the exact number of passengers, adding or subtracting that count from vehicle occupancy accordingly "
        "to correct optical undercounting during simultaneous multi-passenger crossings. Sprint 4 will train the "
        "11-feature Random Forest regression model on calibrated baseline operational distributions and live "
        "OpenWeatherMap API metrics, deploying the serialized model as a REST inference endpoint. Sprint 5 will "
        "implement the ETA computation engine, incorporating route-constrained geospatial snapping (via OSRM and "
        "client-side RBush 2D R-Tree indexing) to project commuter-selected destination pins to the nearest "
        "jeepney-accessible roadside point along the Malinta–Novaliches corridor polyline, deriving arrival time "
        "estimates from instantaneous GPS speed, position, and historical segment travel times. Sprint 6 will "
        "develop the commuter mobile application and operator dashboard using React 19, TypeScript, Vite, "
        "Tailwind CSS, and Leaflet, packaging the mobile client for Android via Capacitor (and supporting iOS mobile web browsers)."
    )
    style_paragraph(doc.paragraphs[395])
    print("  [P395] Updated Sprints 1-6 (removed Blynk, updated stack).")

    # P396: Phase 4 criteria
    doc.paragraphs[396].text = (
        "The advancement from Phase 4 to Phase 5 requires all six sprints to clear their respective acceptance criteria. "
        "These benchmarks were specifically calibrated to be technically realistic and achievable within the prototyping "
        "constraints of Philippine paratransit research: Sprint 1 (GPS cloud pipeline): GPS payload transmission success "
        "rate ≥ 90% over a 30-minute continuous test under 4G LTE Cat-1; mean Firebase write latency ≤ 3.0 seconds per payload. "
        "Sprint 2 (IR sensor direction logic): direction classification accuracy ≥ 90% across 100 bench-test single-passenger "
        "crossing events at standard inter-sensor spacing. Sprint 3 (vision pipeline and IR-directed counting): person "
        "detection and counting accuracy ≥ 85% on a 50-frame doorway image test set under single and simultaneous "
        "multi-passenger crossing conditions; correct directional assignment of camera counts matching the IR trigger "
        "direction ≥ 90%. Sprint 4 (Random Forest model): R² ≥ 0.50 on 5-fold cross-validation using the baseline "
        "calibrated operational distribution and early corridor records. Sprint 5 (ETA computation engine): mean absolute "
        "deviation ≤ 90 seconds across 20 test-position activations during a controlled corridor run. Sprint 6 (Capacitor/React "
        "application and Operator Dashboard): all system outputs render correctly and synchronize within 3.0 seconds of "
        "a Firebase write event during integration testing on a live cellular connection."
    )
    style_paragraph(doc.paragraphs[396])
    print("  [P396] Updated Sprint acceptance criteria.")

    # P397: Phase 5 Integration Testing
    doc.paragraphs[397].text = (
        "Phase 5: Integration Testing. Phase 5 tests the complete assembled system, verifying that all six sprint "
        "components operate correctly in combination under conditions that individual sprint testing cannot replicate. "
        "Integration testing covers the full data pipeline from sensor event at the vehicle unit to display update in "
        "the Capacitor mobile application, including the IR-direction and camera-count fusion handshake, Firebase-to-client "
        "synchronization latency under concurrent vehicle and commuter load, and the RF inference endpoint's response "
        "time under simultaneous live GPS and weather API inputs."
    )
    style_paragraph(doc.paragraphs[397])
    print("  [P397] Updated Phase 5 Integration Testing.")

    # P408: Passenger counting data collection
    doc.paragraphs[408].text = (
        "The second dimension will record passenger counting data. The dedicated field observer aboard each instrumented "
        "vehicle will tally each boarding and alighting event using a manual hand counter, timestamped against Philippine "
        "Standard Time. After each boarding or alighting event, the observer will record the running passenger count inside "
        "the vehicle and the corresponding count displayed by the FlowJeep mobile application. The IR-only count from "
        "ESP32 edge microcontroller logs, the fused IR-and-vision count (IR + YOLOv8n doorway detection), and the "
        "observer's manual count together will constitute the three within-subject observations required for Hypothesis 4 analysis."
    )
    style_paragraph(doc.paragraphs[408])
    print("  [P408] Updated passenger counting data collection.")

    # P409: ETA accuracy data collection
    doc.paragraphs[409].text = (
        "The third dimension records ETA accuracy data. At each of the twenty pre-selected test positions, a research "
        "team member activates the React 19 / Capacitor destination selector; the application applies route-constrained "
        "geospatial snapping and displays the system-computed ETA to the resolved stopping point alongside a label "
        "indicating the snapping offset distance in meters. The field observer aboard the instrumented vehicle records the "
        "actual arrival time at that stopping point, measured to the nearest second. Each absolute deviation between "
        "system-computed ETA and observed arrival time forms one observation in seconds. These observations form the sample "
        "tested against the 90-second ceiling under Hypothesis 3: the null hypothesis holds that the mean absolute deviation "
        "equals or exceeds 90 seconds, and is rejected when the one-sample t-test confirms the mean falls below that ceiling at α = 0.05."
    )
    style_paragraph(doc.paragraphs[409])
    print("  [P409] Updated ETA accuracy data collection.")

    # P411: Typo fix
    doc.paragraphs[411].text = "Structured Field Observation"
    style_paragraph(doc.paragraphs[411], bold=True, size_pt=11.0)
    print("  [P411] Fixed typo: 'Strucuted' -> 'Structured Field Observation'.")

    # P416: Data Collection Procedure
    doc.paragraphs[416].text = doc.paragraphs[416].text.replace(
        "ESP32-S3 microcontroller will log GPS coordinates, IR-triggered passenger event records with direction flags, and JPEG doorway frames continuously to the Firebase Realtime Database via the SIM7600 4G LTE module.",
        "ESP32 edge microcontroller will log GPS coordinates, IR-triggered passenger event records with direction flags, and JPEG doorway frames to Firebase Realtime Database and the backend server via the Luat Air780E LTE Cat-1 cellular module."
    )
    style_paragraph(doc.paragraphs[416])
    print("  [P416] Updated Data Collection Procedure cellular module.")

    # P426: TAM subscales
    doc.paragraphs[426].text = doc.paragraphs[426].text.replace(
        "the Flutter application's interface", "the FlowJeep application's interface (React 19 / Capacitor)"
    )
    style_paragraph(doc.paragraphs[426])
    print("  [P426] Updated TAM subscales.")

    # P440: Hardware intro
    doc.paragraphs[440].text = (
        "The on-board vehicle unit consolidates essential electronic components, power regulation, circuit protection, "
        "and ruggedized housing into a single assembly mounted on each instrumented jeepney. Each component addresses a "
        "distinct functional requirement within the sensing, processing, or communication layers of the vehicle unit, "
        "as detailed in the Bill of Materials (BOM) in Table 1."
    )
    style_paragraph(doc.paragraphs[440])
    print("  [P440] Updated Hardware Components introduction narrative.")

    # P442: Table 1 caption
    doc.paragraphs[442].text = "Table 1: Bill of Materials (BOM) for the FlowJeep On-Board Vehicle Unit"
    style_paragraph(doc.paragraphs[442], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    print("  [P442] Updated Table 1 caption to BOM.")

    # P443: Introduce Table 1.1 right under Table 1
    doc.paragraphs[443].text = (
        "To ensure robust operational accuracy under real-world public transit conditions, the physical sensor architecture "
        "implements a dual-stage sensor fusion pipeline that explicitly addresses the inherent vulnerabilities of active infrared "
        "(IR) beam sensors and camera vision sensors. Single-modality counting systems frequently suffer from high false-positive rates "
        "caused by environmental factors common inside traditional jeepneys. Table 1.1 outlines the failure mode mitigation matrix implemented in FlowJeep."
    )
    style_paragraph(doc.paragraphs[443])
    print("  [P443] Inserted Table 1.1 introductory narrative.")

    # P445: Software intro
    doc.paragraphs[445].text = (
        "The software, cloud, and analytics architecture spans five runtime environments: the edge microcontroller C++ "
        "firmware, the Python/Flask backend inference server, the cloud relay bridge daemon, the Firebase Realtime Database "
        "cloud synchronization layer, and the client application layer (React 19 web application packaged via Capacitor "
        "for Android mobile devices and accessed via mobile web browsers on iOS). Twelve key software components implement "
        "the system's vision verification pipeline, machine learning prediction engine, IoT communication, geospatial routing, "
        "and user interface surfaces, as detailed in Table 2."
    )
    style_paragraph(doc.paragraphs[445])
    print("  [P445] Updated Software Components introduction narrative.")

    # P448: Hardware selection rationale (Follows BOM)
    doc.paragraphs[448].text = (
        "All hardware components in Table 1 were selected based on three criteria: technical compatibility with the "
        "edge microcontroller's native peripheral interfaces, availability and cost-effectiveness in the local Philippine "
        "electronics market (MakerLab PH, e-Gizmo), and documented robustness in transit IoT deployments. The ESP32 edge "
        "microcontroller was chosen for its integrated dual-core processing architecture and dedicated camera DVP interface, "
        "allowing concurrent execution of the high-speed optical beam state machine and camera frame buffering in external "
        "PSRAM. The OV2640/OV3660 operates at VGA resolution (640×480) for doorway frame capture, producing JPEG-compressed "
        "frames of approximately 15–40 KB. This frame size is well within the available 8 MB PSRAM buffer capacity, "
        "confirming that frame buffering is feasible without exceeding on-chip memory limits. The Luat Air780E LTE Cat-1 "
        "cellular module replaces obsolete 2G/3G modules following national 3G network shutdowns by major Philippine carriers, "
        "providing a highly cost-effective, low-power 4G cellular uplink. The XL4015 buck converter (5A peak rating) and automotive "
        "TVS/rectifier diodes (1.5KE27CA, 1N5408) safeguard delicate logic boards from heavy load dump transients, voltage spikes, and "
        "accidental reverse polarity generated by jeepney alternators and battery connections. Software and cloud components in Table 2 "
        "were chosen for their open-source licensing, modular microservice architecture, and rapid real-time performance."
    )
    style_paragraph(doc.paragraphs[448])
    print("  [P448] Updated hardware & software component selection rationale (faithful to BOM).")

    # P449: Populate with Cellular Signal Loss & Offline Resiliency Backup Plan
    doc.paragraphs[449].text = (
        "Cellular Signal Fluctuation and Offline Data Resiliency Plan:\n"
        "To address cellular signal dropouts and mobile data dead zones along the Malinta–Novaliches corridor (General Luis Street), "
        "FlowJeep incorporates a dual-tier offline data resiliency mechanism:\n"
        "1. Edge Device Circular Telemetry Ring Buffer: When the Luat Air780E cellular modem detects an offline status (loss of "
        "MQTT broker network acknowledgment), the ESP32 activates an internal 500-record circular FIFO buffer allocated in non-volatile "
        "flash memory (SPIFFS/EEPROM). Directional doorway passenger counts, infrared timestamps, and latest GPS fixes continue to log "
        "locally without data loss. Once 4G LTE re-associates, the edge firmware transmits a burst telemetry sync packet to Firebase Realtime "
        "Database, restoring historical continuity.\n"
        "2. Client Application Graceful Degradation and Local Caching: On commuter and operator devices, the React 19 + TypeScript application "
        "(packaged via Capacitor for Android and rendered responsively on iOS browsers) implements offline-first caching via browser "
        "LocalStorage and IndexedDB. During temporary signal dropouts, the application retains the most recently synced vehicle position, "
        "route geometry polyline, and occupancy tally in client memory, while displaying an amber 'Offline Mode (Last updated: HH:MM)' chip "
        "in the header. The estimated arrival time (ETA) smoothly transitions from real-time GPS telemetry to a dead-reckoning projection "
        "calibrated by historical segment travel times. An exponential backoff listener monitors online events (navigator.onLine); as soon as "
        "connectivity resumes, the application silently re-synchronizes with Firebase Realtime Database without requiring a manual page refresh."
    )
    style_paragraph(doc.paragraphs[449])
    print("  [P449] Populated with Cellular Signal Fluctuation & Offline Resiliency Backup Plan.")

    # P462 to P467: Block Diagram of Design Project (Figure 3 narrative following BOM)
    doc.paragraphs[462].text = (
        "Figure 3 presents the hardware block diagram of the FlowJeep on-board vehicle unit, detailing the physical "
        "electronic modules, electrical interfaces, power conditioning paths, and wired interconnections integrated into "
        "the custom enclosure. The hardware architecture comprises five dedicated physical subsystems: the vehicle power "
        "regulation and protection subsystem, the central edge processing subsystem, the peripheral sensing subsystem, the wired cellular "
        "telecommunication subsystem, and the physical diagnostic and control interface."
    )
    style_paragraph(doc.paragraphs[462])

    doc.paragraphs[463].text = (
        "1. Vehicle Power Regulation and Protection Subsystem: The prototype draws operational power directly from the jeepney's nominal "
        "12V DC automotive lead-acid battery and alternator. To safeguard sensitive digital electronics against severe electrical transients "
        "common in public utility vehicles (e.g., alternator load dumps, inductive spikes, and cranking voltage dips), power enters through "
        "a heavy-duty 2-pin screw terminal block followed by a 12V DC latching rocker switch (SW1) and a 3A automotive blade fuse housed in "
        "a waterproof inline 16 AWG holder. Reverse polarity protection is enforced by a 1N5408 rectifier diode (3A, 1000V), while high-voltage "
        "transient surges are clamped by a 1.5KE27CA bidirectional Transient Voltage Suppressor (TVS) diode. Conditioned DC power feeds into "
        "an XL4015 DC-DC step-down switching buck converter (5A continuous rating), which efficiently steps the noisy 12V–14.4V automotive "
        "line down to a stable, regulated 5.0V DC system rail (VCC). High-frequency switching ripple is suppressed using low-ESR electrolytic "
        "filter capacitors (470 µF / >=50V at input; 1000 µF / 16V at output) alongside a 100 nF ceramic decoupling capacitor, distributing "
        "clean 5.0V power to the microcontroller, cellular modem, GPS receiver, and active infrared sensors."
    )
    style_paragraph(doc.paragraphs[463])

    doc.paragraphs[464].text = (
        "2. Central Edge Processing Subsystem: Central processing is performed by an ESP32-CAM / ESP32 edge microcontroller module "
        "(U1) running a dual-core 32-bit Xtensa LX6 microprocessor clocked at 240 MHz, equipped with 520 KB internal SRAM and 8 MB "
        "external Pseudo-Static RAM (PSRAM). The microcontroller manages all low-level hardware orchestration via dedicated freeRTOS "
        "tasks, including asynchronous NMEA sentence parsing, sub-millisecond GPIO interrupt handling for doorway directional "
        "transit, instant camera frame capture triggering, and serial AT command telemetry dispatch."
    )
    style_paragraph(doc.paragraphs[464])

    doc.paragraphs[465].text = (
        "3. Peripheral Sensing and Ingress Detection Subsystem: Mounted at strategic vehicle points and interfaced directly to "
        "the microcontroller: (a) Geospatial Positioning: A u-blox GY-NEO6MV2 GPS receiver paired with an external active SMA patch "
        "antenna mounted on the vehicle roof is hardwired to the microcontroller via hardware serial UART1 (9600 bps), streaming NMEA 0183 "
        "sentences at 1 Hz; (b) Directional Doorway Beam Detection: Two E18-D80NK active infrared photoelectric sensors are installed "
        "across the doorway threshold in an inline sequence (~18–25 cm separation). Their active-LOW NPN open-collector signal lines are "
        "wired directly to hardware interrupt-enabled GPIO pins with 10 kΩ pull-up resistors to decode physical entry versus exit "
        "directionality with microsecond precision; and (c) Optical Doorway Capture: An OmniVision OV3660 / OV2640 camera sensor is "
        "hardwired to the ESP32 camera controller via an 8-bit parallel Digital Video Port (DVP) and SCCB configuration bus using a "
        "24-pin flexible flat cable (FFC) extension, capturing an instant high-resolution JPEG snapshot of the doorway threshold "
        "exclusively upon an IR trip event.\n\n"
        "4. Wired Cellular Telecommunication Subsystem: Remote data telemetry is provided by an industrial Luat Air780E LTE Cat-1 "
        "cellular module featuring an on-board Nano SIM slot and an external SMA 4G whip antenna. The cellular modem is permanently "
        "and directly wired to the ESP32 microcontroller via hardware UART2 (115200 bps baud rate). The microcontroller exercises full "
        "serial control over the modem using standardized 3GPP AT commands and embedded TCP/IP-MQTT protocol stacks, ensuring robust, "
        "low-latency transmission of telemetry payloads to the remote cloud broker over cellular RF.\n\n"
        "5. Physical Diagnostics and Controls: The board incorporates 5mm status LEDs connected to GPIO outputs through 1 kΩ "
        "current-limiting resistors to provide immediate visual confirmation of power rails, GPS satellite lock, and cellular network "
        "registration. A tactile momentary push button (SW2) wired to the microcontroller EN/BOOT line allows manual system rebooting, "
        "calibration mode activation, and firmware programming via a 3-pin FTDI header."
    )
    style_paragraph(doc.paragraphs[465])

    doc.paragraphs[466].text = (
        "Software and Cloud Data Flow: The on-board vehicle unit transmits data across two parallel paths. The first path carries "
        "GPS coordinates, speed, heading, and running passenger count telemetry. The Luat Air780E LTE Cat-1 module transmits this data "
        "to an MQTT broker via secure cellular TCP/IP. A cloud relay bridge daemon (firebase_mqtt_bridge.py) subscribes to these MQTT topics "
        "and performs sub-100ms atomic updates to Firebase Realtime Database. Firebase then synchronizes incoming vehicle telemetry and "
        "occupancy levels to connected commuter and operator devices running the React 19 / Capacitor application via persistent WebSocket listeners.\n\n"
        "The second path carries event-triggered JPEG doorway frames to the Python/Flask backend server. YOLOv8n processes each received "
        "frame to detect and verify passenger bounding boxes at the doorway threshold. This count is fused with the IR trigger direction "
        "(IR1 -> IR2 for boarding, IR2 -> IR1 for alighting) to resolve simultaneous boarding events. Beyond count fusion, the Flask backend "
        "hosts the Random Forest regression model to predict corridor passenger load from temporal, weather, and historical ridership features, "
        "and the OSRM routing engine with client-side RBush 2D R-Tree spatial indexing to snap destination pins and compute dynamic ETAs. "
        "Commuter GPS coordinates submitted through the 'I'm Waiting' feature write directly to Firebase Realtime Database and render on "
        "commuter and operator map surfaces in real time."
    )
    style_paragraph(doc.paragraphs[466])

    doc.paragraphs[467].text = (
        "A feedback loop connects the output of the backend server back to its Random Forest model. Vision-corrected passenger counts "
        "accumulated during active route operation are fed back into the model as additional labeled training data at defined retraining "
        "intervals. This mechanism ensures that load prediction accuracy improves as operational ridership data from the Malinta–Novaliches "
        "corridor accumulates, progressively enriching the training dataset with corridor-specific ridership patterns accumulated during "
        "active route operation."
    )
    style_paragraph(doc.paragraphs[467])
    print("  [P462-P467] Updated Figure 3 Subsystems and Software Data Flow (faithful to BOM, no Blynk).")

    # Table Captions in Statistical Treatment
    doc.paragraphs[490].text = "Table 4. Master Summary of Hypothesis Thresholds and Statistical Benchmarks"
    style_paragraph(doc.paragraphs[490], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.paragraphs[493].text = "Table 5. One-sample t-test parameters for Hypothesis 1"
    style_paragraph(doc.paragraphs[493], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.paragraphs[496].text = "Table 6. One-sample t-test parameters for Hypothesis 5"
    style_paragraph(doc.paragraphs[496], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.paragraphs[504].text = "Table 7. Statistical test selection and observation units for Hypothesis 2 and 3"
    style_paragraph(doc.paragraphs[504], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    # P512: Hypothesis 4 within-subject description
    doc.paragraphs[512].text = doc.paragraphs[512].text.replace(
        "fused IR-and-vision system (IR + YOLOv8n + ByteTrack)",
        "fused IR-and-vision system (IR + YOLOv8n)"
    )
    style_paragraph(doc.paragraphs[512])

    doc.paragraphs[513].text = "Table 7.1. Statistical procedures and benchmarks for Hypothesis 4"
    style_paragraph(doc.paragraphs[513], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.paragraphs[520].text = "Table 8. Performance thresholds for the commuter demand marker feature (RQ 4.5)"
    style_paragraph(doc.paragraphs[520], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    print("  [P490-P520] Corrected sequential table captions in Statistical Treatment.")

    # P523: Economic Constraints (Faithful to BOM)
    doc.paragraphs[523].text = (
        "1. Economic Constraints: Traditional jeepney operators such as MAVANODA operate with tight operating margins and minimal capital reserves. "
        "To ensure practical replicability, all hardware components were selected exclusively from low-cost, commercially available off-the-shelf "
        "catalog modules (ESP32-CAM, u-blox GY-NEO6MV2, E18-D80NK, Luat Air780E, XL4015), keeping the total allocated prototype hardware cost to "
        "approximately PHP 4,056.64 per vehicle (or PHP 3,056.64 when tapping directly into the vehicle's existing 12V battery system). The selection "
        "of the Luat Air780E LTE Cat-1 module (PHP 350.00) rather than expensive industrial modems substantially lowers edge hardware expenses while "
        "providing reliable 4G data rates. On the software side, the system completely eliminates recurring proprietary licensing fees by utilizing "
        "open-source and free-tier technologies: React 19, TypeScript, Vite, Tailwind CSS, Leaflet, RBush 2D R-Tree, Capacitor, Python Flask, "
        "scikit-learn, Ultralytics YOLOv8, OpenStreetMap, OSRM, and Firebase Realtime Database. Packaging the application for Android via Capacitor "
        "avoids Apple App Store developer enrollment fees during initial prototyping, while iOS commuters can access the identical interface via a "
        "responsive mobile web application. Cellular data costs are minimized through the use of MQTT over TLS, which transmits compact binary/JSON "
        "telemetry payloads and event-triggered snapshots rather than continuous video streams.\n\n"
        "To rigorously validate the economic feasibility of FlowJeep for jeepney operators and transport service cooperatives, a comprehensive "
        "Cost-Benefit Analysis (CBA) was conducted based on operational data from the Malinta–Novaliches route, as presented in Table 9."
    )
    style_paragraph(doc.paragraphs[523])

    # P524: Table 9 caption
    doc.paragraphs[524].text = "Table 9: Cost-Benefit Analysis (CBA) for FlowJeep On-Board Deployment (Per Vehicle)"
    style_paragraph(doc.paragraphs[524], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    # P525: Remaining Multiple Constraints & 4-Pillar Sustainability Mechanism (Faithful to BOM)
    doc.paragraphs[525].text = (
        "As demonstrated by the Cost-Benefit Analysis in Table 9, FlowJeep delivers a rapid payback period of less than 14 to 18 operational days. "
        "The initial capital outlay (PHP 3,056.64 for hardware plus PHP 500.00 installation) is rapidly amortized through daily diesel fuel savings "
        "(averaging 2.5 to 3.0 liters per day) achieved by curbing cruising behavior along MacArthur Highway and Paso de Blas. With negligible ongoing "
        "cellular data costs (PHP 65.00/month), each participating jeepney generates an estimated net financial dividend of over PHP 6,700.00 monthly "
        "in added take-home income, proving that the system is not only technically viable but highly economically attractive.\n\n"
        "2. Manufacturability Constraints: The on-board vehicle unit is designed for assembly using standard hand tools, modular pin "
        "interconnects, and non-destructive vehicle mounting, without requiring specialized PCB fabrication equipment or automated "
        "surface-mount assembly. Standard terminal blocks (2-pin 5.00mm for 12V power lines, 3-pin 5.08mm for IR sensors) and DuPont "
        "connectors accommodate 18 AWG stranded power wiring and 22 AWG signal wiring. The custom enclosure is 3D-printed using durable "
        "thermoplastic filament (PETG/ABS), allowing local fabrication, physical adjustments for varied jeepney doorway geometries, "
        "and rapid replacement of damaged physical parts.\n\n"
        "3. Health and Safety Constraints: Operating on public utility vehicles exposes electronic hardware to severe mechanical vibration, "
        "engine heat, road dust, and extreme automotive electrical transients. Electrical safety is safeguarded by a 3A fast-acting automotive blade fuse "
        "housed in an IP67 waterproof inline holder on the positive 12V battery tap line, protecting the vehicle's electrical harness from "
        "overcurrent and short-circuit fires. An automotive-grade 1.5KE27CA bidirectional TVS diode clamps inductive load dumps and alternator "
        "voltage spikes up to 40V, while a 1N5408 diode provides reverse polarity protection against accidental inverted battery connections. "
        "A heavy-duty 12V latching rocker switch allows the driver to manually disconnect the unit when the engine is shut down, eliminating standby "
        "battery drainage during overnight layovers. The enclosure is sealed with a perimeter silicone gasket and PG7 waterproof cable entry "
        "glands to prevent moisture, dust, and diesel exhaust ingress.\n\n"
        "4. Environmental and Ethical Constraints: The vehicle unit draws power directly from the jeepney's 12V electrical system and "
        "incorporates no hazardous lithium-ion batteries, eliminating battery degradation, chemical disposal hazards, and in-cabin thermal "
        "runaway risks. On the ethical and privacy side, the system complies strictly with Republic Act No. 10173 (Data Privacy Act of 2012). "
        "Doorway camera snapshots are captured only upon IR beam interruptions, processed in volatile server memory by YOLOv8n to count detected "
        "bodies, and then permanently deleted from server storage within 24 hours. No facial recognition algorithms or biometric identifiers "
        "are implemented. Commuter 'I'm Waiting' signals are stored in Firebase as anonymous geographic coordinates without collecting user "
        "identities, phone numbers, or tracking individual commuter travel histories.\n\n"
        "5. Mechanism for Long-Term Sustainability: To ensure operational longevity beyond academic prototyping, FlowJeep is architected "
        "around a cooperative co-ownership model with the Malinta-Valenzuela-Novaliches Transport Service Cooperative (MAVANODA). Rather "
        "than operating as an isolated, short-lived academic experiment, long-term operational viability is anchored on four institutional "
        "and technical pillars:\n"
        "a. Cooperative Fleet Maintenance Pool: MAVANODA will establish a modest cooperative maintenance fund funded by a tiny daily "
        "deduction (PHP 2.00 to PHP 3.00 per vehicle per day) from participating drivers' fuel savings. This collective pool covers emergency "
        "component replacements (e.g., replacement fuses, IR sensors, or wiring harnesses) without placing an upfront burden on individual drivers.\n"
        "b. Readily Available Off-the-Shelf Modular Spares: Every physical component in the BOM (Table 1) was deliberately selected from "
        "standard electronic catalog parts available locally in Manila (e.g., MakerLab Electronics, e-Gizmo, Shopee, Lazada) rather than "
        "proprietary custom ASICs. A cooperative mechanic trained during deployment can swap out a damaged IR sensor (PHP 120.00), buck "
        "regulator (PHP 75.00), or TVS diode (PHP 71.17) in under 15 minutes using a simple screwdriver, ensuring zero reliance on external specialized technical support.\n"
        "c. Telco Bulk Data Agreement: Rather than drivers managing individual SIM card top-ups, MAVANODA can leverage corporate IoT "
        "machine-to-machine (M2M) pooled data SIM packages from major Philippine telecommunication providers (Globe Telecom / Smart Communications), "
        "reducing monthly data connectivity expenses to under PHP 50.00 per vehicle while guaranteeing uninterrupted service.\n"
        "d. Open-Source Ecosystem and Academic Handover: All software codebases (C++ firmware, Python Flask vision backend, and React/Capacitor "
        "client frontend) are documented and released under permissive open-source licensing. Maintenance manuals and troubleshooting "
        "flowcharts will be transferred to MAVANODA officers and future PUP Computer Engineering capstone cohorts for ongoing feature expansion."
    )
    style_paragraph(doc.paragraphs[525])
    print("  [P523-P525] Updated Multiple Constraints & 4-Pillar Sustainability Mechanism (faithful to BOM).")

    # =========================================================================
    # STEP 2: REPLACE TABLE 0 WITH COMPLETE 39-ROW BOM FROM CHAPTER 3 REVISED
    # =========================================================================
    print("Building complete production 7-column Bill of Materials (BOM) Table 1...")
    t0 = doc.tables[0]
    new_t0 = doc.add_table(rows=0, cols=7)
    new_t0.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(new_t0)

    t1_headers = [("# / Ref", "Category", "Description / Technical Specifications", "Qty", "Unit (PHP)", "Alloc. (PHP)", "Application in FlowJeep Architecture")]
    
    t1_section1 = [
        ("U1", "Module", "ESP32-CAM w/ OV3660 Camera Sensor (Xtensa LX6 240MHz, 520KB SRAM, 8MB PSRAM)", "1", "499.00", "499.00", "Central edge processing unit; handles interrupt FSM, camera JPEG capture, NMEA parsing, and LTE AT command telemetry."),
        ("U2", "Module", "Luat Air780E LTE Cat-1 Cellular Breakout Module (B1/B3/B5/B8, TCP/IP-MQTT, UART2 @ 115200 bps)", "1", "350.00", "350.00", "Wired cellular uplink; transmits telemetry packets and door transit events to Firebase RTDB over hardware serial."),
        ("U4", "Module", "GY-NEO6MV2 GPS Satellite Receiver Module (u-blox 50-ch GNSS, 1-5Hz, UART1 @ 9600 bps)", "1", "275.00", "275.00", "Geospatial positioning; streams latitude, longitude, speed, and heading NMEA sentences for vehicle tracking and ETA calculation."),
        ("BUCK", "Module", "XL4015 DC-DC Step-Down Buck Converter (8-36V input, 5V/5A continuous output, switching regulator)", "1", "75.00", "75.00", "Power regulation; steps erratic 12V-14.4V automotive line down to regulated 5.0V system rail at high electrical efficiency (>90%)."),
        ("D1", "Protection", "1.5KE27CA Bidirectional TVS Diode (DO-201AD package, 27V breakdown, 1500W peak pulse)", "1", "71.17", "71.17", "Transient surge suppression; clamps high-voltage alternator load dumps and inductive spikes to safeguard digital logic."),
        ("D2", "Protection", "1N5408 Rectifier Diode (DO-201AD package, 3A continuous, 1000V PRV)", "1", "54.00", "54.00", "Reverse polarity protection; blocks negative reverse voltages from accidental inverted battery lead connections."),
        ("C1", "Capacitor", "470 uF >=50V Low-ESR Radial Electrolytic Capacitor", "1", "40.00", "40.00", "Input filtering; absorbs vehicle alternator ripple voltage and protects the buck regulator input stage."),
        ("C2", "Capacitor", "1000 uF 10V/16V Low-ESR Radial Electrolytic Capacitor", "1", "20.00", "20.00", "Output decoupling; smooths 5V rail against high-current 2A transmit burst transients from the Air780E modem and camera burst capture."),
        ("C3", "Capacitor", "100 nF (0.1 uF) 50V Multilayer Ceramic Capacitor (MLCC)", "1", "5.00", "5.00", "High-frequency noise decoupling; shunts parasitic RF noise adjacent to the ESP32 VDD pins."),
        ("R1, R2", "Resistor", "1 kOhm, 1/4W, 5% Axial Carbon Film Through-Hole Resistors (Pack of 100)", "2", "0.50", "1.00", "Current-limiting resistors for indicator LEDs; prevents overcurrent draw from MCU GPIO ports."),
        ("R3, R4", "Resistor", "10 kOhm, 1/4W, 5% Axial Carbon Film Through-Hole Resistors (Pack of 100)", "2", "0.50", "1.00", "Pull-up resistors for tactile switch and active-low IR open-collector lines to ensure defined logic states."),
        ("BATT, FUSE, SW1", "Connector", "2-Pin Screw Terminal Block 5.00mm Pitch 15A (Pack of 10)", "3", "9.90", "29.70", "Modular automotive power wiring interconnect; facilitates robust screw-clamping of 18 AWG power leads."),
        ("IR1, IR2", "Connector", "3-Pin Screw Terminal Block 5.08mm Pitch (Pack of 10)", "2", "10.00", "20.00", "Modular sensor harness interconnect; clamps 5V, GND, and signal lines from the doorway active infrared beams."),
        ("LED1, 2, SW2", "Connector", "1x2 Male Header (2.54mm pitch) (Pack of 10)", "3", "2.00", "6.00", "Chassis-to-PCB pin headers for status indicators and diagnostic BOOT push button."),
        ("FTDI", "Connector", "1x3 Male Header (2.54mm pitch) (Pack of 10)", "1", "3.00", "3.00", "UART programming header for flashing firmware and debugging serial communication via FTDI module.")
    ]

    t1_section2 = [
        ("IR Sensors", "Sensor", "E18-D80NK Adjustable Active Infrared Photoelectric Sensors (Dual Beam Pair)", "2", "120.00", "240.00", "Passenger doorway transit detection; calibrated at 80cm range to detect directional boarding and alighting transitions."),
        ("EXT_FUSE", "Protection", "3A Fast-Acting Automotive Blade Fuse (Standard ATO/ATC) (Pack of 10)", "1", "4.10", "4.10", "Overcurrent circuit protection; isolates unit within milliseconds of catastrophic downstream short circuits."),
        ("EXT_FUSE_HLD", "Hardware", "IP67 Waterproof Inline Fuse Holder 16 AWG Stranded Wire", "1", "37.00", "37.00", "Environmental fuse housing; mounted adjacent to vehicle battery tap point to isolate electrical hazards."),
        ("EXT_SW1", "Switch", "12V DC Latching Heavy-Duty Rocker Switch (SW1)", "1", "25.00", "25.00", "Main manual power disconnect; enables driver to de-energize the counting unit during extended layovers."),
        ("EXT_SW2", "Switch", "12mm Momentary Tactile Push Button (SW2)", "1", "30.00", "30.00", "Hardware diagnostic control; triggers manual calibration mode or manual override reset in field service."),
        ("EXT_LED1, 2", "LED", "5mm High-Efficiency Indicator LEDs (Green & Amber) (Pack of 10)", "2", "2.00", "4.00", "Visual status feedback; indicates power status, GPS satellite lock, and active LTE cellular connection."),
        ("EXT_BATT", "Power", "12V Auxiliary / Vehicle Battery Unit (Standalone / Prototype Testing)", "1", "1000.00", "1000.00", "Primary DC supply for testing; vehicle installation directly taps existing 12V jeepney battery eliminating this cost."),
        ("PROGRAMMER", "Tool", "FTDI USB-to-TTL Adapter (3.3V Logic Level)", "1", "150.00", "150.00", "Benchtop firmware provisioning tool; enables flashing C++ firmware to ESP32-CAM via USB without native micro-USB."),
        ("EXT_SIM", "Telecom", "Nano SIM Card (IoT / Data-Enabled)", "1", "40.00", "40.00", "Cellular subscription access; provides local telco connectivity for Air780E module over nationwide 4G network.")
    ]

    t1_section3 = [
        ("ANT_PIGTAIL", "Cable", "U.FL (IPEX) to SMA Female Bulkhead Coaxial Pigtail (Pack of 3)", "2", "38.33", "76.67", "RF low-loss interconnect; routes RF signals from internal module sockets to exterior bulkhead connectors."),
        ("ANT_LTE", "Antenna", "4G LTE Omnidirectional Whip Antenna (SMA Male, 5 dBi)", "1", "150.00", "150.00", "Cellular transceiver antenna; mounted externally to ensure link budget along urban transit corridors."),
        ("ANT_GPS", "Antenna", "GPS Active Patch Antenna w/ Magnetic Base (SMA Male, 28 dBi LNA)", "1", "150.00", "150.00", "Satellite reception; provides active signal amplification for fast Time-to-First-Fix (TTFF) in urban street canyons."),
        ("CAM_EXT", "Cable", "FPC Extension Board + 24-Pin Flexible Flat Cable (FFC Type A)", "1", "150.00", "150.00", "Optical sensor extension; routes OV3660 camera ribbon from PCB to doorway ceiling aperture."),
        ("ENCLOSURE", "Hardware", "Custom 3D-Printed Weatherproof Housing (PETG/ABS Filament)", "1", "300.00", "300.00", "Protective chassis; shields core electronics from diesel particulate, humidity, vibration, and unauthorized tampering."),
        ("WIRE_PWR", "Wire", "18 AWG Stranded Automotive Copper Wire (Red/Black, 2 meters)", "1", "100.00", "100.00", "Automotive power delivery; links vehicle battery, inline fuse holder, and power regulation sub-circuit."),
        ("WIRE_SIG", "Wire", "22 AWG Stranded Copper Signal Wire / DuPont Ribbon Harness", "1", "150.00", "150.00", "Digital signal delivery; carries UART serial, GPIO triggers, and sensor signals between enclosure and peripherals.")
    ]

    hdr_row = new_t0.add_row()
    for i, title in enumerate(t1_headers[0]):
        c = hdr_row.cells[i]
        c.text = title
        set_cell_background(c, "1F2937")
        set_cell_margins(c, top=80, bottom=80, left=80, right=80)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

    def add_bom_sec_hdr(tbl, title):
        row = tbl.add_row()
        a = row.cells[0]
        b = row.cells[6]
        a.merge(b)
        a.text = title
        set_cell_background(a, "E5E7EB")
        set_cell_margins(a, top=70, bottom=70, left=100, right=100)
        p = a.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.bold = True
            r.font.size = Pt(9.0)
            r.font.name = 'Times New Roman'
            r.font.color.rgb = RGBColor(17, 24, 39)

    def add_bom_rows(tbl, data):
        for r_idx, row_data in enumerate(data):
            row = tbl.add_row()
            for c_idx, val in enumerate(row_data):
                cell = row.cells[c_idx]
                cell.text = str(val)
                set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
                p = cell.paragraphs[0]
                p.paragraph_format.line_spacing = 1.05
                if c_idx in [0, 3]:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif c_idx in [4, 5]:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(8.0)
                    if c_idx == 0:
                        r.font.bold = True
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9FAFB")

    def add_bom_subtotal(tbl, title, alloc_sub, pack_sub):
        row = tbl.add_row()
        a = row.cells[0]
        b = row.cells[4]
        a.merge(b)
        a.text = title
        set_cell_background(a, "F3F4F6")
        set_cell_margins(a, top=60, bottom=60, left=80, right=80)
        p_a = a.paragraphs[0]
        p_a.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for r in p_a.runs:
            r.font.bold = True
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

        c_alloc = row.cells[5]
        c_alloc.text = f"{alloc_sub:,.2f}"
        set_cell_background(c_alloc, "F3F4F6")
        set_cell_margins(c_alloc, top=60, bottom=60, left=70, right=70)
        p_al = c_alloc.paragraphs[0]
        p_al.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for r in p_al.runs:
            r.font.bold = True
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

        c_note = row.cells[6]
        c_note.text = f"Pack Subtotal: PHP {pack_sub:,.2f}"
        set_cell_background(c_note, "F3F4F6")
        set_cell_margins(c_note, top=60, bottom=60, left=70, right=70)
        p_n = c_note.paragraphs[0]
        p_n.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p_n.runs:
            r.font.italic = True
            r.font.size = Pt(8.0)
            r.font.name = 'Times New Roman'

    add_bom_sec_hdr(new_t0, "Section 1: PCB-Mounted Electronics & Passive Components")
    add_bom_rows(new_t0, t1_section1)
    add_bom_subtotal(new_t0, "Subtotal (PCB-Mounted Components):", 1449.87, 1738.17)

    add_bom_sec_hdr(new_t0, "Section 2: External Sensors, Switches, Protection & Power")
    add_bom_rows(new_t0, t1_section2)
    add_bom_subtotal(new_t0, "Subtotal (External Peripherals & Power):", 1530.10, 1583.00)

    add_bom_sec_hdr(new_t0, "Section 3: Antennas, Cabling, Harnessing & Enclosure")
    add_bom_rows(new_t0, t1_section3)
    add_bom_subtotal(new_t0, "Subtotal (Antennas, Cabling & Enclosure):", 1076.67, 1075.00)

    # Grand Total Row
    row_gt = new_t0.add_row()
    c_label = row_gt.cells[0]
    c_label.merge(row_gt.cells[4])
    c_label.text = "TOTAL PROTOTYPE ALLOCATED HARDWARE COST (PHP):"
    set_cell_background(c_label, "1E3A8A")
    set_cell_margins(c_label, top=80, bottom=80, left=80, right=80)
    p_gt = c_label.paragraphs[0]
    p_gt.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in p_gt.runs:
        r.font.bold = True
        r.font.size = Pt(9.0)
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.name = 'Times New Roman'

    c_sum = row_gt.cells[5]
    c_sum.text = "PHP 4,056.64"
    set_cell_background(c_sum, "1E3A8A")
    set_cell_margins(c_sum, top=80, bottom=80, left=70, right=70)
    p_sum = c_sum.paragraphs[0]
    p_sum.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in p_sum.runs:
        r.font.bold = True
        r.font.size = Pt(9.0)
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.name = 'Times New Roman'

    c_rem = row_gt.cells[6]
    c_rem.text = "Purchasing Budget: PHP 4,396.17 (Tapped 12V: PHP 3,056.64)"
    set_cell_background(c_rem, "1E3A8A")
    set_cell_margins(c_rem, top=80, bottom=80, left=70, right=70)
    p_rem = c_rem.paragraphs[0]
    p_rem.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p_rem.runs:
        r.font.italic = True
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.name = 'Times New Roman'

    t0._tbl.addprevious(new_t0._tbl)
    t0._tbl.getparent().remove(t0._tbl)
    print("  Table 0 replaced with full production BOM table successfully!")

    # =========================================================================
    # STEP 3: REPLACE TABLE 1 (SOFTWARE COMPONENTS TABLE 2 - NO BLYNK)
    # =========================================================================
    print("Building updated 3-column Software Components Table 2 (without Blynk)...")
    t1 = doc.tables[1]
    new_t1 = doc.add_table(rows=0, cols=3)
    new_t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(new_t1)

    t2_headers = [("Component", "Type", "Function in FlowJeep")]
    t2_data = [
        ("YOLOv8n (Ultralytics)", "Computer Vision Object Detector", "Processes JPEG doorway frames received by the Flask backend (/api/cv/verify-doorway) upon an IR trigger event. Detects and counts all passenger bounding boxes (COCO Class 0) within the doorway zone in a single feed-forward pass. The nano (n) model variant provides low inference latency (<150 ms) suitable for real-time counting."),
        ("IR-Directional Vision Counting Fusion Logic", "Sensor-Vision Fusion Pipeline", "Combines the dual IR sensors' sequential trigger direction with the YOLOv8n camera person count. The IR trigger sequence (IR1 -> IR2 vs. IR2 -> IR1) decides whether the event is an Entry or an Exit, while YOLOv8n counts the exact number of bodies crossing simultaneously, overcoming optical beam occlusion and undercounting."),
        ("Random Forest Regressor (scikit-learn)", "Machine Learning Regression Model", "Ensemble of 100 regression trees (max_depth=12, min_samples_split=4) predicting passenger load percentage (0–100%) on the Malinta–Novaliches corridor. Trained on an 11-dimensional feature vector combining cyclical temporal features, live OpenWeatherMap weather inputs, and historical moving-average ridership."),
        ("Python / Flask REST Backend Server", "Inference & Routing API Service", "Hosts the YOLOv8n doorway vision counting pipeline, the Random Forest prediction endpoint (/api/ml/predict-load), the OSRM corridor snapping and ETA service (/api/routing/snap-eta), and the unified telemetry ingestion pipeline on port 5000."),
        ("Firebase Realtime Database (RTDB)", "Cloud NoSQL Real-Time Database", "Cloud database in region asia-southeast1 serving as the central synchronization layer. Maintains persistent WebSocket connections with connected client devices to distribute vehicle telemetry, capacity gauges, and commuter demand markers in real time."),
        ("Cloud Relay Bridge Daemon (firebase_mqtt_bridge.py)", "Message Protocol Bridge", "Python background service that subscribes to edge MQTT broker channels (paratransit/flowjeep/+/telemetry, doorway_event, camera_frame) and performs atomic, sub-100ms updates to Firebase Realtime Database nodes via the Firebase Admin SDK."),
        ("MQTT over TLS Protocol", "Constrained IoT Messaging Protocol", "Standardized publish-subscribe protocol (port 8883) used for device-to-cloud cellular communication over the Luat Air780E modem. Delivers lightweight, low-overhead binary/JSON payloads and image frames over spotty 4G LTE connections, minimizing telco bandwidth consumption."),
        ("Capacitor Native Runtime Wrapper", "Mobile Packaging Framework", "Wraps and packages the modern React 19 web application into an installable native Android mobile application package (.apk). Provides native hardware bridge access (device geolocation, background network execution) for commuter Android devices."),
        ("React 19 & Vite 8 Application Framework", "Commuter & Development Web Frontend", "Provides the component-based user interface for commuters and operators. Built with TypeScript and Tailwind CSS 4, serving as the live interactive web client for iOS mobile devices, system development, and real-time corridor monitoring."),
        ("Leaflet 1.9 & RBush 2D R-Tree Engine", "GIS Mapping & Spatial Indexing", "Renders interactive map surfaces using OpenStreetMap and CartoDB raster tiles. Incorporates client-side RBush 2D R-Tree spatial indexing to perform sub-millisecond point-to-segment orthogonal snapping of commuter destination pins onto corridor vector polylines."),
        ("Open Source Routing Machine (OSRM) API", "Geospatial Routing Engine", "Computes road-aligned driving route geometry and distance/time metrics between vehicle GPS coordinates and snapped roadside stopping points, incorporating corridor congestion and dwell time multipliers for dynamic ETA computation."),
        ("OpenWeatherMap API", "Meteorological Data Provider", "Provides live temperature (°C), relative humidity (%), and precipitation weather condition codes for the Malinta–Novaliches corridor via HTTP GET, supplying live dynamic inputs to the Random Forest load prediction pipeline.")
    ]

    hdr_r = new_t1.add_row()
    for i, title in enumerate(t2_headers[0]):
        c = hdr_r.cells[i]
        c.text = title
        set_cell_background(c, "1F2937")
        set_cell_margins(c, top=80, bottom=80, left=80, right=80)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

    for r_idx, (comp, c_type, fn) in enumerate(t2_data):
        row = new_t1.add_row()
        for c_idx, val in enumerate([comp, c_type, fn]):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(8.0)
                if c_idx == 0:
                    r.font.bold = True
            if r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")

    t1._tbl.addprevious(new_t1._tbl)
    t1._tbl.getparent().remove(t1._tbl)
    print("  Table 1 replaced with new Software Components table successfully!")

    # =========================================================================
    # STEP 4: INSERT TABLE 1.1 (FULL 5-COLUMN SENSOR FUSION FAILURE MATRIX)
    # =========================================================================
    print("Inserting Table 1.1 (Sensor Failure Mitigation Matrix)...")
    p444 = doc.paragraphs[444]
    p_t11 = p444.insert_paragraph_before("Table 1.1: Dual-Stage Sensor Fusion Failure Mitigation Matrix")
    style_paragraph(p_t11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    t11 = doc.add_table(rows=0, cols=5)
    t11.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t11)

    t11_headers = [("Sensor Modality", "Vulnerability / Failure Mode", "Operational Impact", "Hardware & Firmware Mitigation Strategy", "Residual Risk & Redundancy")]
    t11_data = [
        ("Active IR Beam (E18-D80NK)", "Ambient Sunlight & Glare Saturation", "Intense daylight entering the open rear doorway can saturate the phototransistor, causing false triggers or missed beam breaks.", "Recessed optical lens shrouds 3D-printed into the door enclosure provide optical shielding; modulated 38 kHz carrier frequency rejection; detection range calibrated strictly to doorway width (80 cm).", "Camera verification step confirms whether physical body crossed doorway when beam trip occurs."),
        ("Active IR Beam (E18-D80NK)", "Luggage, Bags, and Inanimate Obstacles", "Bulky backpacks, market goods, or umbrellas swung through the beam trigger count increments without actual passenger ingress.", "Temporal gating enforces a minimum transit interruption duration (50 ms to 150 ms) to filter momentary bag swings; directional dual-beam sequence validation (IR1->IR2 vs. IR2->IR1).", "Camera image capture triggers upon IR sequence completion; YOLOv8n verifies presence of 'person' class bounding boxes."),
        ("Active IR Beam (E18-D80NK)", "Simultaneous / Tailgating Boarding", "Two commuters stepping through the doorway in rapid succession can trigger only a single beam interruption.", "Microcontroller hardware interrupt service routine (ISR) samples beam state at 100 Hz with state-machine transition tracking for partial beam clearing.", "YOLOv8n object detection detects multiple simultaneous heads/torso bounding boxes within the single captured frame."),
        ("Camera Sensor (OV3660)", "Low Cabin Illumination at Night", "Dim incandescent or fading LED interior lighting in traditional jeepneys causes severe underexposure and noisy frames.", "OV3660 automatic exposure control (AEC) and automatic gain control (AGC) configured for low-light sensitivity; doorway mounting captures ambient street lighting; firmware triggers cabin white LED assist strobe if lux < 10.", "If image classification confidence falls below 0.50 due to darkness, system falls back to verified IR beam directional tally."),
        ("Camera Sensor (OV3660)", "Severe Mechanical Vibration & Motion Blur", "Jeepney diesel engine idling and rough road surfaces along MacArthur Highway introduce high-frequency mechanical vibration.", "High shutter speed setting on OV3660; mechanical vibration dampening grommets on enclosure mounting bracket; server-side YOLOv8n trained on motion-blurred transit datasets.", "Dual-stage validation: IR beam provides unambiguous temporal boundary; camera provides spatial verification."),
        ("Camera Sensor (OV3660)", "Lens Occlusion & Physical Tampering", "Passengers leaning against doorway partition or accidental splashing of mud/diesel soot blocks camera view.", "Flush ceiling-mounted recessed aperture above doorway header; wide-angle 120-degree field of view captures entrance from above; daily optical inspection protocol by MAVANODA dispatcher.", "System watchdog monitors continuous camera frame capture; if camera module fails to return valid JPEG buffer, edge MCU seamlessly falls back to autonomous IR-only counting.")
    ]

    hdr11 = t11.add_row()
    for i, h_text in enumerate(t11_headers[0]):
        c = hdr11.cells[i]
        c.text = h_text
        set_cell_background(c, "1F2937")
        set_cell_margins(c, top=80, bottom=80, left=70, right=70)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

    for r_idx, (mod, vuln, imp, mit, red) in enumerate(t11_data):
        row = t11.add_row()
        for c_idx, val in enumerate([mod, vuln, imp, mit, red]):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(8.0)
                if c_idx in [0, 1]:
                    r.font.bold = True
            if r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")

    p444._p.addprevious(t11._tbl)
    print("  Table 1.1 successfully created and inserted!")

    # =========================================================================
    # STEP 5: INSERT TABLE 9 (COST-BENEFIT ANALYSIS MATCHING BOM)
    # =========================================================================
    print("Inserting Table 9 (Cost-Benefit Analysis)...")
    p525 = doc.paragraphs[525]

    t9 = doc.add_table(rows=0, cols=6)
    t9.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t9)

    t9_headers = [("Parameter / Cost Category", "Cost / Savings Item", "Unit Cost / Value (PHP)", "Frequency", "Monthly Impact (PHP)", "Financial Rationale & Operational Assumptions")]
    t9_data = [
        ("Capital Expenditure (CapEx)", "On-Board Edge Hardware Prototype (Vehicle-Tapped)", "3,056.64", "One-Time", "—", "Complete 31-item hardware unit tapping jeepney 12V DC power; excludes standalone test battery."),
        ("Capital Expenditure (CapEx)", "Installation, Harnessing & Calibration", "500.00", "One-Time", "—", "Non-destructive mechanical installation on ceiling header, sensor alignment, and initial route setup."),
        ("Total Initial Investment", "Total CapEx per Jeepney", "3,556.64", "One-Time", "—", "Fully amortized over operational vehicle lifetime (>3 years)."),
        ("Operational Expenditure (OpEx)", "Cellular SIM IoT Data Subscription", "65.00", "Monthly", "-65.00", "IoT telemetry payload (50-100 KB/day) on flexible local prepaid data package (approx. PHP 50-75/mo)."),
        ("Operational Expenditure (OpEx)", "Preventive Maintenance & Lens Cleaning", "50.00", "Monthly", "-50.00", "Periodic lens wipe, screw tightening, and wire harness visual inspection by cooperative mechanic."),
        ("Total Recurring Costs", "Total OpEx per Jeepney", "115.00", "Monthly", "-115.00", "Negligible recurring operating burden representing <0.5% of gross monthly earnings."),
        ("Tangible Economic Benefit", "Cruising Fuel Reduction ('Patok' Avoidance)", "175.00 / day", "Daily (26 days/mo)", "+4,550.00", "Eliminates empty cruising along MacArthur Hwy seeking passengers; saves 2.7L diesel/day @ PHP 65.00/L."),
        ("Tangible Economic Benefit", "Terminal Dispatch & Barker Fee Reduction", "50.00 / day", "Daily (26 days/mo)", "+1,300.00", "Direct commuter waiting signals reduce reliance on informal terminal barkers who charge PHP 5-10 per dispatch."),
        ("Tangible Economic Benefit", "Increased Seat Turnover & Reduced Deadheading", "40.00 / day", "Daily (26 days/mo)", "+1,040.00", "Optimal capacity transparency allows passengers along intermediate stops to board quickly, increasing daily fares."),
        ("Gross Monthly Benefits", "Total Economic Gains Generated", "265.00 / day", "Monthly", "+6,890.00", "Direct gross operational savings and incremental fare revenues realized by operator/driver."),
        ("Net Monthly Economic Gain", "Net Financial Benefit (Benefits - OpEx)", "260.58 / day", "Monthly", "+6,775.00", "Net cash increase in driver/operator take-home earnings every month."),
        ("Financial Return Metric", "Payback Period (CapEx / Net Daily Benefit)", "—", "Amortization", "13.6 Days", "Initial hardware investment of PHP 3,556.64 is completely recovered within 14 operational days.")
    ]

    hdr9 = t9.add_row()
    for i, h_text in enumerate(t9_headers[0]):
        c = hdr9.cells[i]
        c.text = h_text
        set_cell_background(c, "1F2937")
        set_cell_margins(c, top=80, bottom=80, left=70, right=70)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8.5)
            r.font.name = 'Times New Roman'

    for r_idx, (p_cat, c_item, u_cost, freq, m_cost, a_cost) in enumerate(t9_data):
        row = t9.add_row()
        for c_idx, val in enumerate([p_cat, c_item, u_cost, freq, m_cost, a_cost]):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            if c_idx in [2, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx == 3:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT

            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(8.0)
                if c_idx in [0, 1] and ("Total" in p_cat or "Payback" in p_cat or "Net" in p_cat):
                    r.font.bold = True
            if "Payback" in p_cat or "Total" in p_cat or "Net" in p_cat:
                set_cell_background(cell, "EFF6FF")
            elif r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")

    p525._p.addprevious(t9._tbl)
    print("  Table 9 (CBA) successfully inserted!")

    # =========================================================================
    # STEP 6: VERIFICATION SWEEP ACROSS CHAPTER 3
    # =========================================================================
    print("Performing thorough verification sweep across Chapter 3...")
    blynk_found = 0
    flutter_found = 0
    sim7600_found = 0

    for i in range(370, 540):
        t = doc.paragraphs[i].text
        if "Blynk" in t:
            blynk_found += 1
            print(f"  ERROR: Blynk still found in P{i}: {t[:60]}")
        if "Flutter" in t:
            flutter_found += 1
            print(f"  ERROR: Flutter still found in P{i}: {t[:60]}")
        if "SIM7600" in t:
            sim7600_found += 1
            print(f"  ERROR: SIM7600 still found in P{i}: {t[:60]}")

    print(f"Chapter 3 Sweep Result: Blynk={blynk_found}, Flutter={flutter_found}, SIM7600={sim7600_found}")
    assert blynk_found == 0, f"Found {blynk_found} Blynk occurrences in Chapter 3!"
    assert flutter_found == 0, f"Found {flutter_found} Flutter occurrences in Chapter 3!"
    assert sim7600_found == 0, f"Found {sim7600_found} SIM7600 occurrences in Chapter 3!"

    saved_path = DOC_PATH
    try:
        print(f"Attempting to save merged document to: {DOC_PATH}")
        doc.save(DOC_PATH)
        print("SUCCESS: Chapter 3 successfully merged and aligned with official BOM in Final Manuscript - 3101.docx!")
    except PermissionError:
        alt_path = os.path.join("paper", "manuscripts", "Final Manuscript - 3101_updated.docx")
        print(f"NOTICE: {DOC_PATH} is currently open in Microsoft Word.")
        print(f"Saving merged document to alternate path: {alt_path}")
        doc.save(alt_path)
        saved_path = alt_path
        print("SUCCESS: Chapter 3 merged successfully in Final Manuscript - 3101_updated.docx!")

    return saved_path

if __name__ == "__main__":
    main()
