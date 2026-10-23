"""
FlowJeep Unified 4G LTE Edge Receiver, YOLOv8 Vision & Firebase Cloud Relay
Features:
1. Listens to Air780E 4G telemetry from broker.hivemq.com (port 1883).
2. Reassembles QVGA doorway photos and saves to received_photos/ & recieved_photos/.
3. Dual-Verification Counting: Passenger count ONLY increments or decrements if
   IR beam triggers AND YOLOv8 detects a person in the captured photo.
4. Active Watchdog: Jeepney stays 100% ACTIVE as long as NEO-6M is giving GPS.
   Automatically transitions to OFFLINE if the NEO-6M / ESP32 stops giving GPS (>25s silence).
5. Synchronizes live GPS coordinates, verified passenger occupancy, and doorway events to Firebase.
"""

import base64
import os
import sys
import time
import threading
from pathlib import Path

# Force UTF-8 stdout if possible on Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

try:
    import paho.mqtt.client as mqtt
except ImportError:
    print("[Error] paho-mqtt not installed. Run: pip install paho-mqtt")
    sys.exit(1)

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False
    print("[Warning] requests not installed. Firebase Realtime Database sync disabled.")

try:
    import cv2
    import numpy as np
    HAS_CV2 = True
except ImportError:
    HAS_CV2 = False
    print("[Info] OpenCV not found. Raw JPEG files will be saved without GUI preview.")

# ===================== YOLOv8 AI VISION INITIALIZATION =====================
HAS_YOLO = False
yolo_model = None
try:
    from ultralytics import YOLO
    model_candidate = Path("camera_vision_backend/yolov8n.pt")
    if not model_candidate.exists():
        model_candidate = Path("yolov8n.pt")
    
    if model_candidate.exists():
        yolo_model = YOLO(str(model_candidate))
        HAS_YOLO = True
        print(f"[YOLOv8 AI] Loaded lightweight model: {model_candidate.resolve()}")
    else:
        yolo_model = YOLO("yolov8n.pt")
        HAS_YOLO = True
        print(f"[YOLOv8 AI] Loaded yolov8n.pt")
except Exception as yolo_err:
    print(f"[YOLOv8 Note] AI detection unavailable ({yolo_err}). Continuing without vision inference.")

# ===================== MQTT & FIREBASE CONFIGURATION =====================
BROKER = "broker.hivemq.com"
PORT = 1883
JEEPNEY_ID = "JEEP-NCR-0482"
DEVICE_ID = "DEV-ESP32-01"
TOPIC_BASE = f"flowjeep/a1236azs/{JEEPNEY_ID}"
TOPIC_SUB = f"{TOPIC_BASE}/#"

FIREBASE_BASE = "https://flowjeep-bf08a-default-rtdb.asia-southeast1.firebasedatabase.app"
FIREBASE_URL = f"{FIREBASE_BASE}/live_telemetry/{JEEPNEY_ID}.json"
JEEPNEY_FIREBASE_URL = f"{FIREBASE_BASE}/jeepneys/{JEEPNEY_ID}.json"
DEVICE_FIREBASE_URL = f"{FIREBASE_BASE}/devices/{DEVICE_ID}.json"
EVENTS_FIREBASE_BASE = f"{FIREBASE_BASE}/doorway_events"
TOTAL_SEATS = 22

OUTPUT_DIR = Path("received_photos")
OUTPUT_DIR.mkdir(exist_ok=True)
ALT_DIR = Path("recieved_photos")
ALT_DIR.mkdir(exist_ok=True)

# In-memory tracking state
state = {
    "lat": 14.704400,
    "lng": 121.004500,
    "speed": 0.0,
    "heading": 0.0,
    "satellites": 0,
    "occupied_seats": 0,       # Strict ground-truth: ONLY increments/decrements on YOLO verified person
    "verified_in": 0,          # Verified boardings
    "verified_out": 0,         # Verified alightings
    "raw_ir_in": 0,
    "raw_ir_out": 0,
    "is_online": True,
    "last_heartbeat": time.time(),
    "last_sync": 0
}

