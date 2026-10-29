# -*- coding: utf-8 -*-
"""
Generate the Perfect FlowJeep Software Block Diagram.
Conforms strictly to PUP Engineering Design Project standards:
1. Complements the Hardware Block Diagram with a dedicated Software Architecture.
2. Structured across 4 distinct functional columns with zero line crossing:
   - COLUMN 1: On-Board Embedded Firmware (ESP32-CAM)
   - COLUMN 2: IoT Cloud Ingestion & Message Broker (HiveMQ & Bridge)
   - COLUMN 3: Central Datastore & Backend AI Services (Firebase RTDB + YOLOv8n / RF / OSRM)
   - COLUMN 4: Client Presentation & Operator Interfaces (React 19 Apps)
3. High-resolution 300 DPI publication quality with clean academic styling.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def generate_software_block_diagram(output_path):
    # Canvas dimensions: 18.0 x 10.2 inches, 300 DPI
    fig, ax = plt.subplots(figsize=(18.0, 10.2), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 10.2)
    ax.axis('off')

    # Styling Constants
    BOX_BORDER = '#1E293B'      # Dark slate border
    BOX_FILL = '#FFFFFF'        # Pure white fill
    TEXT_COLOR = '#0F172A'      # Deep charcoal text
    LINE_COLOR = '#1E293B'      # Dark slate for signal lines
    LINE_WIDTH = 1.8
    CORNER_RADIUS = 0.12

    # Category Tint Colors for Column Containers
    C1_BG, C1_BORDER = '#F8FAFC', '#94A3B8'   # Edge / Firmware (Slate)
    C2_BG, C2_BORDER = '#F0F9FF', '#38BDF8'   # Cloud Ingestion / Broker (Sky Blue)
    C3_BG, C3_BORDER = '#FAF5FF', '#A855F7'   # Central DB & AI Services (Purple)
    C4_BG, C4_BORDER = '#FFFBEB', '#F59E0B'   # Client Presentation Apps (Amber)

    # -------------------------------------------------------------------------
    # Helper: Draw Column Container
    # -------------------------------------------------------------------------
    def draw_container(x, y, w, h, title, bg_color, border_color):
        container = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.0,rounding_size=0.18",
            facecolor=bg_color,
            edgecolor=border_color,
            linewidth=1.5,
            linestyle='--',
            zorder=1
        )
        ax.add_patch(container)
        
        # Header banner inside container
        ax.text(x + w / 2.0, y + h - 0.30, title, ha='center', va='center',
                fontsize=11.0, fontweight='bold', color='#1E293B',
                family='DejaVu Sans', zorder=2)

    # -------------------------------------------------------------------------
    # Helper: Draw Software Module Box
    # -------------------------------------------------------------------------
    def draw_box(x, y, w, h, title, subtitle="", details=None, font_size=9.5, 
                 border_color=BOX_BORDER, fill_color=BOX_FILL):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.0,rounding_size={CORNER_RADIUS}",
            facecolor=fill_color,
            edgecolor=border_color,
            linewidth=LINE_WIDTH,
            zorder=3
        )
        ax.add_patch(box)

        cx = x + w / 2.0
        cy = y + h / 2.0

        if details:
            ax.text(cx, y + h - 0.26, title, ha='center', va='center',
                    fontsize=font_size + 0.5, fontweight='bold', color=TEXT_COLOR,
                    family='DejaVu Sans', zorder=4)
            if subtitle:
                ax.text(cx, y + h - 0.52, subtitle, ha='center', va='center',
                        fontsize=font_size - 1.0, fontweight='semibold', color='#334155',
                        family='DejaVu Sans', zorder=4)
            start_y = y + h - 0.82
            line_spacing = 0.23
            for i, line in enumerate(details):
                ax.text(cx, start_y - i * line_spacing, line, ha='center', va='center',
                        fontsize=font_size - 2.0, fontweight='normal', color='#475569',
                        family='DejaVu Sans', zorder=4)
        elif subtitle:
            ax.text(cx, cy + 0.18, title, ha='center', va='center',
                    fontsize=font_size + 0.5, fontweight='bold', color=TEXT_COLOR,
                    family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.18, subtitle, ha='center', va='center',
                    fontsize=font_size - 1.2, fontweight='medium', color='#334155',
                    family='DejaVu Sans', zorder=4)
        else:
            lines = title.split('\n')
            if len(lines) == 1:
                ax.text(cx, cy, lines[0], ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
            else:
                ax.text(cx, cy + 0.14, lines[0], ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.14, lines[1], ha='center', va='center',
                        fontsize=font_size - 1.2, fontweight='medium', color='#334155',
                        family='DejaVu Sans', zorder=4)

    # -------------------------------------------------------------------------
    # Helper: Draw Protocol Pill Label
    # -------------------------------------------------------------------------
    def draw_protocol_pill(cx, cy, text, bg='#FFFFFF', border='#64748B', font_size=7.5, text_color='#1E293B'):
        tw = len(text) * 0.082 + 0.22
        th = 0.28
        pill = patches.FancyBboxPatch(
            (cx - tw/2.0, cy - th/2.0), tw, th,
            boxstyle="round,pad=0.0,rounding_size=0.08",
            facecolor=bg, edgecolor=border, linewidth=0.9, zorder=5
        )
        ax.add_patch(pill)
        ax.text(cx, cy, text, ha='center', va='center',
                fontsize=font_size, fontweight='bold', color=text_color,
                family='DejaVu Sans', zorder=6)

    # =========================================================================
    # DIAGRAM TITLE (Academic Title Header)
    # =========================================================================
    ax.text(9.0, 9.80, "FLOWJEEP SOFTWARE & SYSTEM ARCHITECTURE BLOCK DIAGRAM", 
            ha='center', va='center', fontsize=15.0, fontweight='bold', color='#0F172A',
            family='DejaVu Sans')
    ax.text(9.0, 9.46, "End-to-End Edge Telemetry, Real-Time Cloud Ingestion, AI Load Forecasting, and Client Presentation Interfaces", 
            ha='center', va='center', fontsize=9.8, fontweight='medium', color='#475569',
            family='DejaVu Sans')

    # =========================================================================
    # COLUMN 1: ON-BOARD EMBEDDED EDGE FIRMWARE (ESP32-CAM)
    # X: 0.5 to 4.2
    # =========================================================================
    c1_x, c1_w = 0.5, 3.7
    c1_y, c1_h = 0.6, 8.5
    draw_container(c1_x, c1_y, c1_w, c1_h, "1. EMBEDDED EDGE FIRMWARE", C1_BG, C1_BORDER)

    b1_w = 3.25
    b1_x = c1_x + (c1_w - b1_w) / 2.0

    # Module 1.1: Sensor Acquisition & FSM
    m1_1_y, m1_1_h = 6.9, 1.7
    draw_box(b1_x, m1_1_y, b1_w, m1_1_h,
             "Sensor Acquisition & FSM",
             "Dual-Core FreeRTOS Tasks",
             details=[
                 "• Dual IR Beam FSM (GPIO 4/5 Interrupts)",
                 "• NMEA 0183 Parser (TinyGPS++ / UART1)",
                 "• Directional passenger boarding detection"
             ], font_size=9.5)

    # Module 1.2: Doorway Optical Capture
    m1_2_y, m1_2_h = 4.4, 1.7
    draw_box(b1_x, m1_2_y, b1_w, m1_2_h,
             "Doorway Optical Subsystem",
             "ESP32-CAM Hardware Driver",
             details=[
                 "• OV3660 8-Bit DVP DMA Frame Capture",
                 "• Dynamic JPEG compression (QVGA/VGA)",
                 "• Triggered snapshot burst buffer"
             ], font_size=9.5)

    # Module 1.3: Telemetry Publisher & Flash Cache
    m1_3_y, m1_3_h = 1.1, 2.5
    draw_box(b1_x, m1_3_y, b1_w, m1_3_h,
             "Cellular Telemetry & Cache",
             "Luat Air780E LTE Cat-1 Uplink",
             details=[
                 "• AT Command Engine (UART2 @ 115.2 kbps)",
                 "• MQTT over TLS Publisher (Port 8883)",
                 "• JSON payload formatting (3-sec interval)",
                 "• LittleFS flash offline ring buffer (5MB)",
                 "• Exponential backoff auto-reconnect"
             ], font_size=9.5)

    # Flow arrows inside Column 1
    ax.annotate('', xy=(b1_x + b1_w/2, m1_2_y + m1_2_h), xytext=(b1_x + b1_w/2, m1_1_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=13), zorder=4)
    ax.annotate('', xy=(b1_x + b1_w/2, m1_3_y + m1_3_h), xytext=(b1_x + b1_w/2, m1_2_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=13), zorder=4)
    ax.text(b1_x + b1_w/2 + 0.12, (m1_1_y + m1_2_y + m1_2_h)/2, "Transit Trigger", 
            ha='left', va='center', fontsize=7.2, color='#475569', family='DejaVu Sans')
    ax.text(b1_x + b1_w/2 + 0.12, (m1_2_y + m1_3_y + m1_3_h)/2, "Event Telemetry", 
            ha='left', va='center', fontsize=7.2, color='#475569', family='DejaVu Sans')

    # =========================================================================
    # COLUMN 2: IOT INGESTION & CLOUD MESSAGE BROKER
    # X: 4.7 to 8.4
    # =========================================================================
    c2_x, c2_w = 4.7, 3.7
    c2_y, c2_h = 0.6, 8.5
    draw_container(c2_x, c2_y, c2_w, c2_h, "2. CLOUD INGESTION & BROKER", C2_BG, C2_BORDER)

    b2_w = 3.25
    b2_x = c2_x + (c2_w - b2_w) / 2.0

    # Module 2.1: HiveMQ Cloud MQTT Broker
    m2_1_y, m2_1_h = 6.6, 2.0
    draw_box(b2_x, m2_1_y, b2_w, m2_1_h,
             "HiveMQ Cloud MQTT Broker",
             "Secure Transport (TLS Port 8883)",
             details=[
                 "• Topic: /flowjeep/telemetry/{id}",
                 "• Topic: /flowjeep/events/{id}",
                 "• Topic: /flowjeep/snapshots/{id}",
                 "• High-throughput QoS 1 packet broker",
                 "• TLS 1.3 mutual certificate encryption"
             ], font_size=9.5, border_color='#0284C7')

    # Module 2.2: Cloud Relay Bridge Daemon
    m2_2_y, m2_2_h = 3.9, 2.0
    draw_box(b2_x, m2_2_y, b2_w, m2_2_h,
             "Cloud Relay Bridge Daemon",
             "Python 3.12 (firebase_mqtt_bridge.py)",
             details=[
                 "• Multi-threaded Paho-MQTT consumer",
                 "• Telemetry JSON schema validation",
                 "• Decodes snapshot byte-arrays",
                 "• Forwards events via Firebase Admin SDK"
             ], font_size=9.5, border_color='#0284C7')

    # Module 2.3: Ingestion Preprocessor & Router
    m2_3_y, m2_3_h = 1.1, 2.1
    draw_box(b2_x, m2_3_y, b2_w, m2_3_h,
             "Payload Dispatcher & Router",
             "Event Bus & Routing Handler",
             details=[
                 "• Routes images to YOLOv8n CV pipeline",
                 "• Routes GPS points to Spatial Snapper",
                 "• Synchronizes network epoch timestamps",
                 "• Handles duplicate packet deduplication"
             ], font_size=9.5, border_color='#0284C7')

    # Flow arrows inside Column 2
    ax.annotate('', xy=(b2_x + b2_w/2, m2_2_y + m2_2_h), xytext=(b2_x + b2_w/2, m2_1_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=13), zorder=4)
    ax.annotate('', xy=(b2_x + b2_w/2, m2_3_y + m2_3_h), xytext=(b2_x + b2_w/2, m2_2_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=13), zorder=4)
    ax.text(b2_x + b2_w/2 + 0.12, (m2_1_y + m2_2_y + m2_2_h)/2, "QoS 1 Ingestion", 
            ha='left', va='center', fontsize=7.2, color='#475569', family='DejaVu Sans')
    ax.text(b2_x + b2_w/2 + 0.12, (m2_2_y + m2_3_y + m2_3_h)/2, "Validated Packets", 
            ha='left', va='center', fontsize=7.2, color='#475569', family='DejaVu Sans')

    # Connection: Column 1 (Cellular Uplink) -> Column 2 (HiveMQ Broker)
    # Using clean horizontal route with protocol pill
    link1_y = 7.6
    ax.plot([b1_x + b1_w, c1_x + c1_w, c2_x, b2_x], 
            [m1_3_y + m1_3_h * 0.8, link1_y, link1_y, link1_y],
            color='#0284C7', lw=1.8, zorder=2)
    ax.annotate('', xy=(b2_x, link1_y), xytext=(b2_x - 0.35, link1_y),
                arrowprops=dict(arrowstyle="-|>", color='#0284C7', lw=1.8, mutation_scale=14), zorder=3)
    draw_protocol_pill((c1_x + c1_w + c2_x)/2, link1_y, "4G LTE / MQTT TLS", bg='#E0F2FE', border='#38BDF8', font_size=7.2, text_color='#0369A1')

    # =========================================================================
    # COLUMN 3: BACKEND AI SERVICES & CENTRAL CLOUD DATABASE
    # X: 8.9 to 13.3
    # Split into Top (AI Services) and Bottom (Firebase Realtime Database)
    # =========================================================================
    c3_x, c3_w = 8.9, 4.2
    c3_y, c3_h = 0.6, 8.5
    draw_container(c3_x, c3_y, c3_w, c3_h, "3. AI SERVICES & CENTRAL DATABASE", C3_BG, C3_BORDER)

    b3_w = 3.8
    b3_x = c3_x + (c3_w - b3_w) / 2.0

    # -------------------------------------------------------------------------
    # Sub-block 3A: Backend AI & Spatial Services (Top)
    # -------------------------------------------------------------------------
    m3_ai_y, m3_ai_h = 5.2, 3.4
    # We create an internal sub-container for AI Services
    ai_box = patches.FancyBboxPatch(
        (b3_x, m3_ai_y), b3_w, m3_ai_h,
        boxstyle="round,pad=0.0,rounding_size=0.12",
        facecolor='#FFFFFF', edgecolor='#9333EA', linewidth=1.6, zorder=3
    )
    ax.add_patch(ai_box)

    ax.text(b3_x + b3_w/2, m3_ai_y + m3_ai_h - 0.24, "BACKEND AI & SPATIAL SERVICES", 
            ha='center', va='center', fontsize=9.8, fontweight='bold', color='#6B21A8',
            family='DejaVu Sans', zorder=4)

    # 3 mini cards inside AI Services:
    # 1. YOLOv8n
    ax.text(b3_x + 0.16, m3_ai_y + 2.50, "• Ultralytics YOLOv8n (Doorway Vision Pipeline):",
            ha='left', va='center', fontsize=8.2, fontweight='bold', color='#1E293B', family='DejaVu Sans', zorder=4)
    ax.text(b3_x + 0.32, m3_ai_y + 2.22, "  Person bounding box & ByteTrack centroid tripwire crossing;",
            ha='left', va='center', fontsize=7.5, color='#475569', family='DejaVu Sans', zorder=4)
    ax.text(b3_x + 0.32, m3_ai_y + 1.98, "  Reconciles IR beam counts against true optical passenger bodies.",
            ha='left', va='center', fontsize=7.5, color='#475569', family='DejaVu Sans', zorder=4)

    # 2. Random Forest Regressor
    ax.text(b3_x + 0.16, m3_ai_y + 1.48, "• Scikit-Learn Random Forest Regressor (Load Model):",
            ha='left', va='center', fontsize=8.2, fontweight='bold', color='#1E293B', family='DejaVu Sans', zorder=4)
    ax.text(b3_x + 0.32, m3_ai_y + 1.20, "  11 dynamic features (hour, day, weather, precipitation, corridor speed);",
            ha='left', va='center', fontsize=7.5, color='#475569', family='DejaVu Sans', zorder=4)
    ax.text(b3_x + 0.32, m3_ai_y + 0.96, "  Forecasts downstream corridor occupancy & passenger load tiers.",
            ha='left', va='center', fontsize=7.5, color='#475569', family='DejaVu Sans', zorder=4)

    # 3. OSRM & RBush
    ax.text(b3_x + 0.16, m3_ai_y + 0.48, "• OSRM Routing & RBush 2D R-Tree Map-Matching:",
            ha='left', va='center', fontsize=8.2, fontweight='bold', color='#1E293B', family='DejaVu Sans', zorder=4)
    ax.text(b3_x + 0.32, m3_ai_y + 0.22, "  Sub-ms corridor road snapping + dynamic arrival countdown ETA.",
            ha='left', va='center', fontsize=7.5, color='#475569', family='DejaVu Sans', zorder=4)

    # -------------------------------------------------------------------------
    # Sub-block 3B: Google Firebase Realtime Database (Bottom)
    # -------------------------------------------------------------------------
    m3_db_y, m3_db_h = 1.0, 3.5
    draw_box(b3_x, m3_db_y, b3_w, m3_db_h,
             "Google Firebase Realtime Database",
             "Normalized JSON Cloud Datastore (Singapore)",
             details=[
                 "• /live_telemetry/{jeepneyId}  (Coordinates, Speed, Seats, Load %)",
                 "• /doorway_events/{eventId}     (IR & Vision reconciled transitions)",
                 "• /waiting_commuters/{pingId}  (Passenger pickup requests & status)",
                 "• /demand_hotspots/{stopId}     (Aggregated spatial queue clusters)",
                 "• /forecast_records/{routeId}   (Random Forest occupancy predictions)",
                 "• /routes/{routeId}             (Corridor vector nodes & stop sequence)",
                 "• Low-latency WebSocket / SSE real-time state synchronization"
             ], font_size=9.5, border_color='#9333EA', fill_color='#FAF5FF')

    # Connections into Column 3 from Column 2:
    # Bridge -> AI Services (Snapshots)
    ax.plot([b2_x + b2_w, (c2_x + c2_w + c3_x)/2, b3_x], 
            [m2_2_y + m2_2_h*0.75, m3_ai_y + 2.5, m3_ai_y + 2.5],
            color='#9333EA', lw=1.8, zorder=2)
    ax.annotate('', xy=(b3_x, m3_ai_y + 2.5), xytext=(b3_x - 0.3, m3_ai_y + 2.5),
                arrowprops=dict(arrowstyle="-|>", color='#9333EA', lw=1.8, mutation_scale=14), zorder=3)
    draw_protocol_pill((c2_x + c2_w + c3_x)/2, m3_ai_y + 2.5, "JPEG Snapshot Burst", bg='#F3E8FF', border='#C084FC', font_size=7.2, text_color='#7E22CE')

    # Ingestion -> Firebase RTDB (Validated Telemetry)
    ax.plot([b2_x + b2_w, (c2_x + c2_w + c3_x)/2, b3_x], 
            [m2_3_y + m2_3_h*0.5, m3_db_y + 2.6, m3_db_y + 2.6],
            color='#0284C7', lw=1.8, zorder=2)
    ax.annotate('', xy=(b3_x, m3_db_y + 2.6), xytext=(b3_x - 0.3, m3_db_y + 2.6),
                arrowprops=dict(arrowstyle="-|>", color='#0284C7', lw=1.8, mutation_scale=14), zorder=3)
    draw_protocol_pill((c2_x + c2_w + c3_x)/2, m3_db_y + 2.6, "Firebase Admin SDK", bg='#E0F2FE', border='#38BDF8', font_size=7.2, text_color='#0369A1')

    # Internal Vertical Connection: AI Services <-> Firebase RTDB
    ax.annotate('', xy=(b3_x + b3_w/2, m3_db_y + m3_db_h), xytext=(b3_x + b3_w/2, m3_ai_y),
                arrowprops=dict(arrowstyle="-|>", color='#9333EA', lw=LINE_WIDTH, mutation_scale=14), zorder=4)
    draw_protocol_pill(b3_x + b3_w/2, (m3_ai_y + m3_db_y + m3_db_h)/2, 
                       "Enriched AI Predictions & Validated Occupancy", 
                       bg='#F3E8FF', border='#C084FC', font_size=7.2, text_color='#7E22CE')

    # External APIs floating badge into AI Services
    ext_badge_x = b3_x + b3_w - 0.1
    ax.text(b3_x + b3_w/2, m3_ai_y + m3_ai_h + 0.16, "External Ingestion: OpenWeatherMap API & OpenStreetMap Tiles",
            ha='center', va='bottom', fontsize=7.2, fontweight='bold', color='#6B7280', family='DejaVu Sans')

    # =========================================================================
    # COLUMN 4: CLIENT PRESENTATION & OPERATOR APPS
    # X: 13.8 to 17.5
    # =========================================================================
    c4_x, c4_w = 13.8, 3.7
    c4_y, c4_h = 0.6, 8.5
    draw_container(c4_x, c4_y, c4_w, c4_h, "4. CLIENT PRESENTATION APPS", C4_BG, C4_BORDER)

    b4_w = 3.3
    b4_x = c4_x + (c4_w - b4_w) / 2.0

    # Module 4.1: Commuter Web / Mobile App
    m4_1_y, m4_1_h = 4.8, 3.8
    draw_box(b4_x, m4_1_y, b4_w, m4_1_h,
             "Commuter Web / Mobile App",
             "React 19, Vite, Tailwind CSS, Leaflet",
             details=[
                 "• Real-Time Jeepney Radar (3s animated sync)",
                 "• Leaflet 1.9.4 & OpenStreetMap Road Polyline",
                 "• 3-Tier Dynamic Seat Gauge (<75%, 75-99%, 100%)",
                 "• Dynamic Stop Arrival Countdown (ETA Engine)",
                 "• Commuter Pickup Wait Broadcast (Ping)",
                 "• Route schedule, stops & fare calculation",
                 "• Cross-platform PWA / Capacitor packaging"
             ], font_size=9.5, border_color='#D97706', fill_color='#FFFFFF')

    # Module 4.2: Dispatcher & Cooperative Management Portal
    m4_2_y, m4_2_h = 1.0, 3.5
    draw_box(b4_x, m4_2_y, b4_w, m4_2_h,
             "Dispatcher Management Portal",
             "MAVANODA Cooperative Dispatch Console",
             details=[
                 "• Fleet Live Radar & Telematics Dashboard",
                 "• Demand Hotspot Heatmap (Passenger clusters)",
                 "• Doorway Event Log & Optical Audit Trail",
                 "• Vehicle & Driver Management (AdminPortal)",
                 "• Hardware Health, Voltage & RSSI Radar",
                 "• Terminal dispatch headway advisory"
             ], font_size=9.5, border_color='#D97706', fill_color='#FFFFFF')

    # Connections: Firebase RTDB (3B) -> Client Applications (4.1 & 4.2)
    # Stream 1: To Commuter App
    ax.plot([b3_x + b3_w, (c3_x + c3_w + c4_x)/2, b4_x],
            [m3_db_y + 2.4, m4_1_y + 1.9, m4_1_y + 1.9],
            color='#D97706', lw=1.8, zorder=2)
    ax.annotate('', xy=(b4_x, m4_1_y + 1.9), xytext=(b4_x - 0.3, m4_1_y + 1.9),
                arrowprops=dict(arrowstyle="-|>", color='#D97706', lw=1.8, mutation_scale=14), zorder=3)
    draw_protocol_pill((c3_x + c3_w + c4_x)/2, m4_1_y + 1.9, "SSE / WebSocket Sync", 
                       bg='#FEF3C7', border='#F59E0B', font_size=7.2, text_color='#B45309')

    # Stream 2: To Dispatcher Console
    ax.plot([b3_x + b3_w, (c3_x + c3_w + c4_x)/2, b4_x],
            [m3_db_y + 1.0, m4_2_y + 1.7, m4_2_y + 1.7],
            color='#D97706', lw=1.8, zorder=2)
    ax.annotate('', xy=(b4_x, m4_2_y + 1.7), xytext=(b4_x - 0.3, m4_2_y + 1.7),
                arrowprops=dict(arrowstyle="-|>", color='#D97706', lw=1.8, mutation_scale=14), zorder=3)
    draw_protocol_pill((c3_x + c3_w + c4_x)/2, m4_2_y + 1.7, "Real-Time Fleet Feed", 
                       bg='#FEF3C7', border='#F59E0B', font_size=7.2, text_color='#B45309')

    # Feedback: Commuter App -> Firebase RTDB (Wait Ping)
    ax.plot([b4_x, (c3_x + c3_w + c4_x)/2, b3_x + b3_w],
            [m4_1_y + 0.6, m4_1_y + 0.6, m3_db_y + 1.7],
            color='#B45309', lw=1.4, linestyle=':', zorder=2)
    ax.annotate('', xy=(b3_x + b3_w, m3_db_y + 1.7), xytext=(b3_x + b3_w + 0.3, m3_db_y + 1.7),
                arrowprops=dict(arrowstyle="-|>", color='#B45309', lw=1.4, mutation_scale=12), zorder=3)
    draw_protocol_pill((c3_x + c3_w + c4_x)/2, m4_1_y + 0.6, "Pickup Ping (/waiting_commuters)", 
                       bg='#FEF3C7', border='#F59E0B', font_size=7.0, text_color='#B45309')

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Software Block Diagram successfully generated and saved to: {output_path}")

if __name__ == '__main__':
    figures_dir = os.path.join("paper", "figures")
    os.makedirs(figures_dir, exist_ok=True)
    
    out_file = os.path.join(figures_dir, 'flowjeep_software_block_diagram.png')
    generate_software_block_diagram(out_file)

    # Sync to brain artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    art_path = os.path.join(artifact_dir, 'flowjeep_software_block_diagram.png')
    try:
        shutil.copyfile(out_file, art_path)
        print(f"Synced to artifact: {art_path}")
    except Exception as e:
        print(f"Error copying to artifact: {e}")
