# -*- coding: utf-8 -*-
"""
Script to capture all 18 FlowJeep frontend screens via headless Chrome as 100% clean,
unaltered, full-screen UI screenshots (NO banners, NO headers, NO artificial labels),
and package them into a downloadable ZIP file with an accompanying README manifest.
"""

import os
import sys
import time
import zipfile
import threading
import subprocess
import socketserver
import http.server

# 18 FlowJeep Screens
SCREENS = [
    {
        "id": "onboarding",
        "file_name": "01_Commuter_Onboarding_Walkthrough.png",
        "title": "Screen 01: Commuter Onboarding & Welcome Walkthrough",
        "role": "Commuter Portal",
        "desc": "First-time user welcome screen and walkthrough carousel highlighting real-time tracking and passenger load features.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "auth",
        "file_name": "02_Multi_Role_Authentication_Portal.png",
        "title": "Screen 02: Multi-Role Authentication & Access Portal",
        "role": "Universal Access",
        "desc": "Authentication interface providing role-based login for commuters, drivers, operators, and guest commuters.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "commuter_map",
        "file_name": "03_Commuter_Live_Map_Tracking.png",
        "title": "Screen 03: Commuter Live Map Tracking & Arrival Radar",
        "role": "Commuter Portal",
        "desc": "Real-time GIS vehicle tracking along General Luis St., 3-tier occupancy badges (Available/Standing/Full), and live ETA countdowns.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "commuter_wait",
        "file_name": "04_Commuter_Waiting_Pickup_Request.png",
        "title": "Screen 04: Commuter Pickup Request & 'I'm Waiting' Screen",
        "role": "Commuter Portal",
        "desc": "Roadside passenger dispatch interface allowing commuters to broadcast pickup location and party size to approaching drivers.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "commuter_forecast",
        "file_name": "05_Passenger_Load_Forecast.png",
        "title": "Screen 05: Passenger Load & Hourly Crowding Forecast",
        "role": "Commuter Portal",
        "desc": "Random Forest load prediction model forecasting hourly crowding curves, peak rush-hour windows, and weather-adjusted travel trends.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "commuter_drawer",
        "file_name": "06_Corridor_Navigation_Drawer.png",
        "title": "Screen 06: Corridor Route Selector & Navigation Side Drawer",
        "role": "Commuter Portal",
        "desc": "Sliding side drawer enabling directional route selection (Malinta to Novaliches vs. Novaliches to Malinta) and transit info.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "driver_dashboard",
        "file_name": "07_Driver_Cockpit_Dashboard.png",
        "title": "Screen 07: Driver In-Cabin Cockpit HUD & Occupancy Monitor",
        "role": "Driver Portal",
        "desc": "In-cabin heads-up dashboard displaying instantaneous passenger headcount (e.g., 14/16), circular capacity meter, next stop alert, and daily trip stats.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "driver_map",
        "file_name": "08_Driver_Corridor_Navigation_Map.png",
        "title": "Screen 08: Driver Route Navigation & Passenger Demand Radar",
        "role": "Driver Portal",
        "desc": "Driver corridor navigation map rendering road traffic congestion, upcoming stops, and live roadside commuter waiting clusters.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "driver_profile",
        "file_name": "09_Driver_Shift_Profile_Summary.png",
        "title": "Screen 09: Driver Shift Profile & Vehicle Telemetry Summary",
        "role": "Driver Portal",
        "desc": "Driver shift records showing assigned vehicle unit, MAVANODA franchise plate, driver credentials, and passenger boardings completed.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_splash",
        "file_name": "10_Operator_Cooperative_Splash.png",
        "title": "Screen 10: Operator Cooperative Splash & Branding Screen",
        "role": "Operator Portal",
        "desc": "Branded portal entry for the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Service Cooperative (MAVANODA).",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_login",
        "file_name": "11_Operator_Login_Portal.png",
        "title": "Screen 11: Operator Secure Authentication & Login Portal",
        "role": "Operator Portal",
        "desc": "Administrative login portal for cooperative managers, fleet controllers, and terminal dispatchers with role-based security.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_dashboard",
        "file_name": "12_Operator_Fleet_Management_Dashboard.png",
        "title": "Screen 12: Operator Centralized Fleet Management Dashboard",
        "role": "Operator Portal",
        "desc": "Fleet control center displaying active traditional jeepneys, operational metrics, route headway, and vehicle fleet registry.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_tracking",
        "file_name": "13_Operator_Live_Fleet_Tracking_Radar.png",
        "title": "Screen 13: Operator Multi-Vehicle Live Tracking Radar",
        "role": "Operator Portal",
        "desc": "Multi-vehicle GIS radar tracking real-time positions, speeds, and directional headings of all deployed MAVANODA jeepneys along General Luis St.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_load",
        "file_name": "14_Operator_Passenger_Load_Capacity_Matrix.png",
        "title": "Screen 14: Operator Fleet Passenger Load & Capacity Matrix",
        "role": "Operator Portal",
        "desc": "Real-time fleet occupancy table displaying current passenger headcount, capacity thresholds, and seat turnover rates.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_demand",
        "file_name": "15_Operator_Spatial_Demand_Heatmap.png",
        "title": "Screen 15: Operator Spatial Commuter Demand Heatmap",
        "role": "Operator Portal",
        "desc": "Spatial demand density heatmap aggregating commuter waiting requests along the corridor to pinpoint unserved passenger clusters.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_accounts",
        "file_name": "16_Operator_Driver_Account_Management.png",
        "title": "Screen 16: Operator Driver Registry & Vehicle Assignment Directory",
        "role": "Operator Portal",
        "desc": "Administrative directory for registering authorized cooperative drivers, updating vehicle plate/franchise records, and monitoring shift statuses.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "operator_settings",
        "file_name": "17_Operator_Dispatch_System_Settings.png",
        "title": "Screen 17: Operator Dispatch Thresholds & System Configuration",
        "role": "Operator Portal",
        "desc": "Dispatch configuration console for setting target headway intervals (5-8 mins), capacity thresholds, and reporting frequencies.",
        "width": 390,
        "height": 844,
    },
    {
        "id": "admin_portal",
        "file_name": "18_System_Administrator_Console.png",
        "title": "Screen 18: System Administrator & Hardware Telemetry Console",
        "role": "System Administration",
        "desc": "Centralized administrator portal for hardware provisioning, ESP32-CAM device pairing, driver credential management, and fleet telemetry logs.",
        "width": 1280,
        "height": 800,
    },
]