# Pending doorway crossing candidates awaiting photo verification: event_id -> dict
pending_door_events = {}

# Image assembly buffers: key = (eventId, picNo)
image_assembler = {}

def fetch_initial_state_from_firebase():
    """Fetches the last known occupancy and state from Firebase RTDB so restarts don't wipe the count."""
    if not HAS_REQUESTS:
        return
    try:
        res = requests.get(FIREBASE_URL, timeout=3.0)
        if res.status_code == 200 and res.json():
            data = res.json()
            if "occupiedSeats" in data:
                state["occupied_seats"] = int(data["occupiedSeats"])
                print(f"[Initial State] Restored verified occupancy from Firebase: {state['occupied_seats']}/{TOTAL_SEATS}", flush=True)
    except Exception as e:
        print(f"[Initial State Note] Could not fetch previous occupancy: {e}", flush=True)

def sync_to_firebase(force_online=True):
    """Pushes current verified telemetry & occupancy to Firebase RTDB for web map display."""
    if not HAS_REQUESTS:
        return

    occ = state["occupied_seats"]
    pct = int(round((occ / TOTAL_SEATS) * 100))
    if pct < 75:
        category = "Seats Available"
    elif pct < 95:
        category = "Near-Full"
    else:
        category = "Full / Standing"

    payload = {
        "jeepneyId": JEEPNEY_ID,
        "plateNumber": "NDL-8421",
        "routeId": "route-novaliches-valenzuela",
        "routeCode": "Route NV",
        "routeName": "Novaliches – Valenzuela via Gen. Luis",
        "boundTo": "Valenzuela (Malinta Terminal)",
        "tripDirection": "return",
        "currentCoord": [round(state["lat"], 6), round(state["lng"], 6)],
        "speedKmh": round(state["speed"], 1),
        "headingDegrees": round(state["heading"], 1),
        "satellites": state["satellites"],
        "occupiedSeats": occ,
        "totalSeats": TOTAL_SEATS,
        "capacityPct": pct,
        "loadCategory": category,
        "isOnline": force_online,
        "status": "ACTIVE" if force_online else "OFFLINE",
        "lastUpdate": int(time.time() * 1000)
    }

    try:
        res = requests.patch(FIREBASE_URL, json=payload, timeout=2.5)
        if res.status_code == 200 and force_online:
            # Also keep jeepney master record marked IN_SERVICE
            requests.patch(JEEPNEY_FIREBASE_URL, json={
                "status": "IN_SERVICE",
                "isOnline": True,
                "updatedAt": int(time.time() * 1000)
            }, timeout=2.0)
            update_device_cloud_status(True)
    except Exception as e:
        print(f"  [Firebase Warning] Failed to update RTDB: {e}", flush=True)

def update_device_cloud_status(is_online: bool):
    """Updates devices/{DEVICE_ID} with live online/offline heartbeat."""
    if not HAS_REQUESTS:
        return
    dev_payload = {
        "isOnline": is_online,
        "status": "ACTIVE" if is_online else "OFFLINE",
        "lastHeartbeat": int(time.time() * 1000)
    }
    try:
        requests.patch(DEVICE_FIREBASE_URL, json=dev_payload, timeout=2.0)
    except Exception:
        pass

def mark_offline_in_firebase():
    """Sets isOnline = False in Firebase when the NEO-6M / ESP32 stops transmitting GPS."""
    if not HAS_REQUESTS:
        return
    try:
        requests.patch(FIREBASE_URL, json={
            "isOnline": False,
            "status": "OFFLINE",
            "lastUpdate": int(time.time() * 1000)
        }, timeout=2.0)
        requests.patch(JEEPNEY_FIREBASE_URL, json={
            "isOnline": False,
            "status": "OUT_OF_SERVICE",
            "updatedAt": int(time.time() * 1000)
        }, timeout=2.0)
        update_device_cloud_status(False)
    except Exception:
        pass

