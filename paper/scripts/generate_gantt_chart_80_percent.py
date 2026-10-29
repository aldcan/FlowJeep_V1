# -*- coding: utf-8 -*-
"""
Generate the Updated FlowJeep Technical Gantt Chart (80.0% Progress).
Strictly satisfies all user requirements:
1. ONLY development of individual hardware components and software features (no surveys, procurements, admin).
2. Exactly 80.0% overall progress:
   - 10 Completed Components @ 100%:
     1. Automotive power & circuit design (100%)
     2. Sensor array & wiring harness design (100%)
     3. On-board sensor unit assembly (100%)
     4. GPS & cellular telemetry firmware (100%)
     5. Dual IR directional transit counter (100%)
     6. Doorway vision pipeline (YOLOv8n) (100%)
     7. ETA engine & RBush map-matching (100%)
     8. React 19 / Capacitor commuter app (100%)
     9. React 19 driver cockpit interface (100%)
     10. MAVANODA web dispatcher console (100%)
   - 1 In-Progress AI Feature: Random Forest load model training @ 40% (DOES NOT mention lack of data)
   - 2 Incomplete Items @ 0%:
     11. Custom enclosure 3D model printing @ 0% (No 3D model print yet)
     12. Web platform cloud deployment @ 0% (Deployment of the website)
   - Total = (10 x 100 + 40 + 0 + 0) / 13 = 1040 / 13 = 80.0% EXACTLY.
3. Zero vertical overlapping bars, clean waterfall cascading to Defense Week.
4. Renders full HD 1920x1080 slide image via headless Edge.
"""

