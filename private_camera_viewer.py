"""
FlowJeep - Private Camera Vision Monitor (Confidential Local Tool)
===================================================================
PURPOSE:
Provides direct, isolated access to what the vehicle camera sees for the developer/researcher.
This tool is STRICTLY PRIVATE, runs locally on port 8088 (127.0.0.1), and is NOT
integrated into the public FlowJeep commuter or operator websites.

SOURCES SUPPORTED:
1. ESP32-CAM Wi-Fi Stream (e.g. http://192.168.100.173:81/stream)
2. Local USB / PC Webcam (Device 0 or 1)
3. 4G LTE Air780E Cellular Snapshots (reads latest from received_photos/)

FEATURES:
- Live MJPEG video stream at http://127.0.0.1:8088
- Real-time toggle: Raw Camera Lens View vs. YOLOv8 AI Person Detection
- One-click snapshot save to camera_snapshots/
- Optional native Windows desktop window (--desktop flag)
"""

import os
import sys
import time
import glob
import base64
import argparse
import threading
from pathlib import Path
from typing import Optional, Tuple

import cv2
import numpy as np
from flask import Flask, Response, render_template_string, jsonify, request, send_file

# Initialize paths
BASE_DIR = Path(__file__).resolve().parent
SNAPSHOTS_DIR = BASE_DIR / "camera_snapshots"
RECEIVED_PHOTOS_DIR = BASE_DIR / "received_photos"
SNAPSHOTS_DIR.mkdir(parents=True, exist_ok=True)
RECEIVED_PHOTOS_DIR.mkdir(parents=True, exist_ok=True)

# Try loading YOLOv8
yolo_model = None
try:
    from ultralytics import YOLO
    model_path = BASE_DIR / "backend" / "camera_vision" / "yolov8n.pt"
    if not model_path.exists():
        model_path = BASE_DIR / "backend" / "flask_api" / "yolov8n.pt"
    if not model_path.exists():
        model_path = "yolov8n.pt"
    yolo_model = YOLO(str(model_path))
    print(f"[YOLOv8] Loaded person detection model: {model_path}")
except Exception as e:
    print(f"[YOLOv8 Note] Detection model not loaded ({e}); running raw video mode.")

# Global state
app_state = {
    "source_type": "esp32",          # "esp32", "webcam", "cellular_photos"
    "esp32_ip": "192.168.100.173",
    "webcam_index": 0,
    "ai_overlay": True,
    "confidence_threshold": 0.25,
    "last_person_count": 0,
    "last_fps": 0.0,
    "current_resolution": "640x480",
    "is_connected": False,
    "last_frame_bytes": None,
    "last_frame_annotated": None,
}

state_lock = threading.Lock()
current_cap = None
cap_thread = None
stop_thread = threading.Event()
latest_raw_frame = None

def get_current_source():
    with state_lock:
        st = app_state["source_type"]
        if st == "esp32":
            return f"http://{app_state['esp32_ip']}:81/stream"
        elif st == "webcam":
            return int(app_state["webcam_index"])
        else:
            return "cellular_photos"

