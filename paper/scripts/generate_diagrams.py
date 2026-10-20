# -*- coding: utf-8 -*-
"""
Generates high-resolution diagrams for FlowJeep Chapter 3:
- Figure 2: Process Flowchart of the System
- Figure 3: Block Diagram of the Design Project
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Arrow

def create_figure_2():
    fig, ax = plt.subplots(figsize=(12, 16), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Color palette
    c_phase = '#701C1C'      # PUP Maroon
    c_box = '#F5F5F7'        # Soft grey
    c_sprint = '#EBF3FA'     # Soft blue
    c_eval = '#FFF8E7'       # Soft amber
    c_border = '#333333'
    c_accent = '#1E3A8A'     # Navy

    def draw_box(x, y, w, h, text, title="", bg='#FFFFFF', border=c_border, lw=1.2, radius=1.5):
        box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.5,rounding_size={radius}",
                             facecolor=bg, edgecolor=border, linewidth=lw)
        ax.add_patch(box)
        if title:
            ax.text(x + w/2, y + h - 1.2, title, ha='center', va='top', fontsize=9, fontweight='bold', color=c_phase)
            ax.text(x + w/2, y + (h - 1.5)/2, text, ha='center', va='center', fontsize=8, color='#222222', multialignment='center')
        else:
            ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=8, color='#222222', multialignment='center')

    def draw_arrow(x1, y1, x2, y2, label=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(facecolor=c_border, edgecolor=c_border, arrowstyle='->', lw=1.2))
        if label:
            ax.text((x1+x2)/2 + 1, (y1+y2)/2, label, fontsize=7.5, color='#B91C1C', fontweight='bold')

    # Start Node
    draw_box(40, 96, 20, 3, "START", bg='#222222', border='#000000', radius=1.5)
    ax.texts[-1].set_color('#FFFFFF')
    ax.texts[-1].set_fontweight('bold')

    draw_arrow(50, 96, 50, 92.5)

    # Preparatory Phases (Left Column / Main Stream)
    draw_box(30, 89, 40, 3.5, "Document waiting times, overcrowding & baseline practices", "Phase 1: Field Observation (Malinta–Novaliches)", bg=c_box)
    draw_arrow(50, 89, 50, 85.5)

    draw_box(30, 82, 40, 3.5, "Survey paratransit IoT, sensor fusion, ML & cellular architectures", "Phase 2: Literature Review", bg=c_box)
    draw_arrow(50, 82, 50, 78.5)

    draw_box(30, 75, 40, 3.5, "Translate operational needs into ISO/IEC 25010 & system specs", "Phase 3: Requirement Analysis", bg=c_box)
    draw_arrow(50, 75, 50, 71.5)

    draw_box(30, 68, 40, 3.5, "Assemble edge unit (Air780E, ESP32, NEO-6M, IRs, OV3660, XL4015)", "Phase 4: Hardware & Cloud Assembly", bg=c_box)
    draw_arrow(50, 68, 50, 64.5)

    # Agile Sprint Development Container
    outer_sprint = FancyBboxPatch((8, 35.5), 84, 28, boxstyle="round,pad=0.8,rounding_size=2",
                                  facecolor='#F8FAFC', edgecolor=c_accent, linewidth=1.5, linestyle='--')
    ax.add_patch(outer_sprint)
    ax.text(50, 62.5, "Phase 4.1: Agile Iterative Sprint Development Block", ha='center', va='top', fontsize=9.5, fontweight='bold', color=c_accent)

    # Sprints in 2 columns of 3
    # Column 1 (Sprints 1, 2, 3)
    draw_box(11, 53, 37, 7, "NEO-6M GPS -> ESP32 -> Luat Air780E LTE\nMQTT (Port 8883) -> Relay Bridge -> Firebase RTDB", "Sprint 1: GPS Cloud Pipeline", bg=c_sprint)
    draw_box(11, 44.5, 37, 7, "Dual E18-D80NK active IR sensors\nFalling-edge GPIO FSM: IR1->IR2 (In) / IR2->IR1 (Out)", "Sprint 2: IR Directional State Machine", bg=c_sprint)
    draw_box(11, 36.5, 37, 6.5, "OV3660 / OV2640 snapshot on IR trigger\nFlask YOLOv8n person count assigned by IR direction", "Sprint 3: IR-Directed Vision Counting", bg=c_sprint)

    # Arrows col 1
    draw_arrow(29.5, 53, 29.5, 51.5)
    draw_arrow(29.5, 44.5, 29.5, 43)

    # Column 2 (Sprints 4, 5, 6)
    draw_box(52, 53, 37, 7, "Scikit-Learn RandomForestRegressor (11 features)\nLive OpenWeatherMap API + Cyclical Time + Moving Avg", "Sprint 4: ML Passenger Load Prediction", bg=c_sprint)
    draw_box(52, 44.5, 37, 7, "OSRM road routing + Leaflet/RBush R-Tree snapping\nDynamic congestion-weighted arrival countdown", "Sprint 5: Geospatial Routing & ETA", bg=c_sprint)
    draw_box(52, 36.5, 37, 6.5, "React 19 + Vite packaged via Capacitor for Android\nResponsive Mobile Web for iOS + Blynk Fleet Radar", "Sprint 6: Commuter & Operator Apps", bg=c_sprint)

    # Arrows col 2
    draw_arrow(29.5, 36.5, 40, 33.5) # out of sprint block to decision gate
    draw_arrow(70.5, 53, 70.5, 51.5)
    draw_arrow(70.5, 44.5, 70.5, 43)

    # Decision Gate 1 (Sprint Acceptance Criteria)
    draw_box(34, 30, 32, 4.5, "Sprint Acceptance Criteria Met?\n(Latency <= 3s, IR >= 90%, Vision >= 85%, R2 >= 0.50, ETA <= 90s)", "", bg='#FEF3C7', border='#B45309')
    draw_arrow(50, 30, 50, 26.5, label="YES")
    # Loop back for NO
    ax.annotate('', xy=(8, 48), xytext=(34, 32),
                arrowprops=dict(facecolor='#DC2626', edgecolor='#DC2626', arrowstyle='->', lw=1.2, connectionstyle="angle,angleA=0,angleB=90,rad=3"))
    ax.text(20, 33, "NO (Refine)", fontsize=7.5, color='#DC2626', fontweight='bold')

    # Post-Sprint Stages
    draw_box(30, 23, 40, 3.5, "End-to-end telemetry, IR-vision count handshake & sync testing", "Phase 5: Full Integration Testing", bg=c_box)
    draw_arrow(50, 23, 50, 19.5)

    draw_box(30, 16, 40, 3.5, "Install vehicle units on 2 MAVANODA traditional jeepneys", "Phase 6: Field Deployment (Malinta–Novaliches)", bg=c_box)
    draw_arrow(50, 16, 50, 12.5)

    # Phase 7 & 8: System Evaluation & Statistical Analysis
    draw_box(6, 4, 42, 7.5, "10 field trial days (Peak & Off-Peak hours)\n• RQ 4.1: GPS Haversine vs. ground truth (13m ceiling)\n• RQ 4.2: IR-only vs. IR+Vision vs. Observer counts\n• RQ 4.3: ML load prediction accuracy (MAE, RMSE, R²)\n• RQ 4.4 & 4.5: Snapped ETA & 'I'm Waiting' markers\n• RQ 3 & H5: ISO/IEC 25010 & TAM commuter survey", "Phase 7: Field System Evaluation", bg=c_eval)

    draw_box(52, 4, 42, 7.5, "Empirical hypothesis validation at alpha = 0.05:\n• One-Sample t-test / Wilcoxon signed-rank (H1, H2, H3, H5)\n• Repeated Measures ANOVA / Friedman test (H4 Counting)\n• Pearson r / Spearman rho & F-test (H4 ML Load)\n• One-sample proportion z-test (RQ 4.5 Marker Display)", "Phase 8: Statistical Analysis", bg=c_eval)

    draw_arrow(48, 7.7, 52, 7.7)

    # ML Retraining Feedback Loop
    ax.annotate('', xy=(89, 56.5), xytext=(73, 11.5),
                arrowprops=dict(facecolor='#059669', edgecolor='#059669', arrowstyle='->', lw=1.2, connectionstyle="arc3,rad=-0.35"))
    ax.text(82, 25, "Feedback Retraining Loop\n(Accumulated Field Data)", fontsize=7.5, color='#059669', fontweight='bold', ha='center')

    # End Node
    draw_box(43, 0.5, 14, 2.5, "END", bg='#222222', border='#000000', radius=1.2)
    ax.texts[-1].set_color('#FFFFFF')
    ax.texts[-1].set_fontweight('bold')
    draw_arrow(73, 4, 57, 1.7)

    plt.tight_layout()
    plt.savefig("figure2_process_flowchart.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated figure2_process_flowchart.png")

def create_figure_3():
    fig, ax = plt.subplots(figsize=(15, 11), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Palette
    c_maroon = '#701C1C'
    c_blue = '#1E3A8A'
    c_green = '#047857'
    c_amber = '#B45309'
    c_card = '#F8FAFC'
    c_border = '#334155'

    def draw_container(x, y, w, h, title, color):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.5",
                           facecolor='#FFFFFF', edgecolor=color, linewidth=1.8)
        ax.add_patch(p)
        header = FancyBboxPatch((x, y + h - 5), w, 5, boxstyle="round,pad=0.2,rounding_size=1",
                                facecolor=color, edgecolor=color)
        ax.add_patch(header)
        ax.text(x + w/2, y + h - 2.5, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#FFFFFF')

    def draw_submodule(x, y, w, h, title, text, bg=c_card, border='#94A3B8'):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1",
                           facecolor=bg, edgecolor=border, linewidth=1.0)
        ax.add_patch(p)
        ax.text(x + w/2, y + h - 1.2, title, ha='center', va='top', fontsize=8, fontweight='bold', color='#1E293B')
        ax.text(x + w/2, y + (h - 1.5)/2, text, ha='center', va='center', fontsize=7, color='#475569', multialignment='center')

    def draw_wire(x1, y1, x2, y2, label="", color='#0F172A', style='-'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(facecolor=color, edgecolor=color, arrowstyle='->', lw=1.3, linestyle=style))
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 1, label, fontsize=7, color=color, fontweight='bold', ha='center')

    # 1. HARDWARE SENSING LAYER (Top Left)
    draw_container(3, 52, 28, 44, "1. HARDWARE SENSING LAYER", c_maroon)
    draw_submodule(5, 83, 24, 7, "u-blox NEO-6M GPS Module", "Continuous satellite trilateration\nOutputs NMEA 0183 ($GPRMC) sentences")
    draw_submodule(5, 73, 24, 8, "Dual E18-D80NK Active IR Sensors", "Mounted sequentially at doorway\nOuter (IR1) & Inner (IR2) ~20cm apart\nActive-LOW NPN beam-break interrupts")
    draw_submodule(5, 63, 24, 8, "OmniVision OV3660 / OV2640 Camera", "24-pin DVP parallel interface\nDoorway snapshot triggered by IR events\nOutputs compressed JPEG frames")
    draw_submodule(5, 53.5, 24, 8, "Automotive Power Conditioning", "12V Battery -> 3A Fuse -> Rocker Switch\nTVS 1.5KE27CA + 1N5408 Reverse Protection\nXL4015 (5A) Buck Regulator -> Regulated 5.0V")

    # 2. ON-BOARD PROCESSING LAYER (Middle Left)
    draw_container(35, 52, 28, 44, "2. ON-BOARD PROCESSING LAYER", c_maroon)
    draw_submodule(37, 83, 24, 7, "Central MCU: ESP32-CAM / S3", "Dual-core Xtensa 32-bit @ 240 MHz\n520 KB SRAM + 8 MB External PSRAM\nRuns real-time firmware event loop")
    draw_submodule(37, 72, 24, 9, "Directional Finite State Machine (FSM)", "Reads falling-edge interrupts:\n• IR1 -> IR2 = ENTRY (Boarding)\n• IR2 -> IR1 = EXIT (Alighting)\n1800ms timeout prevents stall miscounts")
    draw_submodule(37, 62, 24, 8, "Camera Capture & Buffer Controller", "Triggers instantaneous doorway frame\nBuffers JPEG image in 8MB PSRAM\nPackages direction flag with telemetry")
    draw_submodule(37, 53.5, 24, 7, "Modem AT Command Driver", "Manages serial UART2 communication\nConstructs MQTT over TLS payloads\nAutomated cellular reconnect handler")

    # Wires from Layer 1 to Layer 2
    draw_wire(29, 86.5, 37, 86.5, "UART1 (9600)")
    draw_wire(29, 77, 37, 77, "GPIO 4 & 5")
    draw_wire(29, 67, 37, 67, "DVP Bus")
    draw_wire(29, 57.5, 37, 57.5, "5.0V Rail")

    # 3. CONNECTIVITY LAYER (Middle Right)
    draw_container(67, 52, 30, 44, "3. CONNECTIVITY LAYER", c_blue)
    draw_submodule(69, 79, 26, 11, "Luat Air780E LTE Cat-1 Modem", "Multi-band 4G LTE (B1/B3/B5/B8)\nHardware UART2 @ 115200 baud\nTCP/IP stack with native SSL/TLS\nExternal SMA whip antenna\nLow-power cellular uplink")
    draw_submodule(69, 61, 26, 15, "Cellular MQTT Protocol (Port 8883)", "Authenticated publish-subscribe:\n• paratransit/flowjeep/{id}/telemetry (2.5s)\n• paratransit/flowjeep/{id}/doorway_event\n• paratransit/flowjeep/{id}/camera_frame\nLow telco bandwidth consumption")

    # Wires Layer 2 to Layer 3
    draw_wire(61, 84, 69, 84, "UART2 (115200)")
    draw_wire(61, 68, 69, 68, "MQTT Packets")

    # 4. CLOUD & DATABASE LAYER (Bottom Left to Center)
    draw_container(3, 4, 46, 43, "4. CLOUD & BROKER LAYER", c_green)
    draw_submodule(5, 30, 42, 11, "Secure MQTT Broker (Port 8883 TLS)", "mqtt.flowjeep.transport.gov.ph\nAuthenticates vehicle edge devices via secure tokens\nIngests continuous telemetry & snapshot events")
    draw_submodule(5, 17, 42, 11, "Cloud Relay Bridge Daemon (firebase_mqtt_bridge.py)", "High-throughput Python background daemon\nSubscribes to all active vehicle MQTT channels\nPerforms atomic, sub-100ms updates to Firebase RTDB")
    draw_submodule(5, 6, 42, 9, "Firebase Realtime Database (rtdb.asia-southeast1)", "Central NoSQL JSON tree (/vehicles/{id}, /waiting_commuters)\nPersistent full-duplex WebSockets for instant client fan-out")

    # Wires Layer 3 to Layer 4
    draw_wire(82, 52, 26, 41, "4G LTE Cellular Uplink (TLS)", color=c_blue)
    draw_wire(26, 30, 26, 28)
    draw_wire(26, 17, 26, 15)

    # 5. BACKEND INFERENCE & CLIENT APPLICATION LAYER (Bottom Right)
    draw_container(53, 4, 44, 43, "5. ANALYTICS & APPLICATION LAYER", c_amber)
    draw_submodule(55, 27, 40, 14, "Python / Flask AI Inference Server (Port 5000)", "• YOLOv8n Passenger Counter (/api/cv/verify-doorway):\n  Counts person bounding boxes in doorway snapshot;\n  IR trigger direction decides Entry (+P) vs. Exit (-P)\n• Random Forest ML Load Regressor (11 features):\n  Predicts corridor load % with live OpenWeatherMap API\n• OSRM Snapping & ETA Engine (/api/routing/snap-eta):\n  Snaps GPS coordinates onto vector route & computes ETA")

    draw_submodule(55, 15, 19, 10, "Capacitor Mobile App\n(React 19 + TypeScript)", "Packaged APK for Android;\nResponsive Web for iOS\n• Live Leaflet map & markers\n• 3-tier occupancy indicator\n• 'I'm Waiting' pickup signals", bg='#EFF6FF')
    draw_submodule(76, 15, 19, 10, "Blynk Operator Dashboard\n(blynk_operator_bridge.py)", "Fleet Manager Dashboard:\n• Virtual Pins V0-V9\n• Live GPS radar & speed\n• Passenger capacity gauge\n• LTE CSQ & battery voltage", bg='#ECFDF5')

    # Wires Layer 4 to Layer 5
    draw_wire(47, 10.5, 55, 10.5, "WebSockets Sync (RTDB)", color=c_green)
    draw_wire(47, 22, 55, 32, "REST Telemetry Ingest", color=c_green)
    draw_wire(75, 27, 75, 25, "Inference API")

    plt.tight_layout()
    plt.savefig("figure3_block_diagram.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated figure3_block_diagram.png")

if __name__ == "__main__":
    create_figure_2()
    create_figure_3()
