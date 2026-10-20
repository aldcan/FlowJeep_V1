# -*- coding: utf-8 -*-
"""
Script to capture all 18 FlowJeep frontend screens via headless Chrome,
overlay comprehensive publication-grade labels and feature descriptions directly onto each image,
and package all labeled images into a downloadable ZIP file.
"""

import os
import sys
import time
import zipfile
import threading
import subprocess
import socketserver
import http.server
from PIL import Image, ImageDraw, ImageFont

# Define all 18 screens with exhaustive metadata
SCREENS = [
    {
        "id": "onboarding",
        "file_name": "Screen_01_Commuter_Onboarding.png",
        "title": "Screen 01: Commuter Onboarding & Welcome Walkthrough",
        "role": "Commuter Portal | First-Time User Experience",
        "features": "Interactive multi-step carousel introducing live jeepney tracking, 3-tier seat occupancy status, and commuter pickup signaling.",
        "size": "412,915"
    },
    {
        "id": "auth",
        "file_name": "Screen_02_Authentication_Portal.png",
        "title": "Screen 02: Multi-Role Authentication & Access Portal",
        "role": "Universal Access | Commuter, Driver, Operator & Guest",
        "features": "Role-based authentication portal supporting email/password sign-in, account registration, and instant commuter guest access.",
        "size": "412,915"
    },
    {
        "id": "commuter_map",
        "file_name": "Screen_03_Commuter_Live_Map_Tracking.png",
        "title": "Screen 03: Commuter Live Map Tracking & Arrival Radar",
        "role": "Commuter Portal | Real-Time Navigation & Telemetry",
        "features": "Real-time GIS vehicle tracking along General Luis St., 3-tier occupancy badges (Available/Standing/Full), and live ETA countdowns.",
        "size": "412,915"
    },
    {
        "id": "commuter_wait",
        "file_name": "Screen_04_Commuter_Waiting_Pickup_Request.png",
        "title": "Screen 04: Commuter Pickup Request & 'I'm Waiting' Screen",
        "role": "Commuter Portal | Crowdsourced Demand Signaling",
        "features": "Roadside passenger dispatch screen allowing commuters to broadcast pickup location, destination stop, and party size to approaching drivers.",
        "size": "412,915"
    },
    {
        "id": "commuter_forecast",
        "file_name": "Screen_05_Passenger_Load_Forecast.png",
        "title": "Screen 05: Passenger Load & Hourly Crowding Forecast",
        "role": "Commuter Portal | Machine Learning Predictive Analytics",
        "features": "Random Forest load prediction model forecasting hourly crowding curves, rush-hour peak times, and weather-adjusted travel trends.",
        "size": "412,915"
    },
    {
        "id": "commuter_drawer",
        "file_name": "Screen_06_Corridor_Navigation_Drawer.png",
        "title": "Screen 06: Corridor Route Selector & Navigation Side Drawer",
        "role": "Commuter Portal | Navigation & System Menu",
        "features": "Sliding side drawer enabling directional route selection (Malinta to Novaliches vs. Novaliches to Malinta) and fare matrix inspection.",
        "size": "412,915"
    },
    {
        "id": "driver_dashboard",
        "file_name": "Screen_07_Driver_Cockpit_Dashboard.png",
        "title": "Screen 07: Driver In-Cabin Cockpit HUD & Occupancy Monitor",
        "role": "Driver Portal | Real-Time Telemetry & Headcount",
        "features": "Heads-up in-cabin dashboard showing instantaneous passenger count (e.g. 14/16), circular capacity meter, next stop alert, and daily trip stats.",
        "size": "412,915"
    },
    {
        "id": "driver_map",
        "file_name": "Screen_08_Driver_Corridor_Navigation_Map.png",
        "title": "Screen 08: Driver Route Navigation & Passenger Demand Radar",
        "role": "Driver Portal | Live Route Navigation",
        "features": "Driver navigation map rendering corridor traffic congestion, next stop proximity, and live commuter waiting clusters along General Luis St.",
        "size": "412,915"
    },
    {
        "id": "driver_profile",
        "file_name": "Screen_09_Driver_Shift_Profile_Summary.png",
        "title": "Screen 09: Driver Shift Profile & Vehicle Telemetry Summary",
        "role": "Driver Portal | Shift Records & Vehicle Association",
        "features": "Driver shift records showing assigned vehicle unit, MAVANODA franchise number, active driver credentials, and passenger boardings completed.",
        "size": "412,915"
    },
    {
        "id": "operator_splash",
        "file_name": "Screen_10_Operator_Cooperative_Splash.png",
        "title": "Screen 10: Operator Cooperative Splash & Branding Screen",
        "role": "Operator Portal | Cooperative Brand Initialization",
        "features": "Branded portal entry for the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Service Cooperative (MAVANODA).",
        "size": "412,915"
    },
    {
        "id": "operator_login",
        "file_name": "Screen_11_Operator_Login_Portal.png",
        "title": "Screen 11: Operator Secure Authentication & Login Portal",
        "role": "Operator Portal | Security & Access Control",
        "features": "Dedicated administrative login portal for cooperative managers, fleet controllers, and terminal dispatchers with role-based security.",
        "size": "412,915"
    },
    {
        "id": "operator_dashboard",
        "file_name": "Screen_12_Operator_Fleet_Management_Dashboard.png",
        "title": "Screen 12: Operator Centralized Fleet Management Dashboard",
        "role": "Operator Portal | Fleet Command & Operational Analytics",
        "features": "Fleet control center displaying active traditional jeepney count, average fleet occupancy, route headway variance, and bottleneck alerts.",
        "size": "1024,844"
    },
    {
        "id": "operator_tracking",
        "file_name": "Screen_13_Operator_Live_Fleet_Tracking_Radar.png",
        "title": "Screen 13: Operator Multi-Vehicle Live Tracking Radar",
        "role": "Operator Portal | Multi-Vehicle GIS Fleet Radar",
        "features": "Multi-vehicle GIS radar tracking real-time positions, speeds, and directional headings of all deployed MAVANODA jeepneys along the corridor.",
        "size": "1024,844"
    },
    {
        "id": "operator_load",
        "file_name": "Screen_14_Operator_Passenger_Load_Capacity_Matrix.png",
        "title": "Screen 14: Operator Fleet Passenger Load & Capacity Matrix",
        "role": "Operator Portal | Live Capacity Auditing",
        "features": "Real-time fleet occupancy table displaying current passenger headcount, capacity thresholds (Available/Standing/Full), and seat turnover rates.",
        "size": "1024,844"
    },
    {
        "id": "operator_demand",
        "file_name": "Screen_15_Operator_Spatial_Demand_Heatmap.png",
        "title": "Screen 15: Operator Spatial Commuter Demand Heatmap",
        "role": "Operator Portal | Geospatial Ridership Analytics",
        "features": "Spatial demand density heatmap aggregating commuter 'I'm Waiting' pickup requests along the corridor to pinpoint unserved passenger clusters.",
        "size": "1024,844"
    },
    {
        "id": "operator_accounts",
        "file_name": "Screen_16_Operator_Driver_Account_Management.png",
        "title": "Screen 16: Operator Driver Registry & Vehicle Assignment Directory",
        "role": "Operator Portal | Cooperative Personnel & Fleet Records",
        "features": "Administrative directory for registering authorized cooperative drivers, updating vehicle plate/franchise records, and monitoring shift statuses.",
        "size": "1024,844"
    },
    {
        "id": "operator_settings",
        "file_name": "Screen_17_Operator_System_Settings_Headway_Rules.png",
        "title": "Screen 17: Operator Dispatch Thresholds & System Configuration",
        "role": "Operator Portal | Operational Rules & System Parameters",
        "features": "Dispatch configuration console for setting target headway intervals (5–8 mins), capacity thresholds, and cellular IoT reporting frequencies.",
        "size": "1024,844"
    },
    {
        "id": "admin_portal",
        "file_name": "Screen_18_System_Administrator_Console.png",
        "title": "Screen 18: System Administrator & Hardware Telemetry Console",
        "role": "System Administration | Infrastructure & Telemetry Monitoring",
        "features": "Engineering console monitoring live Firebase RTDB connections, Luat Air780E cellular packet health, sensor status, and system event logs.",
        "size": "1024,844"
    }
]

