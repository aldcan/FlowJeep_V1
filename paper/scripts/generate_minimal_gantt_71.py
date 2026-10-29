# -*- coding: utf-8 -*-
"""
generate_minimal_gantt_71.py

Generates a minimal, presentation-ready Gantt Chart graphic (1920x1080)
covering the 71% progress of the FlowJeep system, perfectly replicating
the visual design and layout of the reference defense slide:
- Cream/ivory background with PUP/CEA theme accent stripes on the left
- University logo badge at the top-right
- "Gantt Chart (71%)" bold header with drop-shadow
- Rounded card container with deep maroon border
- Centered top category legend
- 20-week timeline with dashed vertical gridlines
- Pink vertical "DEFENSE WEEK" column across W10
- Clean, capsule-rounded horizontal progress bars with percentage badges
- 100% completed tasks, partial 25-35% calibration task, and 0% upcoming tasks
- Perfectly synchronized Y-axis task labels and horizontal bars
"""

import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FlowJeep Gantt Chart (71%)</title>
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
      z-index: 2;
    }
    .stripe-maroon {
      width: 30px;
      height: 100%;
      background-color: #721217;
    }
    .stripe-white {
      width: 11px;
      height: 100%;
      background-color: #FFFFFF;
    }
    .stripe-orange {
      width: 11px;
      height: 100%;
      background-color: #F18B14;
    }
    .stripe-yellow {
      width: 12px;
      height: 100%;
      background-color: #FDC010;
    }

    /* Top Right University Logo */
    .top-logo {
      position: absolute;
      top: 0;
      right: 0;
      width: 110px;
      height: 110px;
      z-index: 5;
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
      top: 40px;
      font-family: 'Montserrat', sans-serif;
      font-size: 58px;
      font-weight: 900;
      color: #111111;
      letter-spacing: -1px;
      text-shadow: 2px 4px 6px rgba(0, 0, 0, 0.18);
    }

    /* Unified Chart Layout */
    .main-layout {
      position: absolute;
      left: 80px;
      top: 132px;
      width: 1780px;
      height: 900px;
      display: flex;
    }

    /* Left Task Labels Column */
    .labels-pane {
      width: 480px;
      padding-top: 66px;
      display: flex;
      flex-direction: column;
      gap: 15px;
      text-align: right;
      padding-right: 24px;
    }

    .label-row {
      height: 32px;
      display: flex;
      align-items: center;
      justify-content: flex-end;
    }

    .label-text {
      font-size: 19.5px;
      font-weight: 600;
      color: #1F1F1F;
      white-space: nowrap;
      letter-spacing: -0.2px;
    }

    /* Right Card Box */
    .card-box {
      width: 1270px;
      height: 870px;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 24px;
      position: relative;
      padding-top: 18px;
    }

    /* Legend Row inside Card */
    .legend-bar {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 36px;
      margin-bottom: 16px;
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
    .dot-hw { background-color: #2E7D32; }
    .dot-sw { background-color: #1976D2; }
    .dot-app { background-color: #7B1FA2; }
    .dot-int { background-color: #E65100; }
    .dot-test { background-color: #FBC02D; }

    /* Timeline Canvas Area inside Card */
    .timeline-canvas {
      position: relative;
      width: 1190px;
      height: 750px;
      margin-left: 40px;
    }

    /* Vertical Dashed Grid Lines (20 Weeks) */
    .grid-layer {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 740px;
      display: flex;
      pointer-events: none;
    }

    .week-col {
      flex: 1;
      border-right: 1.5px dashed #D6CEC1;
      height: 100%;
    }
    .week-col:first-child {
      border-left: 1.5px dashed #D6CEC1;
    }

    /* Defense Week Highlight (Spans Week 10: 45% to 50%) */
    .defense-week-pillar {
      position: absolute;
      top: 0;
      left: 45%;
      width: 5%;
      height: 740px;
      background-color: rgba(255, 216, 222, 0.88);
      border-left: 1.2px dashed #E598A4;
      border-right: 1.2px dashed #E598A4;
      z-index: 1;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .defense-label {
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      font-family: 'Inter', sans-serif;
      font-size: 15px;
      font-weight: 800;
      letter-spacing: 3px;
      color: #6C1520;
      white-space: nowrap;
    }

    /* Bars Container */
    .bars-layer {
      position: relative;
      z-index: 2;
      display: flex;
      flex-direction: column;
      gap: 15px;
      padding-top: 10px;
    }

    .bar-row {
      height: 32px;
      position: relative;
      width: 100%;
      display: flex;
      align-items: center;
    }

    .gantt-pill {
      position: absolute;
      height: 22px;
      border-radius: 11px;
      display: flex;
      align-items: center;
    }

    .badge-pct {
      position: absolute;
      left: 100%;
      margin-left: 10px;
      font-size: 16px;
      font-weight: 800;
      color: #111111;
      white-space: nowrap;
      font-family: 'Inter', sans-serif;
    }

    /* Bar Theme Colors (Solid Completed) */
    .bg-hw { background-color: #2E7D32; }
    .bg-sw { background-color: #1976D2; }
    .bg-app { background-color: #7B1FA2; }
    .bg-int { background-color: #E65100; }
    .bg-test { background-color: #FBC02D; }

    /* Pastel Upcoming Colors (0% Uncompleted) */
    .bg-sw-light { background-color: #B2D8FC; }
    .bg-app-light { background-color: #E2B7FD; }
    .bg-int-light { background-color: #FFCC80; }
    .bg-test-light { background-color: #FFF275; }

    /* Dual Tone Split Bar (Field Calibration 25%) */
    .split-pill {
      position: absolute;
      height: 22px;
      border-radius: 11px;
      display: flex;
      overflow: hidden;
      align-items: center;
    }
    .part-solid {
      background-color: #E65100;
      height: 100%;
    }
    .part-faint {
      background-color: #FFE0B2;
      height: 100%;
    }

    /* Weeks Bottom Axis */
    .weeks-axis {
      position: absolute;
      bottom: -44px;
      left: 40px;
      width: 1190px;
      display: flex;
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
  <h1 class="chart-title">Gantt Chart (71%)</h1>

  <!-- Unified Main Layout -->
  <div class="main-layout">

    <!-- Task Labels Column -->
    <div class="labels-pane">
      <div class="label-row"><span class="label-text">Procurement & component sourcing</span></div>
      <div class="label-row"><span class="label-text">Automotive power & circuit design</span></div>
      <div class="label-row"><span class="label-text">Enclosure 3D fabrication & mounting</span></div>
      <div class="label-row"><span class="label-text">On-board sensor hardware assembly</span></div>
      <div class="label-row"><span class="label-text">GPS & cellular telemetry firmware</span></div>
      <div class="label-row"><span class="label-text">Dual IR directional transit counter</span></div>
      <div class="label-row"><span class="label-text">Doorway vision pipeline (YOLOv8n)</span></div>
      <div class="label-row"><span class="label-text">Random Forest load model (11 feats)</span></div>
      <div class="label-row"><span class="label-text">ETA engine & RBush map-matching</span></div>
      <div class="label-row"><span class="label-text">React 19 / Capacitor commuter UI</span></div>
      <div class="label-row"><span class="label-text">MAVANODA web dispatcher console</span></div>
      <div class="label-row"><span class="label-text">Fleet live heat-map rerouting engine</span></div>
      <div class="label-row"><span class="label-text">Laboratory link stress & bench test</span></div>
      <div class="label-row"><span class="label-text">Field calibration on pilot units</span></div>
      <div class="label-row"><span class="label-text">10-day corridor service evaluation</span></div>
      <div class="label-row"><span class="label-text">Commuter & driver ISO/IEC survey</span></div>
    </div>

    <!-- Right Rounded Card Box -->
    <div class="card-box">

      <!-- Category Legend -->
      <div class="legend-bar">
        <div class="legend-item"><span class="legend-dot dot-hw"></span>HARDWARE</div>
        <div class="legend-item"><span class="legend-dot dot-sw"></span>SOFTWARE & AI</div>
        <div class="legend-item"><span class="legend-dot dot-app"></span>COMMUTER & DISPATCH APP</div>
        <div class="legend-item"><span class="legend-dot dot-int"></span>SYSTEM INTEGRATION</div>
        <div class="legend-item"><span class="legend-dot dot-test"></span>FIELD EVALUATION</div>
      </div>

      <!-- Timeline Canvas -->
      <div class="timeline-canvas">

        <!-- Dashed Vertical Grid (20 Weeks) -->
        <div class="grid-layer">
          <div class="week-col"></div><div class="week-col"></div><div class="week-col"></div><div class="week-col"></div>
          <div class="week-col"></div><div class="week-col"></div><div class="week-col"></div><div class="week-col"></div>
          <div class="week-col"></div><div class="week-col"></div><div class="week-col"></div><div class="week-col"></div>
          <div class="week-col"></div><div class="week-col"></div><div class="week-col"></div><div class="week-col"></div>
          <div class="week-col"></div><div class="week-col"></div><div class="week-col"></div><div class="week-col"></div>
        </div>

        <!-- Defense Week Pillar (Across Week 10: 45% - 50%) -->
        <div class="defense-week-pillar">
          <div class="defense-label">DEFENSE WEEK</div>
        </div>

        <!-- 16 Horizontal Progress Bars -->
        <div class="bars-layer">

          <!-- 1. Procurement: W1 - W8 (0% - 40%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-hw" style="left: 0%; width: 39%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 2. Circuit design: W2 - W8 (5% - 40%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-hw" style="left: 5%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 3. Enclosure fabrication: W5 - W9 (20% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-hw" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 4. Hardware assembly: W3 - W9 (10% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-hw" style="left: 10%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 5. GPS & cellular firmware: W3 - W9 (10% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-sw" style="left: 10%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 6. Dual IR directional transit: W3 - W8 (10% - 39%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-sw" style="left: 10%; width: 29%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 7. Doorway vision pipeline: W6 - W9 (25% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-sw" style="left: 25%; width: 19%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 8. Random Forest load model: W7 - W9 (30% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 9. ETA engine: W7 - W9 (30% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 10. React 19 / Capacitor commuter UI: W5 - W9 (20% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-app" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 11. MAVANODA dispatcher console: W5 - W9 (20% - 44%) -->
          <div class="bar-row">
            <div class="gantt-pill bg-app" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 12. Fleet live heat-map rerouting: W11 - W14 (50% - 70%) -> 0% -->
          <div class="bar-row">
            <div class="gantt-pill bg-app-light" style="left: 50%; width: 20%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

          <!-- 13. Laboratory link stress & bench test: W5 - W9 (20% - 44%) -> 100% -->
          <div class="bar-row">
            <div class="gantt-pill bg-int" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 14. Field calibration on pilot units: W8 - W15 (35% - 75%) -> 25% -->
          <div class="bar-row">
            <div class="split-pill" style="left: 35%; width: 40%;">
              <div class="part-solid" style="width: 25%;"></div>
              <div class="part-faint" style="width: 75%;"></div>
              <span class="badge-pct">25%</span>
            </div>
          </div>

          <!-- 15. 10-day corridor evaluation: W11 - W17 (50% - 85%) -> 0% -->
          <div class="bar-row">
            <div class="gantt-pill bg-test-light" style="left: 50%; width: 35%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

          <!-- 16. Commuter & driver ISO survey: W14 - W19 (65% - 95%) -> 0% -->
          <div class="bar-row">
            <div class="gantt-pill bg-test-light" style="left: 65%; width: 30%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

        </div>

        <!-- Weeks X-Axis Labels (W1 to W20) -->
        <div class="weeks-axis">
          <div class="week-item">W1</div><div class="week-item">W2</div><div class="week-item">W3</div><div class="week-item">W4</div>
          <div class="week-item">W5</div><div class="week-item">W6</div><div class="week-item">W7</div><div class="week-item">W8</div>
          <div class="week-item">W9</div><div class="week-item">W10</div><div class="week-item">W11</div><div class="week-item">W12</div>
          <div class="week-item">W13</div><div class="week-item">W14</div><div class="week-item">W15</div><div class="week-item">W16</div>
          <div class="week-item">W17</div><div class="week-item">W18</div><div class="week-item">W19</div><div class="week-item">W20</div>
        </div>

      </div>

    </div>

  </div>

</body>
</html>
"""

def main():
    html_file = os.path.abspath(r"paper\gantt_chart_71_percent.html")
    png_file = os.path.abspath(r"paper\flowjeep_gantt_chart_71_percent.png")
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated HTML template at: {html_file}")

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

    print("Rendering 1920x1080 PNG via headless Edge...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(png_file):
        print(f"Successfully rendered ultra-sharp PNG at: {png_file} (Size: {os.path.getsize(png_file):,} bytes)")
    else:
        print("Rendering failed. Output:", res.stdout, res.stderr)

if __name__ == "__main__":
    main()
