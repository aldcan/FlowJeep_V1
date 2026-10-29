# -*- coding: utf-8 -*-
"""
generate_hw_sw_gantt_80_plus_final.py

Generates the minimal FlowJeep Gantt Chart based on the user's explicit clarifications:
1. Title: Gantt Chart (80%+)
2. Includes ONLY completed Hardware and Software modules (100% done, no post-defense tasks).
3. Staggers all timeline bars chronologically in a clean waterfall cascade across Weeks 1 to 10
   leading up to Defense Week at W10 (zero clumping / horizontal clashing).
4. Generous 28px vertical gaps (52px row height), zero vertical overlap.
5. All 100% badges are 100% visible and aligned.
6. 4 Clean Categories in Legend:
   🟢 HARDWARE
   🔵 EMBEDDED FIRMWARE
   🟣 SOFTWARE & AI
   🟠 BENCH INTEGRATION
"""

import os
import subprocess
import shutil

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FlowJeep Technical Gantt Chart (80%+)</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Montserrat:ital,wght@0,700;0,800;0,900;1,600;1,700&display=swap');

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      width: 1920px;
      height: 1080px;
      background-color: #F7EFEB;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      overflow: hidden;
      position: relative;
    }

    /* Left Side Accent Stripes (PUP/Engineering Theme) */
    .left-stripes {
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      display: flex;
      width: 64px;
      z-index: 10;
    }
    .stripe-maroon { width: 30px; height: 100%; background-color: #721217; }
    .stripe-white  { width: 11px; height: 100%; background-color: #FFFFFF; }
    .stripe-orange { width: 11px; height: 100%; background-color: #F18B14; }
    .stripe-yellow { width: 12px; height: 100%; background-color: #FDC010; }

    /* Top Right Circular Seal Logo */
    .top-logo {
      position: absolute;
      top: 0;
      right: 0;
      width: 110px;
      height: 110px;
      z-index: 10;
    }
    .top-logo img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }

    /* Main Title */
    .chart-title {
      position: absolute;
      left: 105px;
      top: 36px;
      font-family: 'Montserrat', sans-serif;
      font-size: 58px;
      font-weight: 900;
      color: #111111;
      letter-spacing: -1px;
      text-shadow: 2px 4px 6px rgba(0, 0, 0, 0.18);
    }

    /* Card Frame Box */
    .card-box {
      position: absolute;
      left: 520px;
      top: 124px;
      width: 1300px;
      height: 870px;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 24px;
      z-index: 1;
      box-shadow: 0 4px 15px rgba(0,0,0,0.03);
    }

    /* Legend Row inside Card */
    .legend-row {
      position: absolute;
      top: 18px;
      left: 0;
      right: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 46px;
      height: 36px;
      z-index: 4;
    }

    .legend-item {
      display: flex;
      align-items: center;
      gap: 9px;
      font-size: 15.5px;
      font-weight: 700;
      color: #222222;
      letter-spacing: 0.6px;
      text-transform: uppercase;
    }

    .legend-dot {
      width: 17px;
      height: 17px;
      border-radius: 50%;
      border: 1.8px solid rgba(0, 0, 0, 0.45);
    }
    .dot-hw  { background-color: #2E7D32; }
    .dot-fw  { background-color: #1976D2; }
    .dot-sw  { background-color: #7B1FA2; }
    .dot-int { background-color: #E65100; }

    /* Vertical Dashed Grid Lines (20 Weeks) */
    .grid-lines {
      position: absolute;
      top: 72px;
      left: 45px;
      width: 1210px;
      height: 720px;
      display: flex;
      pointer-events: none;
      z-index: 2;
    }

    .grid-col {
      flex: 1;
      border-right: 1.5px dashed #D6CEC1;
      height: 100%;
    }
    .grid-col:first-child {
      border-left: 1.5px dashed #D6CEC1;
    }

    /* Defense Week Pillar (Across Week 10: 45% - 50%) */
    .defense-pillar {
      position: absolute;
      top: 72px;
      left: calc(45px + 45%);
      width: calc(1210px * 0.05);
      height: 720px;
      background-color: rgba(255, 216, 222, 0.88);
      border-left: 1.2px dashed #E598A4;
      border-right: 1.2px dashed #E598A4;
      z-index: 2;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .defense-pillar-title {
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      font-family: 'Inter', sans-serif;
      font-size: 15px;
      font-weight: 800;
      letter-spacing: 3px;
      color: #6C1520;
      white-space: nowrap;
    }

    /* Weeks Bottom Axis */
    .weeks-axis {
      position: absolute;
      bottom: -46px;
      left: 45px;
      width: 1210px;
      display: flex;
      z-index: 4;
    }

    .week-item {
      flex: 1;
      text-align: center;
      font-family: 'Montserrat', sans-serif;
      font-style: italic;
      font-size: 16.5px;
      font-weight: 700;
      color: #1A1A1A;
    }

    /* Unified Row Container (12 Rows * 54px = 648px centered) */
    .chart-rows-container {
      position: absolute;
      left: 80px;
      top: 210px;
      width: 1740px;
      height: 650px;
      display: flex;
      flex-direction: column;
      gap: 0px;
      z-index: 5;
    }

    /* Single Unified Row (54px Height) */
    .gantt-row {
      height: 54px;
      display: flex;
      align-items: center;
      width: 100%;
    }

    .row-label {
      width: 415px;
      padding-right: 25px;
      text-align: right;
      font-size: 20px;
      font-weight: 600;
      color: #1C1C1C;
      white-space: nowrap;
      letter-spacing: -0.2px;
      flex-shrink: 0;
    }

    .row-lane {
      margin-left: 70px;
      width: 1210px;
      height: 100%;
      position: relative;
      display: flex;
      align-items: center;
      flex-shrink: 0;
    }

    .gantt-pill {
      position: absolute;
      height: 24px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.12);
    }

    .badge-pct {
      position: absolute;
      left: 100%;
      margin-left: 12px;
      font-size: 16.5px;
      font-weight: 800;
      color: #111111;
      white-space: nowrap;
      font-family: 'Inter', sans-serif;
    }

    /* Category Colors */
    .bg-hw  { background-color: #2E7D32; }
    .bg-fw  { background-color: #1976D2; }
    .bg-sw  { background-color: #7B1FA2; }
    .bg-int { background-color: #E65100; }
  </style>
</head>
<body>

  <!-- Left Side Accent Stripes -->
  <div class="left-stripes">
    <div class="stripe-maroon"></div>
    <div class="stripe-white"></div>
    <div class="stripe-orange"></div>
    <div class="stripe-yellow"></div>
  </div>

  <!-- Top Right Circular Seal Logo -->
  <div class="top-logo">
    <img src="extracted_logo.png" alt="University Logo">
  </div>

  <!-- Main Slide Header -->
  <h1 class="chart-title">Gantt Chart (80%+)</h1>

  <!-- Card Frame (Background, Border, Legend, Grid, Weeks Axis) -->
  <div class="card-box">

    <!-- Category Legend (Hardware, Firmware, Software/AI, Integration) -->
    <div class="legend-row">
      <div class="legend-item"><span class="legend-dot dot-hw"></span>HARDWARE</div>
      <div class="legend-item"><span class="legend-dot dot-fw"></span>EMBEDDED FIRMWARE</div>
      <div class="legend-item"><span class="legend-dot dot-sw"></span>SOFTWARE & AI</div>
      <div class="legend-item"><span class="legend-dot dot-int"></span>BENCH INTEGRATION</div>
    </div>

    <!-- Dashed Vertical Grid (20 Weeks) -->
    <div class="grid-lines">
      <div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div>
      <div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div>
      <div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div>
      <div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div>
      <div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div><div class="grid-col"></div>
    </div>

    <!-- Defense Week Pillar (Across Week 10: 45% - 50%) -->
    <div class="defense-pillar">
      <div class="defense-pillar-title">DEFENSE WEEK</div>
    </div>

    <!-- Weeks Bottom Axis (W1 to W20) -->
    <div class="weeks-axis">
      <div class="week-item">W1</div><div class="week-item">W2</div><div class="week-item">W3</div><div class="week-item">W4</div>
      <div class="week-item">W5</div><div class="week-item">W6</div><div class="week-item">W7</div><div class="week-item">W8</div>
      <div class="week-item">W9</div><div class="week-item">W10</div><div class="week-item">W11</div><div class="week-item">W12</div>
      <div class="week-item">W13</div><div class="week-item">W14</div><div class="week-item">W15</div><div class="week-item">W16</div>
      <div class="week-item">W17</div><div class="week-item">W18</div><div class="week-item">W19</div><div class="week-item">W20</div>
    </div>

  </div>

  <!-- Unified Rows Container: 12 Core Deliverables cascading to Defense Week -->
  <div class="chart-rows-container">

    <!-- 1. Power regulation & transient circuit design: W1 - W3 (0% - 15%) -->
    <div class="gantt-row">
      <div class="row-label">Automotive power & circuit design</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 0%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 2. Sensor array pin mapping & harness integration: W2 - W4 (5% - 20%) -->
    <div class="gantt-row">
      <div class="row-label">Sensor array & wiring harness design</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 5%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 3. Enclosure 3D fabrication & mounting: W3 - W5 (10% - 25%) -->
    <div class="gantt-row">
      <div class="row-label">Enclosure 3D fabrication & mounting</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 10%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 4. On-board sensor unit physical assembly: W4 - W6 (15% - 30%) -->
    <div class="gantt-row">
      <div class="row-label">On-board sensor unit assembly</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 15%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 5. GPS & cellular telemetry firmware: W5 - W7 (20% - 35%) -->
    <div class="gantt-row">
      <div class="row-label">GPS & cellular telemetry firmware</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 20%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 6. Dual IR directional transit counting FSM: W6 - W8 (25% - 40%) -->
    <div class="gantt-row">
      <div class="row-label">Dual IR directional transit counter</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 25%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 7. Doorway computer vision pipeline (YOLOv8n): W7 - W9 (30% - 44%) -->
    <div class="gantt-row">
      <div class="row-label">Doorway vision pipeline (YOLOv8n)</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 30%; width: 14%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 8. Random Forest load prediction model (11 feats): W7 - W9 (30% - 44%) -->
    <div class="gantt-row">
      <div class="row-label">Random Forest load model (11 feats)</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 9. ETA computation engine & RBush map-matching: W8 - W10 (35% - 48%) -->
    <div class="gantt-row">
      <div class="row-label">ETA engine & RBush map-matching</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 10. React 19 / Capacitor commuter mobile app: W8 - W10 (35% - 48%) -->
    <div class="gantt-row">
      <div class="row-label">React 19 / Capacitor commuter app</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 11. MAVANODA web dispatcher radar console: W8 - W10 (35% - 48%) -->
    <div class="gantt-row">
      <div class="row-label">MAVANODA web dispatcher console</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 12. Laboratory link stress & bench test: W9 - W10 (40% - 48%) -->
    <div class="gantt-row">
      <div class="row-label">Laboratory link stress & bench test</div>
      <div class="row-lane">
        <div class="gantt-pill bg-int" style="left: 40%; width: 8.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

  </div>

</body>
</html>
"""

html_file = os.path.abspath(r"paper\gantt_chart_71_percent.html")
png_file = os.path.abspath(r"paper\flowjeep_gantt_chart_71_percent.png")
artifact_png = r"C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47\flowjeep_minimal_gantt_chart_71_percent.png"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_content)

cmd = [
    edge_path,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--hide-scrollbars",
    "--window-size=1920,1080",
    f"--screenshot={png_file}",
    f"file:///{html_file}"
]
subprocess.run(cmd, capture_output=True, text=True, timeout=15)
print("Rendered Hardware & Software 80%+ Gantt chart to:", png_file)

shutil.copy2(png_file, artifact_png)
print("Updated artifact copy at:", artifact_png)
