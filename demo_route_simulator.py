"""
FlowJeep Authentic Route & Live Telemetry Demo Simulator
Simulates JEEP-NCR-0482 (NDL-8421) traversing Route NV (Malinta - Novaliches via Gen. Luis)
at authentic normal jeepney speed (~20-25 km/h) with continuous bidirectional looping,
accurate headings, and realistic passenger boarding/alighting events at major stops.
"""

import sys
import time
import math
import json
import re
from pathlib import Path

# Force UTF-8 encoding on Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

try:
    import requests
except ImportError:
    print("[Error] requests not installed. Run: pip install requests")
    sys.exit(1)

try:
    import paho.mqtt.client as mqtt
    HAS_MQTT = False
except ImportError:
    HAS_MQTT = False

# Firebase & Vehicle Configuration
JEEPNEY_ID = "JEEP-NCR-0482"
PLATE_NUMBER = "NDL-8421"
ROUTE_ID = "route-novaliches-valenzuela"
ROUTE_CODE = "Route NV"
ROUTE_NAME = "Novaliches – Valenzuela via Gen. Luis"
TOTAL_SEATS = 22
FIREBASE_URL = f"https://flowjeep-bf08a-default-rtdb.asia-southeast1.firebasedatabase.app/live_telemetry/{JEEPNEY_ID}.json"

BROKER = "broker.hivemq.com"
PORT = 1883
MQTT_TOPIC = f"flowjeep/a1236azs/{JEEPNEY_ID}/tel"

# Key stops along Route NV (indices along the 632 waypoints)
# 0: Mavanoda Terminal (Malinta)
# ~87: Jollibee Maysan (Commuter Waiting Point)
# ~223: MYA Furniture / Bagbaguin
# ~466: Jollibee Caybiga
# ~581: NOVADECI Convention Center
# 631: Novaliches Market / Bayan Terminal

def extract_route_coords():
    """Extracts the 632 high-precision coordinates from routeNvPath.ts"""
    path_file = Path("frontend/web/src/utils/routeNvPath.ts")
    if not path_file.exists():
        print(f"[Error] {path_file} not found!")
        sys.exit(1)
    
    content = path_file.read_text(encoding="utf-8")
    matches = re.findall(r"\[\s*([0-9]+\.[0-9]+)\s*,\s*([0-9]+\.[0-9]+)\s*\]", content)
    coords = [[float(lat), float(lng)] for lat, lng in matches]
    if len(coords) < 10:
        print("[Error] Failed to parse coordinates from routeNvPath.ts")
        sys.exit(1)
    return coords

def calculate_distance_meters(p1, p2):
    """Haversine distance between two points in meters"""
    lat1, lon1 = p1[0], p1[1]
    lat2, lon2 = p2[0], p2[1]
    R = 6371000  # meters
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def calculate_heading(p1, p2):
    """Calculates bearing/heading degrees from p1 to p2"""
    lat1, lon1 = math.radians(p1[0]), math.radians(p1[1])
    lat2, lon2 = math.radians(p2[0]), math.radians(p2[1])
    dlon = lon2 - lon1
    y = math.sin(dlon) * math.cos(lat2)
    x = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dlon)
    bearing = math.degrees(math.atan2(y, x))
    return (bearing + 360) % 360