def run_server(port, directory):
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=directory, **kwargs)
        def log_message(self, format, *args):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", port), QuietHandler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    return httpd

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    dist_dir = os.path.join(base_dir, "frontend", "web", "dist")
    out_dir = os.path.join(base_dir, "scratch", "flowjeep_clean_screens")
    os.makedirs(out_dir, exist_ok=True)

    port = 5182
    print(f"[1/4] Starting local web server on port {port} serving: {dist_dir}")
    httpd = run_server(port, dist_dir)
    time.sleep(1)

    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        print(f"Error: Chrome not found at {chrome_path}")
        httpd.shutdown()
        return

    print(f"[2/4] Capturing all {len(SCREENS)} screens via headless Chrome...")
    captured_files = []

    for i, s in enumerate(SCREENS, 1):
        target_png = os.path.join(out_dir, s["file_name"])
        url = f"http://127.0.0.1:{port}/?screen={s['id']}"
        w, h = s["width"], s["height"]

        cmd = [
            chrome_path,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={w},{h}",
            "--virtual-time-budget=3500",
            f"--screenshot={target_png}",
            url
        ]

        print(f"  [{i}/{len(SCREENS)}] Capturing {s['file_name']} ({w}x{h})...")
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            if res.returncode == 0 and os.path.exists(target_png):
                captured_files.append((s, target_png))
            else:
                print(f"    Warning: Capture failed for {s['id']}: {res.stderr}")
        except Exception as e:
            print(f"    Error capturing {s['id']}: {e}")

    httpd.shutdown()
    print(f"\n[3/4] Successfully captured {len(captured_files)} pure screenshots.")

    # Generate Manifest / Readme
    readme_path = os.path.join(out_dir, "README_SCREEN_INDEX.txt")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("FLOWJEEP - SMART PARATRANSIT MONITORING & FLEET DISPATCH PLATFORM\n")
        f.write("FRONTEND INTERFACE & DESIGN SCREEN INDEX\n")
        f.write("=" * 80 + "\n\n")
        f.write("Route Corridor: Malinta (Valenzuela City) - Novaliches (Quezon City) via General Luis St.\n")
        f.write("Transport Cooperative: MAVANODA Transport Service Cooperative\n\n")
        f.write("All images in this package are raw, clean, full-screen UI captures with zero\n")
        f.write("watermarks or banner overlays, showing the complete edge-to-edge interface.\n\n")
        f.write("-" * 80 + "\n")
        for s, _ in captured_files:
            f.write(f"File: {s['file_name']}\n")
            f.write(f"Title: {s['title']}\n")
            f.write(f"Role / Portal: {s['role']}\n")
            f.write(f"Viewport: {s['width']} x {s['height']} px\n")
            f.write(f"Description: {s['desc']}\n")
            f.write("-" * 80 + "\n")

    # Create ZIP file
    zip_path = os.path.join(base_dir, "FlowJeep_Frontend_Screens.zip")
    print(f"\n[4/4] Packaging clean screens into ZIP archive: {zip_path}...")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(readme_path, arcname="README_SCREEN_INDEX.txt")
        for s, file_path in captured_files:
            zf.write(file_path, arcname=s["file_name"])

    zip_size_mb = os.path.getsize(zip_path) / (1024 * 1024)
    print(f"\n[COMPLETE] Successfully generated: {zip_path} ({zip_size_mb:.2f} MB)")
    print(f"Total screens included: {len(captured_files)}")

if __name__ == "__main__":
    main()