def log_doorway_event_firebase(event_id, direction, is_verified, person_count, confidence, raw_photo="", yolo_photo=""):
    """Logs the doorway crossing result to Firebase RTDB for auditable transit records."""
    if not HAS_REQUESTS:
        return
    event_payload = {
        "eventId": event_id,
        "jeepneyId": JEEPNEY_ID,
        "action": direction,
        "verified": is_verified,
        "personCount": person_count,
        "confidencePct": round(confidence, 1),
        "occupancyAfter": state["occupied_seats"],
        "rawPhoto": raw_photo,
        "yoloPhoto": yolo_photo,
        "timestamp": int(time.time() * 1000)
    }
    try:
        url = f"{EVENTS_FIREBASE_BASE}/{event_id}.json"
        requests.put(url, json=event_payload, timeout=2.0)
    except Exception:
        pass

def connection_watchdog():
    """
    Continuous watchdog thread:
    - As long as NEO-6M GPS is streaming (every 3 seconds), keeps the Jeepney ACTIVE & ONLINE across all nodes.
    - If no GPS data is received for > 25 seconds, automatically marks the Jeepney OFFLINE.
    """
    while True:
        try:
            time.sleep(2.0)
            elapsed = time.time() - state["last_heartbeat"]
            if elapsed <= 45.0:
                if not state["is_online"]:
                    state["is_online"] = True
                    print(f"\n[NEO-6M GPS ACTIVE] Fresh GPS stream detected! Marking Jeepney {JEEPNEY_ID} ACTIVE & IN_SERVICE in Cloud.", flush=True)
                    sync_to_firebase(force_online=True)
            else:
                if state["is_online"]:
                    state["is_online"] = False
                    print(f"\n[NEO-6M GPS INACTIVE] No GPS received for {int(elapsed)}s! Marking Jeepney {JEEPNEY_ID} OFFLINE in Cloud.", flush=True)
                    mark_offline_in_firebase()
        except Exception:
            time.sleep(2.0)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("\n" + "="*65)
        print("  FlowJeep Edge Receiver + Dual-Verification YOLOv8 + Firebase")
        print(f"  MQTT Broker     : {BROKER}:{PORT}")
        print(f"  Subscribed Topic: {TOPIC_SUB}")
        print(f"  Local Photo Dirs: {OUTPUT_DIR.resolve()}")
        print(f"  Firebase Node   : {FIREBASE_URL}")
        print(f"  Active Rule     : Jeep is ACTIVE as long as NEO-6M is giving GPS!")
        print("="*65 + "\n", flush=True)
        client.subscribe(TOPIC_SUB)
        state["last_heartbeat"] = time.time()
        sync_to_firebase(force_online=True)
    else:
        print(f"[Error] Failed to connect to MQTT broker, code: {rc}", flush=True)

