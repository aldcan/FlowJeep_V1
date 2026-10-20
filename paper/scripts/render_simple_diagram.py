# -*- coding: utf-8 -*-
"""
Renders a clean, simple, and modern Block Diagram illustration for FlowJeep.
Focuses on clarity, simple layout, readable text, and modern engineering aesthetics.
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

def generate_simple_block_diagram(output_paths):
    # Modern wide aspect ratio, high resolution
    fig, ax = plt.subplots(figsize=(16, 9), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Color Scheme
    bg_color = "#F8FAFC"      # Clean light canvas
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    c_card_bg = "#FFFFFF"
    c_card_border = "#CBD5E1"
    
    # Block Accent Colors
    col_edge = "#0284C7"       # Sky Blue (Hardware Edge)
    col_cloud = "#6366F1"      # Indigo (Cloud Broker)
    col_server = "#0D9488"     # Teal (AI Backend)
    col_clients = "#F59E0B"    # Amber/Gold (User Clients)
    
    col_text_title = "#0F172A"
    col_text_body = "#334155"
    col_arrow = "#475569"

    def draw_card(x, y, w, h, header_text, header_color, items, icon=""):
        # Outer Card Box
        card = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=2.0",
                              facecolor=c_card_bg, edgecolor=header_color, linewidth=2.0)
        ax.add_patch(card)

        # Header Pill
        header_h = 6.5
        header_box = FancyBboxPatch((x, y + h - header_h), w, header_h,
                                    boxstyle="round,pad=0.2,rounding_size=1.2",
                                    facecolor=header_color, edgecolor=header_color)
        ax.add_patch(header_box)
        
        # Header Text
        title = f"{icon} {header_text}" if icon else header_text
        ax.text(x + w/2, y + h - header_h/2, title,
                ha='center', va='center', fontsize=11, fontweight='bold', color="#FFFFFF")

        # Content Items
        item_y = y + h - header_h - 4.0
        for item in items:
            t_title, t_desc = item
            # Item Box
            sub_h = 7.5
            sub_box = FancyBboxPatch((x + 1.5, item_y - sub_h), w - 3.0, sub_h,
                                     boxstyle="round,pad=0.3,rounding_size=1.0",
                                     facecolor="#F1F5F9", edgecolor="#E2E8F0", linewidth=1.0)
            ax.add_patch(sub_box)
            
            # Sub-item title & desc
            ax.text(x + 3.0, item_y - 2.2, t_title, fontsize=9, fontweight='bold', color=col_text_title, va='top')
            ax.text(x + 3.0, item_y - 4.5, t_desc, fontsize=7.5, color=col_text_body, va='top')
            item_y -= (sub_h + 2.5)

    def draw_connector(x1, y1, x2, y2, label="", color=col_arrow, rad=0.0):
        connection = f"arc3,rad={rad}" if rad != 0 else "arc3,rad=0"
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(facecolor=color, edgecolor=color, arrowstyle='->',
                                    lw=2.2, connectionstyle=connection))
        if label:
            mid_x = (x1 + x2) / 2
            mid_y = (y1 + y2) / 2
            ax.text(mid_x, mid_y + 1.8, label, fontsize=8, fontweight='bold',
                    color=color, ha='center', va='center',
                    bbox=dict(boxstyle="round,pad=0.3", fc="#FFFFFF", ec="#E2E8F0", lw=0.8))

    # --- TITLE BANNER ---
    ax.text(50, 96, "FLOWJEEP: SYSTEM ARCHITECTURE BLOCK DIAGRAM",
            ha='center', va='center', fontsize=16, fontweight='bold', color="#0F172A")
    ax.text(50, 92.5, "Real-Time Paratransit Telemetry, IR-Directed Camera Vision & Passenger Demand Mapping",
            ha='center', va='center', fontsize=10, color="#64748B")

    # --- BLOCK 1: ON-BOARD VEHICLE UNIT (Left Column) ---
    b1_items = [
        ("u-blox NEO-6M GPS Module", "Continuous satellite positioning (NMEA 0183)"),
        ("Dual E18-D80NK Active IR Sensors", "Doorway threshold: IR1 -> IR2 (In), IR2 -> IR1 (Out)"),
        ("OmniVision OV3660 / OV2640 Camera", "Instant doorway snapshot triggered by IR event"),
        ("ESP32 Edge Microcontroller", "Directional FSM, snapshot buffer & payload aggregator"),
        ("Luat Air780E LTE Cat-1 Module", "Low-power 4G cellular uplink (MQTT over TLS)"),
        ("Vehicle Power (XL4015 5A Buck)", "12V Jeepney Battery -> 3A Fuse -> 5.0V Regulated Rail")
    ]
    draw_card(3, 8, 26, 80, "ON-BOARD VEHICLE UNIT", col_edge, b1_items, icon="[1]")

    # --- BLOCK 2: CLOUD & BROKER LAYER (Center-Left) ---
    b2_items = [
        ("Secure MQTT Broker (Port 8883)", "mqtt.flowjeep.transport.gov.ph\nTLS authenticated ingestion of edge payloads"),
        ("Cloud Relay Bridge Daemon", "firebase_mqtt_bridge.py (Python Service)\nHigh-speed atomic synchronization"),
        ("Firebase Realtime Database", "asia-southeast1 cloud NoSQL JSON hub\nFull-duplex WebSockets for instant client updates")
    ]
    draw_card(35, 48, 28, 40, "CLOUD & BROKER LAYER", col_cloud, b2_items, icon="[2]")

    # --- BLOCK 3: AI & BACKEND SERVER (Bottom-Right) ---
    b3_items = [
        ("YOLOv8n Person Counter", "Counts passengers in doorway snapshot;\nIR trigger direction decides Entry vs. Exit"),
        ("Random Forest ML Model (11 Features)", "Corridor passenger load % forecasting\nIntegrates live OpenWeatherMap API metrics"),
        ("OSRM Snapping & ETA Engine", "Projects coordinates onto road corridor\nDynamic congestion-aware arrival countdown")
    ]
    draw_card(35, 8, 28, 36, "AI & BACKEND SERVER (FLASK)", col_server, b3_items, icon="[3]")

    # --- BLOCK 4: CLIENT APPLICATIONS (Right Column) ---
    b4_items = [
        ("Commuter Mobile App (Capacitor / Android)", "Native Android APK & responsive iOS Web\nLive map, 3-tier occupancy & ETA panel"),
        ("'I'm Waiting' Commuter Feed", "Commuters broadcast real-time boarding pickup\npins directly onto driver & operator maps"),
        ("Blynk IoT Fleet Operator Dashboard", "blynk_operator_bridge.py (Virtual Pins V0-V9)\nLive fleet radar, seat gauge & battery voltage")
    ]
    draw_card(69, 8, 28, 80, "CLIENT APPLICATIONS & DASHBOARDS", col_clients, b4_items, icon="[4]")

    # --- ARROWS / CONNECTORS ---
    # Block 1 -> Block 2 (Edge to MQTT Broker)
    draw_connector(29, 68, 35, 68, label="4G LTE (MQTT over TLS)", color=col_edge)

    # Block 2 <-> Block 3 (Firebase RTDB <-> Flask AI Backend)
    draw_connector(49, 48, 49, 44, label="REST / Ingest", color=col_server)

    # Block 2 -> Block 4 (Firebase RTDB -> Client Apps)
    draw_connector(63, 68, 69, 68, label="Persistent WebSockets", color=col_cloud)

    # Block 4 -> Block 2 (Commuter "I'm Waiting" -> Firebase RTDB)
    draw_connector(69, 58, 63, 58, label="'I'm Waiting' Pins", color=col_clients)

    # Block 3 -> Block 4 (Direct API support)
    draw_connector(63, 26, 69, 26, label="Inference API", color=col_server)

    plt.tight_layout()
    for path in output_paths:
        plt.savefig(path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
        print(f"Saved: {path}")
    plt.close()

if __name__ == "__main__":
    p1 = os.path.abspath("flowjeep_simple_block_diagram.png")
    p2 = r"C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47\flowjeep_simple_block_diagram.png"
    generate_simple_block_diagram([p1, p2])