def main():
    print("=" * 65)
    print("       FLOWJEEP LIVE ROUTE SIMULATOR (1X REALISTIC SPEED)")
    print("=" * 65)
    print(f"  Vehicle       : {JEEPNEY_ID} ({PLATE_NUMBER})")
    print(f"  Route         : {ROUTE_NAME}")
    print(f"  Commuter Stop : Jollibee Maysan (Near route start ~1.4 km ahead)")
    print(f"  Speed         : Normal city speed (~20 - 26 km/h)")
    print(f"  Looping       : Continuous Eastbound <--> Westbound")
    print("=" * 65)

    coords = extract_route_coords()
    print(f"[Loaded] {len(coords)} OSM road waypoints along the corridor.\n")

    # Connect MQTT client
    mqtt_client = None
    if HAS_MQTT:
        try:
            mqtt_client = mqtt.Client(client_id=f"flowjeep-sim-{int(time.time())}")
            mqtt_client.connect(BROKER, PORT, keepalive=60)
            mqtt_client.loop_start()
            print(f"[MQTT] Connected to {BROKER}:{PORT}")
        except Exception as e:
            print(f"[MQTT Note] HiveMQ connection skipped: {e}")

    direction = "forward"  # "forward" = Eastbound (Malinta -> Novaliches), "return" = Westbound
    occupied_seats = 2
    in_count = 2
    out_count = 0
    maysan_boarded = False
    bagbaguin_boarded = False
    caybiga_boarded = False
    novadeci_boarded = False

    # Authentic normal driving speed: ~22 km/h (6.1 meters/second)
    TARGET_SPEED_MPS = 6.1  # ~22 km/h
    TICK_INTERVAL_SEC = 1.0  # Update every 1 second

    step_dist = TARGET_SPEED_MPS * TICK_INTERVAL_SEC

    try:
        requests.patch(
            f"https://flowjeep-bf08a-default-rtdb.asia-southeast1.firebasedatabase.app/jeepneys/{JEEPNEY_ID}.json",
            json={"status": "IN_SERVICE", "updatedAt": int(time.time() * 1000)}
        )
        print(f"[Simulator] Set {JEEPNEY_ID} status to IN_SERVICE in database.")
    except Exception as e:
        print("[Simulator] Warning setting status:", e)

    print("\n[Simulator Running] Starting trip from Mavanoda Terminal (Malinta)...")
    print("Press Ctrl+C anytime to stop.\n")

    while True:
        waypoints = coords if direction == "forward" else list(reversed(coords))
        bound_to = "Novaliches Bayan Plaza" if direction == "forward" else "Valenzuela (Malinta Terminal)"
        trip_dir_flag = "forward" if direction == "forward" else "return"

        current_idx = 0
        total_points = len(waypoints)

        while current_idx < total_points - 1:
            p1 = waypoints[current_idx]
            p2 = waypoints[min(current_idx + 1, total_points - 1)]

            seg_dist = calculate_distance_meters(p1, p2)
            heading = calculate_heading(p1, p2)

            # Urban speed variation (slows slightly at intersections, up to 25 km/h on clear stretches)
            current_speed_kmh = round(20.0 + 5.0 * math.sin(current_idx * 0.1), 1)

            # Reset commuter ping at start of trip
            if direction == "forward" and current_idx == 0:
                occupied_seats = 2
                maysan_boarded = False
                bagbaguin_boarded = False
                caybiga_boarded = False
                novadeci_boarded = False
                try:
                    requests.put(
                        "https://flowjeep-bf08a-default-rtdb.asia-southeast1.firebasedatabase.app/waiting_commuters/commuter_live.json",
                        json={
                            "commuterUid": "commuter_live",
                            "commuterName": "Commuter",
                            "routeId": ROUTE_ID,
                            "pickupCoords": {"lat": 14.699481, "lng": 120.978866},
                            "pickupStopName": "Jollibee Maysan",
                            "status": "waiting",
                            "timestamp": int(time.time() * 1000)
                        },
                        timeout=1.5
                    )
                except Exception:
                    pass

            # Dynamic passenger boarding at key milestones
            if direction == "forward":
                if current_idx >= 121 and current_idx <= 126 and not maysan_boarded:
                    maysan_boarded = True
                    occupied_seats = 3
                    in_count += 1
                    print(f"\n>>> [STOP: Jollibee Maysan (Wpt {current_idx})] Commuter Boarded! Occupancy: {occupied_seats}/{TOTAL_SEATS} <<<")
                    time.sleep(2.0)
                elif current_idx >= 362 and current_idx <= 366 and not bagbaguin_boarded:
                    bagbaguin_boarded = True
                    occupied_seats = max(0, min(TOTAL_SEATS, occupied_seats + 3))
                    in_count += 3
                    print(f"\n>>> [STOP: Bagbaguin (Wpt {current_idx})] +3 Pax. Occupancy: {occupied_seats}/{TOTAL_SEATS} <<<")
                elif current_idx >= 502 and current_idx <= 506 and not caybiga_boarded:
                    caybiga_boarded = True
                    occupied_seats = max(0, min(TOTAL_SEATS, occupied_seats + 2))
                    in_count += 2
                    print(f"\n>>> [STOP: Caybiga (Wpt {current_idx})] +2 Pax. Occupancy: {occupied_seats}/{TOTAL_SEATS} <<<")
                elif current_idx >= 613 and current_idx <= 617 and not novadeci_boarded:
                    novadeci_boarded = True
                    occupied_seats = max(2, occupied_seats - 4)
                    out_count += 4
                    print(f"\n>>> [STOP: NOVADECI (Wpt {current_idx})] -4 Pax. Occupancy: {occupied_seats}/{TOTAL_SEATS} <<<")
            else:
                if current_idx == 150:
                    occupied_seats = max(3, occupied_seats - 2)
                    out_count += 2
                elif current_idx == 350:
                    occupied_seats = max(0, min(TOTAL_SEATS, occupied_seats + 2))
                    in_count += 2

            pct = int(round((occupied_seats / TOTAL_SEATS) * 100))
            if pct < 75:
                category = "Seats Available"
            elif pct < 95:
                category = "Near-Full"
            else:
                category = "Full / Standing"

            # Sync payload to Firebase RTDB
            payload = {
                "jeepneyId": JEEPNEY_ID,
                "plateNumber": PLATE_NUMBER,
                "routeId": ROUTE_ID,
                "routeCode": ROUTE_CODE,
                "routeName": ROUTE_NAME,
                "boundTo": bound_to,
                "tripDirection": trip_dir_flag,
                "currentCoord": [round(p1[0], 6), round(p1[1], 6)],
                "speedKmh": current_speed_kmh,
                "headingDegrees": round(heading, 1),
                "satellites": 9,
                "occupiedSeats": occupied_seats,
                "totalSeats": TOTAL_SEATS,
                "capacityPct": pct,
                "loadCategory": category,
                "isOnline": True,
                "status": "ACTIVE",
                "lastUpdate": int(time.time() * 1000)
            }

            try:
                requests.patch(FIREBASE_URL, json=payload, timeout=1.5)
                if current_idx % 4 == 0:
                    requests.patch(
                        'https://flowjeep-bf08a-default-rtdb.asia-southeast1.firebasedatabase.app/devices/DEV-ESP32-01.json',
                        json={
                            'isOnline': True,
                            'status': 'ONLINE',
                            'hardwareType': 'ESP32',
                            'lastHeartbeat': int(time.time() * 1000),
                            'dualBeamStatus': 'CONNECTED',
                            'cameraStatus': 'CONNECTED'
                        },
                        timeout=1.5
                    )
            except Exception:
                pass

            # Publish MQTT GPS packet
            if mqtt_client:
                mqtt_msg = f"T;{JEEPNEY_ID};{p1[0]:.6f};{p1[1]:.6f};{current_speed_kmh:.1f};{heading:.1f};9;{occupied_seats};{in_count};{out_count};{int(time.time())}"
                try:
                    mqtt_client.publish(MQTT_TOPIC, mqtt_msg)
                except Exception:
                    pass

            print(f"\r[{trip_dir_flag.upper()}] Wpt {current_idx+1}/{total_points} | "
                  f"Coord: {p1[0]:.5f}, {p1[1]:.5f} | "
                  f"Speed: {current_speed_kmh} km/h | "
                  f"Pax: {occupied_seats}/{TOTAL_SEATS} ({category})   ", end="", flush=True)

            # Advance along coordinates based on normal vehicle distance
            acc_dist = 0
            while acc_dist < step_dist and current_idx < total_points - 1:
                acc_dist += calculate_distance_meters(waypoints[current_idx], waypoints[current_idx + 1])
                current_idx += 1

            time.sleep(TICK_INTERVAL_SEC)

        # Terminal turnaround pause (10 seconds)
        print(f"\n[Terminal Reached] Pausing 8 seconds for turnaround...")
        time.sleep(8)
        direction = "return" if direction == "forward" else "forward"
        print(f"[Turnaround Complete] Now traveling {direction.upper()}bound...\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[Simulator Stopped] Simulation ended cleanly.")
        sys.exit(0)