def add_header_footer_label(input_img_path, output_img_path, meta):
    """
    Overlays a clean, high-contrast publication header and footer onto the screenshot.
    """
    raw_img = Image.open(input_img_path).convert("RGB")
    W, H = raw_img.size

    HEADER_H = 150
    FOOTER_H = 45
    TOTAL_H = H + HEADER_H + FOOTER_H

    # Create composite canvas
    canvas = Image.new("RGB", (W, TOTAL_H), color="#0F172A") # Deep slate/navy
    draw = ImageDraw.Draw(canvas)

    # Load system fonts
    font_bold_20 = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
    font_bold_14 = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 13)
    font_reg_13 = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 13)
    font_reg_11 = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 11)

    # 1. Header Accent Bar
    draw.rectangle([0, 0, W, 6], fill="#800020") # PUP Maroon accent bar

    # 2. Pill Badge
    pill_text = f" FLOWJEEP • {meta['role'].upper()} "
    draw.rounded_rectangle([20, 18, 20 + len(pill_text) * 8 + 10, 42], radius=6, fill="#1E293B", outline="#334155", width=1)
    draw.text((26, 22), pill_text, fill="#38BDF8", font=font_bold_14) # Cyan accent text

    # 3. Screen Title
    draw.text((20, 52), meta["title"], fill="#FFFFFF", font=font_bold_20)

    # 4. Feature Description (Wrap text to width)
    # Simple word wrapping
    words = meta["features"].split()
    lines = []
    curr_line = "Feature Focus: "
    max_line_len = int(W / 9.5)
    for word in words:
        if len(curr_line) + len(word) + 1 <= max_line_len:
            curr_line += word + " "
        else:
            lines.append(curr_line)
            curr_line = "               " + word + " "
    lines.append(curr_line)

    desc_y = 88
    for line in lines[:2]: # Show up to 2 wrapped lines
        draw.text((20, desc_y), line.strip(), fill="#CBD5E1", font=font_reg_13)
        desc_y += 20

    # 5. Paste the Screenshot
    canvas.paste(raw_img, (0, HEADER_H))

    # 6. Border between header/image and image/footer
    draw.line([(0, HEADER_H), (W, HEADER_H)], fill="#334155", width=1)
    draw.line([(0, HEADER_H + H), (W, HEADER_H + H)], fill="#334155", width=1)

    # 7. Footer Bar
    draw.rectangle([0, HEADER_H + H, W, TOTAL_H], fill="#1E293B")
    footer_text = "FlowJeep Paratransit Monitoring System • Malinta–Novaliches Route • MAVANODA Transport Cooperative • PUP BSCpE 2026"
    draw.text((20, HEADER_H + H + 14), footer_text, fill="#94A3B8", font=font_reg_11)

    canvas.save(output_img_path, format="PNG", quality=95)