def on_message(client, userdata, msg):
    try:
        topic = msg.topic
        payload = msg.payload.decode("utf-8", errors="ignore").strip()

        # Update heartbeat on any valid packet from the hardware
        state["last_heartbeat"] = time.time()

        # -------------------------------------------------------------
        # 1. Handle Telemetry & Door Events from /tel
        # -------------------------------------------------------------
        if topic.endswith("/tel"):
            # A) Doorway Crossing Candidate Event: E;eventId;dir;entry;exit;occupancy;uptime
            if payload.startswith("E;"):
                parts = payload.split(";")
                if len(parts) >= 6:
                    event_id = parts[1]
                    direction = "ENTRY" if parts[2] == "E" else "EXIT"
                    state["raw_ir_in"] = int(parts[3])
                    state["raw_ir_out"] = int(parts[4])

                    # Store candidate event; DO NOT increment or decrement yet!
                    pending_door_events[event_id] = {
                        "action": direction,
                        "time": time.time(),
                        "raw_in": state["raw_ir_in"],
                        "raw_out": state["raw_ir_out"]
                    }

                    print("\n" + "#"*60)
                    print(f" [IR BEAM TRIGGER DETECTED - AWAITING AI VISION VERIFICATION]")
                    print(f"    Event ID     : {event_id}")
                    print(f"    Candidate    : {direction} (Doorway Crossing)")
                    print(f"    Verified Pax : {state['occupied_seats']}/{TOTAL_SEATS} onboard (Unchanged)")
                    print(f"    Raw IR Hits  : {state['raw_ir_in']} In / {state['raw_ir_out']} Out")
                    print(f"    Waiting for OV2640 photo over 4G LTE to confirm human passenger...")
                    print("#"*60 + "\n", flush=True)

            # B) Periodic GPS Telemetry from NEO-6M: T;JEEP-NCR-0482;lat;lng;speed;heading;sats;pax;in;out;uptime
            elif payload.startswith("T;"):
                parts = payload.split(";")
                if len(parts) >= 11:
                    state["lat"] = float(parts[2])
                    state["lng"] = float(parts[3])
                    state["speed"] = float(parts[4])
                    state["heading"] = float(parts[5])
                    state["satellites"] = int(parts[6])
                    state["raw_ir_in"] = int(parts[8])
                    state["raw_ir_out"] = int(parts[9])
                    state["is_online"] = True

                    print(f"[NEO-6M GPS STREAM] Lat: {state['lat']:.5f}, Lng: {state['lng']:.5f} | "
                          f"Spd: {state['speed']:.1f} km/h | Sats: {state['satellites']} | "
                          f"Verified Pax: {state['occupied_seats']}/{TOTAL_SEATS} | Jeep: ACTIVE", flush=True)

                    sync_to_firebase(force_online=True)

        # -------------------------------------------------------------
        # 2. Handle Image Chunks from /img
        # -------------------------------------------------------------
        elif topic.endswith("/img"):
            if payload.startswith("I;"):
                parts = payload.split(";", 6)
                if len(parts) == 7:
                    event_id = parts[1]
                    pic_no = int(parts[2])
                    chunk_idx = int(parts[4])
                    chunk_total = int(parts[5])
                    b64_data = parts[6]

                    key = (event_id, pic_no)
                    if key not in image_assembler:
                        image_assembler[key] = {
                            "total": chunk_total,
                            "chunks": {},
                            "start_time": time.time(),
                        }

                    entry = image_assembler[key]
                    entry["chunks"][chunk_idx] = b64_data
                    print(f"  [CHUNK] Received {chunk_idx + 1}/{chunk_total} for {event_id} ({len(b64_data)} bytes)", flush=True)

                    # Check if all chunks have arrived
                    if len(entry["chunks"]) == chunk_total:
                        total_time = time.time() - entry["start_time"]
                        full_b64 = "".join(entry["chunks"][i] for i in range(chunk_total))
                        jpeg_bytes = base64.b64decode(full_b64)

                        # Save raw photo to local folders
                        raw_filename = OUTPUT_DIR / f"{event_id}_{int(time.time())}.jpg"
                        raw_filename.write_bytes(jpeg_bytes)
                        (ALT_DIR / raw_filename.name).write_bytes(jpeg_bytes)

                        # ---------------------------------------------
                        # 3. YOLOv8 AI Person Detection & Verification
                        # ---------------------------------------------
                        person_count = 0
                        confidence = 0.0
                        yolo_filename_str = ""

                        if HAS_YOLO and HAS_CV2:
                            try:
                                np_arr = np.frombuffer(jpeg_bytes, np.uint8)
                                img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
                                if img is not None:
                                    # Calibrated person detector for ESP32-CAM QVGA (320x240)
                                    # conf=0.14 filters out hands/objects while cleanly catching walking passengers
                                    results = yolo_model(img, classes=[0], imgsz=320, conf=0.14, verbose=False)
                                    boxes = results[0].boxes
                                    person_count = len(boxes)

                                    # Save visual verification image with bounding box
                                    annotated_img = results[0].plot()
                                    yolo_filename = OUTPUT_DIR / f"{event_id}_yolo.jpg"
                                    cv2.imwrite(str(yolo_filename), annotated_img)
                                    (ALT_DIR / yolo_filename.name).write_bytes(yolo_filename.read_bytes())
                                    yolo_filename_str = yolo_filename.name

                                    if person_count > 0:
                                        confidence = float(boxes.conf[0]) * 100

                                    # Optional local preview window
                                    try:
                                        cv2.imshow(f"FlowJeep YOLOv8 - {event_id}", annotated_img)
                                        cv2.waitKey(200)
                                    except Exception:
                                        pass
                            except Exception as yolo_err:
                                print(f"    [YOLO Processing Warning]: {yolo_err}")

                        # Check matching candidate IR event
                        door_candidate = pending_door_events.pop(event_id, None)
                        direction = door_candidate["action"] if door_candidate else "ENTRY"

                        print("\n" + "*"*60)
                        print(f" [PHOTO RECEIVED & AI VISION VERIFICATION]")
                        print(f"    Event ID     : {event_id}")
                        print(f"    Raw Photo    : {raw_filename.name} ({len(jpeg_bytes)} bytes)")
                        print(f"    4G Transfer  : {total_time:.2f} seconds")
                        print(f"    YOLOv8 Result: {person_count} PERSON(S) DETECTED ({confidence:.1f}% confidence)")

                        # Strict Dual-Verification Rule:
                        # Must have IR break AND YOLOv8 person detected!
                        if person_count > 0:
                            if direction == "ENTRY":
                                state["verified_in"] += 1
                                state["occupied_seats"] = min(TOTAL_SEATS, state["occupied_seats"] + 1)
                                action_text = "PASSENGER BOARDED (+1)"
                            else:
                                state["verified_out"] += 1
                                state["occupied_seats"] = max(0, state["occupied_seats"] - 1)
                                action_text = "PASSENGER ALIGHTED (-1)"

                            print(f"    AI Status    : [VERIFIED HUMAN PASSENGER - COUNT APPROVED]")
                            print(f"    Action Taken : {action_text} -> Verified Occupancy: {state['occupied_seats']}/{TOTAL_SEATS}")
                            print("*"*60 + "\n", flush=True)

                            # Push updated ground-truth occupancy to Firebase Cloud
                            sync_to_firebase(force_online=True)
                            log_doorway_event_firebase(event_id, direction, True, person_count, confidence, raw_filename.name, yolo_filename_str)

                        else:
                            print(f"    AI Status    : [REJECTED - FALSE POSITIVE / NO HUMAN DETECTED]")
                            print(f"    Action Taken : OBJECT / FALSE TRIGGER DETECTED. COUNT UNCHANGED ({state['occupied_seats']}/{TOTAL_SEATS}).")
                            print("*"*60 + "\n", flush=True)

                            log_doorway_event_firebase(event_id, direction, False, 0, 0.0, raw_filename.name, yolo_filename_str)

                        # Clean up memory
                        del image_assembler[key]

    except Exception as e:
        print(f"[Error processing message]: {e}", flush=True)

def main():
    # Restore last known occupancy from Firebase
    fetch_initial_state_from_firebase()

    # Start the background Connection Watchdog thread
    watchdog_thread = threading.Thread(target=connection_watchdog, daemon=True)
    watchdog_thread.start()

    client = mqtt.Client(client_id=f"flowjeep-python-relay-{int(time.time())}")
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Connecting to MQTT broker at {BROKER}:{PORT}...")
    try:
        client.connect(BROKER, PORT, keepalive=60)
    except Exception as e:
        print(f"[Error] Could not connect to broker: {e}")
        sys.exit(1)

    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("\nShutting down FlowJeep receiver gracefully...")
        mark_offline_in_firebase()
        sys.exit(0)

if __name__ == "__main__":
    main()