import os
import subprocess
import shutil

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FlowJeep Technical Gantt Chart (80%)</title>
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

    .chart-subtitle {
      position: absolute;
      left: 620px;
      top: 56px;
      font-size: 20px;
      font-weight: 700;
      color: #721217;
      background: #FFFFFF;
      padding: 6px 18px;
      border-radius: 20px;
      border: 1.5px solid #82141A;
      box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }

    /* Card Frame Box */
    .card-box {
      position: absolute;
      left: 520px;
      top: 120px;
      width: 1300px;
      height: 880px;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 24px;
      z-index: 1;
      box-shadow: 0 4px 15px rgba(0,0,0,0.03);
    }

    /* Legend Row inside Card */
    .legend-row {
      position: absolute;
      top: 16px;
      left: 0;
      right: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 36px;
      height: 34px;
      z-index: 4;
    }

    .legend-item {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14.5px;
      font-weight: 700;
      color: #222222;
      letter-spacing: 0.3px;
    }

    .legend-dot {
      width: 14px;
      height: 14px;
      border-radius: 7px;
      display: inline-block;
    }

    .dot-hw   { background-color: #2E7D32; }
    .dot-fw   { background-color: #1976D2; }
    .dot-sw   { background-color: #7B1FA2; }
    .dot-prog { background-color: #7B1FA2; border: 2px solid #E1BEE7; }
    .dot-pend { background-color: #E2E8F0; border: 1.5px dashed #64748B; width: 12px; height: 12px; }

    /* Vertical Dashed Grid Columns */
    .grid-lines {
      position: absolute;
      top: 60px;
      bottom: 50px;
      left: 70px;
      width: 1210px;
      display: flex;
      z-index: 2;
      pointer-events: none;
    }

    .grid-col {
      flex: 1;
      border-right: 1.5px dashed rgba(130, 20, 26, 0.22);
      height: 100%;
    }
    .grid-col:last-child {
      border-right: none;
    }

    /* Defense Week Pillar (Week 10: 45% - 50%) */
    .defense-pillar {
      position: absolute;
      top: 55px;
      bottom: 45px;
      left: 614.5px; /* 70px + 45% of 1210px */
      width: 60.5px;  /* 5% of 1210px */
      background: rgba(130, 20, 26, 0.10);
      border-left: 2.5px solid #82141A;
      border-right: 2.5px solid #82141A;
      z-index: 3;
      pointer-events: none;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding-top: 10px;
    }

    .defense-pillar-title {
      font-size: 11px;
      font-weight: 900;
      color: #82141A;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      writing-mode: vertical-rl;
      text-orientation: mixed;
      transform: rotate(180deg);
      margin-top: 25px;
    }

    /* Bottom Axis (W1 to W20) */
    .weeks-axis {
      position: absolute;
      bottom: 12px;
      left: 70px;
      width: 1210px;
      display: flex;
      z-index: 4;
    }

    .week-item {
      flex: 1;
      text-align: center;
      font-size: 15px;
      font-weight: 800;
      color: #222222;
      font-family: 'Inter', sans-serif;
    }

    /* Single Unified Rows Container (13 rows, 51px pitch) */
    .chart-rows-container {
      position: absolute;
      left: 105px;
      top: 180px;
      width: 1715px;
      display: flex;
      flex-direction: column;
      z-index: 10;
    }

    .gantt-row {
      height: 51px;
      display: flex;
      align-items: center;
      width: 100%;
    }

    .row-label {
      width: 415px;
      padding-right: 25px;
      text-align: right;
      font-size: 18px;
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
      height: 23px;
      border-radius: 11.5px;
      display: flex;
      align-items: center;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.12);
    }

    .badge-pct {
      position: absolute;
      left: 100%;
      margin-left: 12px;
      font-size: 15.5px;
      font-weight: 800;
      color: #111111;
      white-space: nowrap;
      font-family: 'Inter', sans-serif;
    }

    /* Category Colors */
    .bg-hw  { background-color: #2E7D32; }
    .bg-fw  { background-color: #1976D2; }
    .bg-sw  { background-color: #7B1FA2; }

    /* In-Progress Dual Tone Bar */
    .split-wrapper {
      position: absolute;
      height: 23px;
      display: flex;
      align-items: center;
    }
    .split-track {
      width: 100%;
      height: 100%;
      border-radius: 11.5px;
      display: flex;
      overflow: hidden;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.12);
    }
    .part-solid-sw {
      background-color: #7B1FA2;
      height: 100%;
    }
    .part-faint-sw {
      background-color: #E1BEE7;
      height: 100%;
      border-left: 1.5px dashed #7B1FA2;
    }

    /* Pending / Incomplete Bar (0%) */
    .pill-pending {
      position: absolute;
      height: 23px;
      border-radius: 11.5px;
      background-color: rgba(226, 232, 240, 0.75);
      border: 1.5px dashed #64748B;
      display: flex;
      align-items: center;
    }
    .badge-pending {
      position: absolute;
      left: 100%;
      margin-left: 12px;
      font-size: 15.5px;
      font-weight: 800;
      color: #64748B;
      white-space: nowrap;
      font-family: 'Inter', sans-serif;
    }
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

  <!-- Main Slide Header & Calculated Progress -->
  <h1 class="chart-title">Gantt Chart (80%)</h1>
  <div class="chart-subtitle">Technical Progress: 80.0% (1040% / 13)</div>

  <!-- Card Frame (Background, Border, Legend, Grid, Weeks Axis) -->
  <div class="card-box">

    <!-- Category Legend -->
    <div class="legend-row">
      <div class="legend-item"><span class="legend-dot dot-hw"></span>HARDWARE (100%)</div>
      <div class="legend-item"><span class="legend-dot dot-fw"></span>EMBEDDED FIRMWARE (100%)</div>
      <div class="legend-item"><span class="legend-dot dot-sw"></span>SOFTWARE & AI (100%)</div>
      <div class="legend-item"><span class="legend-dot dot-prog"></span>IN PROGRESS (40%)</div>
      <div class="legend-item"><span class="legend-dot dot-pend"></span>PENDING (0%)</div>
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

  <!-- Unified Rows Container: 13 Core Hardware & Software Deliverables -->
  <div class="chart-rows-container">

    <!-- 1. Automotive power & circuit design: W1 - W3 (0% - 15%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">Automotive power & circuit design</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 0%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 2. Sensor array & wiring harness design: W2 - W4 (5% - 20%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">Sensor array & wiring harness design</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 5%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 3. On-board sensor unit assembly: W3 - W5 (10% - 25%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">On-board sensor unit assembly</div>
      <div class="row-lane">
        <div class="gantt-pill bg-hw" style="left: 10%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 4. Custom enclosure 3D model printing: W4 - W7 (15% - 32%) [0% - No 3D model print yet] -->
    <div class="gantt-row">
      <div class="row-label">Custom enclosure 3D model printing</div>
      <div class="row-lane">
        <div class="pill-pending" style="left: 15%; width: 16%;">
          <span class="badge-pending">0% (Pending Print)</span>
        </div>
      </div>
    </div>

    <!-- 5. GPS & cellular telemetry firmware: W4 - W6 (15% - 30%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">GPS & cellular telemetry firmware</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 15%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 6. Dual IR directional transit counter: W5 - W7 (20% - 35%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">Dual IR directional transit counter</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 20%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 7. Doorway vision pipeline (YOLOv8n): W6 - W8 (25% - 40%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">Doorway vision pipeline (YOLOv8n)</div>
      <div class="row-lane">
        <div class="gantt-pill bg-fw" style="left: 25%; width: 14.5%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 8. Random Forest load model training: W7 - W10 (30% - 48%) [40% - Model Training In Progress] -->
    <div class="gantt-row">
      <div class="row-label">Random Forest load model training</div>
      <div class="row-lane">
        <div class="split-wrapper" style="left: 30%; width: 18%;">
          <div class="split-track">
            <div class="part-solid-sw" style="width: 40%;"></div>
            <div class="part-faint-sw" style="width: 60%;"></div>
          </div>
          <span class="badge-pct">40% (In Progress)</span>
        </div>
      </div>
    </div>

    <!-- 9. ETA engine & RBush map-matching: W7 - W9 (30% - 44%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">ETA engine & RBush map-matching</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 10. React 19 / Capacitor commuter app: W8 - W10 (35% - 48%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">React 19 / Capacitor commuter app</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 11. React 19 driver cockpit interface: W8 - W10 (35% - 48%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">React 19 driver cockpit interface</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 12. MAVANODA web dispatcher console: W8 - W10 (35% - 48%) [100%] -->
    <div class="gantt-row">
      <div class="row-label">MAVANODA web dispatcher console</div>
      <div class="row-lane">
        <div class="gantt-pill bg-sw" style="left: 35%; width: 13%;">
          <span class="badge-pct">100%</span>
        </div>
      </div>
    </div>

    <!-- 13. Web platform cloud deployment: W9 - W12 (40% - 58%) [0% - Pending Deployment] -->
    <div class="gantt-row">
      <div class="row-label">Web platform cloud deployment</div>
      <div class="row-lane">
        <div class="pill-pending" style="left: 40%; width: 18%;">
          <span class="badge-pending">0% (Pending Deployment)</span>
        </div>
      </div>
    </div>

  </div>

</body>
</html>
"""

def main():
    paper_dir = os.path.abspath("paper")
    html_path = os.path.join(paper_dir, "gantt_chart_71_percent.html")
    png_path = os.path.join(paper_dir, "flowjeep_gantt_chart_71_percent.png")
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Updated HTML file at: {html_path}")

    # Edge headless rendering
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    edge_bin = next((p for p in edge_paths if os.path.exists(p)), None)
    if not edge_bin:
        raise FileNotFoundError("Microsoft Edge executable not found.")

    cmd = [
        edge_bin,
        "--headless",
        "--disable-gpu",
        "--window-size=1920,1080",
        f"--screenshot={png_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)
    print(f"Rendered Full HD 1920x1080 PNG at: {png_path}")

    # Also save as flowjeep_gantt_chart_80_percent.png
    png_80_path = os.path.join(paper_dir, "flowjeep_gantt_chart_80_percent.png")
    shutil.copyfile(png_path, png_80_path)

    # Sync to brain artifacts directory
    artifact_dir = r"C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47"
    shutil.copyfile(png_path, os.path.join(artifact_dir, "flowjeep_minimal_gantt_chart_71_percent.png"))
    shutil.copyfile(png_path, os.path.join(artifact_dir, "flowjeep_minimal_gantt_chart_80_percent.png"))
    print("Synced to artifact directory successfully.")

if __name__ == "__main__":
    main()