def main():
    print("=== FlowJeep Frontend Screen Capture & Labeled ZIP Generator ===")

    PORT = 5175
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory="frontend/web/dist", **kwargs)
        def log_message(self, format, *args):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
    srv_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    srv_thread.start()
    print(f"Local static preview server listening on port {PORT}")

    chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    raw_dir = os.path.abspath("scratch/raw_screens")
    labeled_dir = os.path.abspath("scratch/flowjeep_frontend_screens")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(labeled_dir, exist_ok=True)

    captured_files = []

    for idx, screen in enumerate(SCREENS, 1):
        s_id = screen["id"]
        out_raw = os.path.join(raw_dir, f"raw_{s_id}.png")
        out_labeled = os.path.join(labeled_dir, screen["file_name"])

        print(f"[{idx:02d}/{len(SCREENS):02d}] Capturing: {screen['title']}...")

        cmd = [
            chrome_exe,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--screenshot={out_raw}",
            f"--window-size={screen['size']}",
            "--virtual-time-budget=3500",
            f"http://127.0.0.1:{PORT}/?screen={s_id}"
        ]

        res = subprocess.run(cmd, capture_output=True, text=True)
        if os.path.exists(out_raw) and os.path.getsize(out_raw) > 1000:
            add_header_footer_label(out_raw, out_labeled, screen)
            print(f"       -> Labeled & saved: {screen['file_name']} ({os.path.getsize(out_labeled):,} bytes)")
            captured_files.append(out_labeled)
        else:
            print(f"       -> ERROR: Failed to capture {s_id}")

    httpd.shutdown()
    print("Static server terminated.")

    # Create ZIP archive
    zip_path = os.path.abspath("FlowJeep_Frontend_Screens_Labeled.zip")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in captured_files:
            arcname = os.path.basename(f)
            zf.write(f, arcname=arcname)
            print(f"Added to ZIP: {arcname}")

    print(f"\nSUCCESS: Generated ZIP file containing {len(captured_files)} labeled screens!")
    print(f"ZIP Archive Path: {zip_path}")
    print(f"Archive Size: {os.path.getsize(zip_path):,} bytes")

if __name__ == "__main__":
    main()