def frame_grabber_loop():
    """Background thread that continuously captures newest frames to prevent buffer latency."""
    global latest_raw_frame, current_cap
    prev_source = None
    fps_timer = time.time()
    frames_count = 0

    while not stop_thread.is_set():
        src = get_current_source()

        # Handle 4G Cellular Photos folder mode
        if src == "cellular_photos":
            if current_cap is not None:
                current_cap.release()
                current_cap = None

            # Find latest photo in received_photos
            photos = sorted(glob.glob(str(RECEIVED_PHOTOS_DIR / "*.jpg")), key=os.path.getmtime, reverse=True)
            if not photos:
                alt = BASE_DIR / "recieved_photos"
                photos = sorted(glob.glob(str(alt / "*.jpg")), key=os.path.getmtime, reverse=True)

            if photos:
                img = cv2.imread(photos[0])
                if img is not None:
                    with state_lock:
                        latest_raw_frame = img.copy()
                        app_state["is_connected"] = True
                        app_state["current_resolution"] = f"{img.shape[1]}x{img.shape[0]}"
            else:
                # Placeholder frame
                ph = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(ph, "WAITING FOR 4G LTE AIR780E SNAPSHOTS...", (50, 230),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 165, 255), 2)
                cv2.putText(ph, "Folder: received_photos/ (Empty)", (50, 265),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 180, 180), 1)
                with state_lock:
                    latest_raw_frame = ph
                    app_state["is_connected"] = False
            time.sleep(0.5)
            continue

        # Handle Live Video Stream (ESP32-CAM MJPEG or USB Webcam)
        if current_cap is None or src != prev_source:
            if current_cap is not None:
                current_cap.release()
            print(f"[Camera Viewer] Opening source: {src} ...")
            if isinstance(src, int):
                cap = cv2.VideoCapture(src, cv2.CAP_DSHOW)
                if not cap.isOpened():
                    cap.release()
                    cap = cv2.VideoCapture(src)
            else:
                cap = cv2.VideoCapture(src)

            if cap.isOpened():
                current_cap = cap
                prev_source = src
                with state_lock:
                    app_state["is_connected"] = True
                print(f"[Camera Viewer] Connected successfully to {src}!")
            else:
                cap.release()
                current_cap = None
                with state_lock:
                    app_state["is_connected"] = False
                # Generate 'Reconnecting' placeholder
                ph = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(ph, f"SEARCHING CAMERA SOURCE: {src}", (40, 220),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 255), 2)
                cv2.putText(ph, "Ensure ESP32-CAM is powered and on same Wi-Fi,", (40, 255),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
                cv2.putText(ph, "or switch to USB Webcam / 4G Photos in the dashboard below.", (40, 280),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
                with state_lock:
                    latest_raw_frame = ph
                time.sleep(2.0)
                continue

        # Grab live frame
        ret, frame = current_cap.read()
        if ret and frame is not None:
            frames_count += 1
            now = time.time()
            if now - fps_timer >= 1.0:
                with state_lock:
                    app_state["last_fps"] = round(frames_count / (now - fps_timer), 1)
                frames_count = 0
                fps_timer = now

            with state_lock:
                latest_raw_frame = frame.copy()
                app_state["is_connected"] = True
                app_state["current_resolution"] = f"{frame.shape[1]}x{frame.shape[0]}"
        else:
            with state_lock:
                app_state["is_connected"] = False
            if current_cap is not None:
                current_cap.release()
                current_cap = None
            time.sleep(1.0)

def process_frame_for_display(raw_frame: np.ndarray, apply_ai: bool, conf: float) -> Tuple[np.ndarray, int]:
    """Applies YOLOv8 bounding boxes and HUD watermark if AI mode is enabled."""
    if raw_frame is None:
        raw_frame = np.zeros((480, 640, 3), dtype=np.uint8)

    disp = raw_frame.copy()
    count = 0

    if apply_ai and yolo_model is not None:
        try:
            # Detect persons only (classes=[0])
            results = yolo_model(disp, classes=[0], conf=conf, imgsz=320, verbose=False)
            boxes = results[0].boxes
            count = len(boxes)

            # Draw green bounding boxes for detected passengers
            for b in boxes:
                xyxy = b.xyxy[0].cpu().numpy().astype(int)
                score = float(b.conf[0])
                cv2.rectangle(disp, (xyxy[0], xyxy[1]), (xyxy[2], xyxy[3]), (0, 255, 0), 2)
                label = f"Passenger {score*100:.0f}%"
                cv2.putText(disp, label, (xyxy[0], max(15, xyxy[1] - 8)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1, cv2.LINE_AA)
        except Exception as e:
            cv2.putText(disp, f"YOLO Error: {e}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 1)

    # Add HUD status bar overlay on bottom
    h, w = disp.shape[:2]
    overlay = disp.copy()
    cv2.rectangle(overlay, (0, h - 35), (w, h), (15, 23, 42), -1)
    disp = cv2.addWeighted(overlay, 0.75, disp, 0.25, 0)

    mode_str = f"AI YOLOv8 ON ({count} detected)" if apply_ai else "RAW LENS VIEW (AI OFF)"
    cv2.putText(disp, mode_str, (12, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 215, 255) if apply_ai else (255, 255, 255), 1, cv2.LINE_AA)

    watermark = "CONFIDENTIAL FEED • NOT INTEGRATED TO WEBSITE"
    cv2.putText(disp, watermark, (w - 380, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (148, 163, 184), 1, cv2.LINE_AA)

    return disp, count

# ---------------------------------------------------------------------------
# Flask Private Server
# ---------------------------------------------------------------------------
flask_app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>FlowJeep Camera Vision — Private Developer Monitor</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    @keyframes pulseGlow {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }
    .pulse-live { animation: pulseGlow 1.8s infinite; }
  </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen flex flex-col font-sans antialiased select-none">

  <!-- Top Secure Banner -->
  <header class="w-full bg-slate-900/90 border-b border-slate-800 px-6 py-3.5 flex items-center justify-between shadow-lg">
    <div class="flex items-center space-x-3">
      <div class="w-8 h-8 rounded-xl bg-[#800020] flex items-center justify-center font-black text-white text-sm shadow-md">
        FJ
      </div>
      <div>
        <div class="flex items-center space-x-2">
          <h1 class="text-sm font-extrabold tracking-wide text-white uppercase">FlowJeep Camera Vision Monitor</h1>
          <span class="px-2 py-0.5 text-[10px] font-bold rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">
            CONFIDENTIAL • PRIVATE ONLY
          </span>
        </div>
        <p class="text-[11px] text-slate-400">Isolated Diagnostic Feed • Not exposed to public commuter or operator website</p>
      </div>
    </div>

    <div class="flex items-center space-x-4">
      <div class="flex items-center space-x-2 text-xs">
        <span class="w-2.5 h-2.5 rounded-full {{ 'bg-emerald-500 pulse-live' if state.is_connected else 'bg-rose-500' }}"></span>
        <span class="font-bold text-slate-300">{{ 'ONLINE (STREAMING)' if state.is_connected else 'RECONNECTING / STANDBY' }}</span>
      </div>
      <div class="text-[11px] font-mono px-3 py-1 bg-slate-800/80 rounded-lg border border-slate-700 text-slate-300">
        127.0.0.1:8088
      </div>
    </div>
  </header>

  <!-- Main View Area -->
  <main class="flex-1 max-w-6xl w-full mx-auto p-6 grid grid-cols-1 lg:grid-cols-3 gap-6">

    <!-- Left 2 Cols: Live Video Player -->
    <section class="lg:col-span-2 flex flex-col space-y-4">
      <div class="relative bg-black rounded-2xl overflow-hidden border border-slate-800 shadow-2xl aspect-[4/3] flex items-center justify-center group">
        <!-- Live Stream IMG -->
        <img id="cameraStream" src="/video_feed" alt="Live Camera Feed" class="w-full h-full object-contain">

        <!-- Top-left Stream Info Badge -->
        <div class="absolute top-4 left-4 flex items-center space-x-2 bg-slate-900/80 backdrop-blur-md px-3 py-1.5 rounded-xl border border-slate-700/80 text-xs shadow-md">
          <span class="font-bold text-white uppercase tracking-wider text-[11px]">Source: {{ state.source_type | upper }}</span>
          <span class="text-slate-500">•</span>
          <span class="font-mono text-emerald-400 font-bold" id="fpsDisplay">{{ state.last_fps }} FPS</span>
          <span class="text-slate-500">•</span>
          <span class="font-mono text-slate-300" id="resDisplay">{{ state.current_resolution }}</span>
        </div>

        <!-- Top-right Quick Mode Indicator -->
        <div class="absolute top-4 right-4 bg-slate-900/80 backdrop-blur-md px-3 py-1.5 rounded-xl border border-slate-700/80 text-xs">
          <span class="font-bold {{ 'text-cyan-400' if state.ai_overlay else 'text-slate-400' }}" id="aiIndicator">
            {{ 'AI YOLOv8 ACTIVE' if state.ai_overlay else 'RAW LENS FEED' }}
          </span>
        </div>
      </div>

      <!-- Action Buttons Bar -->
      <div class="flex items-center justify-between bg-slate-900/70 p-3.5 rounded-2xl border border-slate-800">
        <div class="flex items-center space-x-3">
          <!-- Toggle AI Overlay -->
          <button onclick="toggleAI()" id="toggleAiBtn"
            class="px-4 py-2 rounded-xl text-xs font-bold transition-all cursor-pointer {{ 'bg-cyan-600 hover:bg-cyan-500 text-white shadow-md' if state.ai_overlay else 'bg-slate-800 hover:bg-slate-700 text-slate-300' }}">
            {{ 'Disable AI Bounding Boxes' if state.ai_overlay else 'Enable YOLOv8 AI Overlay' }}
          </button>

          <!-- Snapshot Button -->
          <button onclick="takeSnapshot()"
            class="px-4 py-2 rounded-xl text-xs font-bold bg-[#800020] hover:bg-[#990026] text-white shadow-md transition-all cursor-pointer flex items-center space-x-1.5">
            <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 20 20"><path d="M4 5a2 2 0 00-2 2v8a2 2 0 002 2h12a2 2 0 002-2V7a2 2 0 00-2-2h-1.586a1 1 0 01-.707-.293l-1.121-1.121A2 2 0 0011.172 3H8.828a2 2 0 00-1.414.586L6.293 4.707A1 1 0 015.586 5H4zm6 9a3 3 0 100-6 3 3 0 000 6z"/></svg>
            <span>Capture Frame</span>
          </button>
        </div>

        <span id="toastMsg" class="text-xs font-medium text-emerald-400 transition-opacity opacity-0"></span>
      </div>
    </section>

    <!-- Right Col: Controls & Calibration Panel -->
    <aside class="flex flex-col space-y-5">

      <!-- 1. Source Selection Card -->
      <div class="bg-slate-900/70 p-5 rounded-2xl border border-slate-800 shadow-md space-y-4">
        <h2 class="text-xs font-extrabold uppercase tracking-wider text-slate-400 flex items-center justify-between">
          <span>Camera Input Source</span>
          <span class="w-2 h-2 rounded-full bg-cyan-400"></span>
        </h2>

        <form action="/set_source" method="POST" class="space-y-3">
          <!-- Source radio options -->
          <div class="space-y-2">
            <label class="flex items-center space-x-2.5 p-2.5 rounded-xl border border-slate-800 hover:bg-slate-800/50 cursor-pointer">
              <input type="radio" name="source_type" value="esp32" {{ 'checked' if state.source_type == 'esp32' else '' }} onchange="this.form.submit()" class="text-[#800020]">
              <span class="text-xs font-bold text-slate-200">ESP32-CAM (Wi-Fi Stream)</span>
            </label>

            <!-- ESP32 IP Config input (visible if selected) -->
            {% if state.source_type == 'esp32' %}
            <div class="pl-6 pt-1 pb-2">
              <label class="block text-[11px] text-slate-400 mb-1">ESP32 Stream IP Address:</label>
              <div class="flex space-x-2">
                <input type="text" name="esp32_ip" value="{{ state.esp32_ip }}"
                  class="flex-1 bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none">
                <button type="submit" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-xs font-bold rounded-lg border border-slate-600">Save</button>
              </div>
              <p class="text-[10px] text-slate-500 mt-1">Full URL: http://{{ state.esp32_ip }}:81/stream</p>
            </div>
            {% endif %}

            <label class="flex items-center space-x-2.5 p-2.5 rounded-xl border border-slate-800 hover:bg-slate-800/50 cursor-pointer">
              <input type="radio" name="source_type" value="webcam" {{ 'checked' if state.source_type == 'webcam' else '' }} onchange="this.form.submit()" class="text-[#800020]">
              <span class="text-xs font-bold text-slate-200">Local USB / Laptop Webcam (0)</span>
            </label>

            <label class="flex items-center space-x-2.5 p-2.5 rounded-xl border border-slate-800 hover:bg-slate-800/50 cursor-pointer">
              <input type="radio" name="source_type" value="cellular_photos" {{ 'checked' if state.source_type == 'cellular_photos' else '' }} onchange="this.form.submit()" class="text-[#800020]">
              <span class="text-xs font-bold text-slate-200">4G LTE Cellular Snapshots (Air780E)</span>
            </label>
          </div>
        </form>
      </div>

      <!-- 2. AI Confidence Settings -->
      <div class="bg-slate-900/70 p-5 rounded-2xl border border-slate-800 shadow-md space-y-3">
        <h2 class="text-xs font-extrabold uppercase tracking-wider text-slate-400">
          AI Person Threshold
        </h2>
        <div class="flex items-center justify-between text-xs">
          <span class="text-slate-400">Confidence Cutoff:</span>
          <span class="font-mono font-bold text-cyan-400" id="confValue">{{ (state.confidence_threshold * 100) | int }}%</span>
        </div>
        <input type="range" min="10" max="90" step="5" value="{{ (state.confidence_threshold * 100) | int }}"
          oninput="updateConf(this.value)"
          class="w-full accent-cyan-500 cursor-pointer">
        <p class="text-[10px] text-slate-500 leading-tight">Lower value catches occluded passengers; higher value prevents false triggers.</p>
      </div>

      <!-- 3. Saved Snapshots Quick Access -->
      <div class="bg-slate-900/70 p-5 rounded-2xl border border-slate-800 shadow-md space-y-3 flex-1">
        <h2 class="text-xs font-extrabold uppercase tracking-wider text-slate-400 flex items-center justify-between">
          <span>Recent Captures</span>
          <a href="/snapshots" target="_blank" class="text-[11px] text-cyan-400 hover:underline">Folder</a>
        </h2>
        <div id="snapshotsList" class="space-y-1.5 max-h-48 overflow-y-auto pr-1">
          <p class="text-xs text-slate-500 italic">No frames captured this session yet.</p>
        </div>
      </div>

    </aside>
  </main>

  <!-- Script for AJAX Actions -->
  <script>
    async function toggleAI() {
      const res = await fetch('/toggle_ai', { method: 'POST' });
      const data = await res.json();
      const btn = document.getElementById('toggleAiBtn');
      const ind = document.getElementById('aiIndicator');
      if (data.ai_overlay) {
        btn.innerText = 'Disable AI Bounding Boxes';
        btn.className = 'px-4 py-2 rounded-xl text-xs font-bold transition-all cursor-pointer bg-cyan-600 hover:bg-cyan-500 text-white shadow-md';
        ind.innerText = 'AI YOLOv8 ACTIVE';
        ind.className = 'font-bold text-cyan-400';
      } else {
        btn.innerText = 'Enable YOLOv8 AI Overlay';
        btn.className = 'px-4 py-2 rounded-xl text-xs font-bold transition-all cursor-pointer bg-slate-800 hover:bg-slate-700 text-slate-300';
        ind.innerText = 'RAW LENS FEED';
        ind.className = 'font-bold text-slate-400';
      }
      showToast('Vision filter toggled');
    }

    async function takeSnapshot() {
      const res = await fetch('/capture', { method: 'POST' });
      const data = await res.json();
      if (data.status === 'success') {
        showToast('Snapshot saved to ' + data.filename);
        updateSnapshotsList(data.filename);
      }
    }

    async function updateConf(val) {
      document.getElementById('confValue').innerText = val + '%';
      await fetch('/set_confidence', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ conf: parseFloat(val) / 100.0 })
      });
    }

    function showToast(msg) {
      const t = document.getElementById('toastMsg');
      t.innerText = msg;
      t.style.opacity = '1';
      setTimeout(() => { t.style.opacity = '0'; }, 3000);
    }

    function updateSnapshotsList(fname) {
      const el = document.getElementById('snapshotsList');
      const item = document.createElement('div');
      item.className = 'text-xs text-slate-300 bg-slate-800/60 p-2 rounded-lg flex items-center justify-between';
      item.innerHTML = `<span class="truncate max-w-[170px]">${fname}</span><a href="/download_snapshot/${fname}" class="text-cyan-400 font-bold hover:underline">View</a>`;
      el.prepend(item);
    }

    // Refresh telemetry stats every 2 seconds
    setInterval(async () => {
      try {
        const res = await fetch('/api/stats');
        const data = await res.json();
        document.getElementById('fpsDisplay').innerText = data.fps + ' FPS';
        document.getElementById('resDisplay').innerText = data.resolution;
      } catch (e) {}
    }, 2000);
  </script>
</body>
</html>
"""

@flask_app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE, state=app_state)

def generate_mjpeg_stream():
    """Generates continuous multipart JPEG stream for the browser player."""
    while True:
        with state_lock:
            frame = latest_raw_frame
            apply_ai = app_state["ai_overlay"]
            conf = app_state["confidence_threshold"]

        if frame is not None:
            processed_frame, count = process_frame_for_display(frame, apply_ai, conf)
            with state_lock:
                app_state["last_person_count"] = count

            ret, buffer = cv2.imencode(".jpg", processed_frame, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
            if ret:
                frame_bytes = buffer.tobytes()
                yield (b"--frame\r\n"
                       b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n")
        time.sleep(0.033)  # ~30 FPS

@flask_app.route("/video_feed")
def video_feed():
    return Response(generate_mjpeg_stream(), mimetype="multipart/x-mixed-replace; boundary=frame")

@flask_app.route("/toggle_ai", methods=["POST"])
def toggle_ai():
    with state_lock:
        app_state["ai_overlay"] = not app_state["ai_overlay"]
        val = app_state["ai_overlay"]
    return jsonify({"status": "success", "ai_overlay": val})

@flask_app.route("/set_source", methods=["POST"])
def set_source():
    new_source = request.form.get("source_type", "esp32")
    esp32_ip = request.form.get("esp32_ip", app_state["esp32_ip"]).strip()
    with state_lock:
        app_state["source_type"] = new_source
        app_state["esp32_ip"] = esp32_ip
    return Response('<script>window.location.href="/";</script>', mimetype="text/html")

@flask_app.route("/set_confidence", methods=["POST"])
def set_confidence():
    data = request.get_json(silent=True) or {}
    conf = float(data.get("conf", 0.25))
    with state_lock:
        app_state["confidence_threshold"] = max(0.05, min(0.95, conf))
    return jsonify({"status": "success", "confidence": conf})

@flask_app.route("/capture", methods=["POST"])
def capture():
    with state_lock:
        frame = latest_raw_frame
        apply_ai = app_state["ai_overlay"]
        conf = app_state["confidence_threshold"]

    if frame is not None:
        processed_frame, _ = process_frame_for_display(frame, apply_ai, conf)
        filename = f"capture_{int(time.time())}.jpg"
        filepath = SNAPSHOTS_DIR / filename
        cv2.imwrite(str(filepath), processed_frame)
        return jsonify({"status": "success", "filename": filename})
    return jsonify({"status": "error", "message": "No frame available"}), 400

@flask_app.route("/download_snapshot/<filename>")
def download_snapshot(filename):
    path = SNAPSHOTS_DIR / filename
    if path.exists():
        return send_file(str(path), mimetype="image/jpeg")
    return "File not found", 404

@flask_app.route("/api/stats")
def api_stats():
    with state_lock:
        return jsonify({
            "fps": app_state["last_fps"],
            "resolution": app_state["current_resolution"],
            "is_connected": app_state["is_connected"],
            "person_count": app_state["last_person_count"],
            "source": app_state["source_type"]
        })

def run_desktop_window():
    """Optional native OpenCV desktop window for users who prefer a pop-up window."""
    cv2.namedWindow("FlowJeep Private Camera View (Press Q to exit)", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("FlowJeep Private Camera View (Press Q to exit)", 800, 600)

    while not stop_thread.is_set():
        with state_lock:
            frame = latest_raw_frame
            apply_ai = app_state["ai_overlay"]
            conf = app_state["confidence_threshold"]

        if frame is not None:
            disp, _ = process_frame_for_display(frame, apply_ai, conf)
            cv2.imshow("FlowJeep Private Camera View (Press Q to exit)", disp)

        key = cv2.waitKey(30) & 0xFF
        if key == ord('q'):
            stop_thread.set()
            break
        elif key == ord('t'):
            with state_lock:
                app_state["ai_overlay"] = not app_state["ai_overlay"]
        elif key == ord('s') and frame is not None:
            fn = f"desktop_snap_{int(time.time())}.jpg"
            cv2.imwrite(str(SNAPSHOTS_DIR / fn), frame)
            print(f"[Snapshot] Saved to {SNAPSHOTS_DIR / fn}")

    cv2.destroyAllWindows()

def main():
    parser = argparse.ArgumentParser(description="FlowJeep Private Camera Vision Monitor")
    parser.add_argument("--port", type=int, default=8088, help="Private web port (default: 8088)")
    parser.add_argument("--desktop", action="store_true", help="Also open a native OpenCV desktop pop-up window")
    parser.add_argument("--source", type=str, default="esp32", choices=["esp32", "webcam", "cellular_photos"])
    parser.add_argument("--ip", type=str, default="192.168.100.173", help="ESP32-CAM IP address")
    args = parser.parse_args()

    app_state["source_type"] = args.source
    app_state["esp32_ip"] = args.ip

    print("="*70)
    print("      FLOWJEEP PRIVATE CAMERA VISION MONITOR (CONFIDENTIAL)")
    print("="*70)
    print(f"  * Local Web Viewer  : http://127.0.0.1:{args.port}")
    print(f"  * Camera Source     : {args.source.upper()}")
    if args.source == "esp32":
        print(f"  * ESP32-CAM URL     : http://{args.ip}:81/stream")
    print(f"  * Snapshot Storage  : {SNAPSHOTS_DIR}")
    print("  * Access Policy     : STRICTLY LOCAL / NOT INTEGRATED INTO WEBSITE")
    print("="*70)

    # Start frame grabber thread
    global cap_thread
    cap_thread = threading.Thread(target=frame_grabber_loop, name="camera-grabber", daemon=True)
    cap_thread.start()

    # If desktop flag is requested, launch in a separate thread
    if args.desktop:
        win_thread = threading.Thread(target=run_desktop_window, name="desktop-window", daemon=True)
        win_thread.start()

    # Run private Flask web server
    try:
        flask_app.run(host="127.0.0.1", port=args.port, debug=False, use_reloader=False)
    except KeyboardInterrupt:
        stop_thread.set()
        print("\n[Private Camera Viewer] Shutting down.")

if __name__ == "__main__":
    main()
