# -*- coding: utf-8 -*-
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

    /* Left Side Accent Stripes */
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
      top: 38px;
      font-family: 'Montserrat', sans-serif;
      font-size: 58px;
      font-weight: 900;
      color: #111111;
      letter-spacing: -1px;
      text-shadow: 2px 4px 6px rgba(0, 0, 0, 0.18);
    }

    /* Outer Wrapper */
    .gantt-main {
      position: absolute;
      left: 80px;
      top: 130px;
      width: 1780px;
      height: 890px;
      display: flex;
    }

    /* Labels Column on the left */
    .labels-column {
      width: 480px;
      padding-top: 68px; /* space for legend alignment */
      display: flex;
      flex-direction: column;
      padding-right: 22px;
    }

    .label-item {
      height: 44px;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      font-size: 19px;
      font-weight: 600;
      color: #1C1C1C;
      white-space: nowrap;
      letter-spacing: -0.2px;
    }

    /* Card Box (Contains Legend + Timeline) */
    .card-frame {
      width: 1270px;
      height: 855px;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 24px;
      position: relative;
      padding-top: 16px;
    }

    /* Legend Row */
    .legend-row {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 36px;
      height: 36px;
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

    /* Timeline Area */
    .timeline-viewport {
      position: relative;
      width: 1190px;
      height: 704px; /* 16 rows * 44px = 704px */
      margin-left: 40px;
    }

    /* Dashed Vertical Grid (20 Weeks) */
    .grid-lines {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      display: flex;
      pointer-events: none;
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
      top: 0;
      left: 45%;
      width: 5%;
      height: 100%;
      background-color: rgba(255, 216, 222, 0.88);
      border-left: 1.2px dashed #E598A4;
      border-right: 1.2px dashed #E598A4;
      z-index: 1;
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

    /* Rows of Bars */
    .bars-stack {
      position: relative;
      z-index: 2;
      display: flex;
      flex-direction: column;
    }

    .bar-lane {
      height: 44px;
      position: relative;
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

    /* Colors */
    .bg-hw { background-color: #2E7D32; }
    .bg-sw { background-color: #1976D2; }
    .bg-app { background-color: #7B1FA2; }
    .bg-int { background-color: #E65100; }
    .bg-test { background-color: #FBC02D; }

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
      bottom: -46px;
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

  <!-- Outer Flex Layout -->
  <div class="gantt-main">

    <!-- Task Labels Column -->
    <div class="labels-column">
      <div class="label-item">Procurement & component sourcing</div>
      <div class="label-item">Automotive power & circuit design</div>
      <div class="label-item">Enclosure 3D fabrication & mounting</div>
      <div class="label-item">On-board sensor hardware assembly</div>
      <div class="label-item">GPS & cellular telemetry firmware</div>
      <div class="label-item">Dual IR directional transit counter</div>
      <div class="label-item">Doorway vision pipeline (YOLOv8n)</div>
      <div class="label-item">Random Forest load model (11 feats)</div>
      <div class="label-item">ETA engine & RBush map-matching</div>
      <div class="label-item">React 19 / Capacitor commuter UI</div>
      <div class="label-item">MAVANODA web dispatcher console</div>
      <div class="label-item">Fleet live heat-map rerouting engine</div>
      <div class="label-item">Laboratory link stress & bench test</div>
      <div class="label-item">Field calibration on pilot units</div>
      <div class="label-item">10-day corridor service evaluation</div>
      <div class="label-item">Commuter & driver ISO/IEC survey</div>
    </div>

    <!-- Right Card Frame -->
    <div class="card-frame">

      <!-- Category Legend -->
      <div class="legend-row">
        <div class="legend-item"><span class="legend-dot dot-hw"></span>HARDWARE</div>
        <div class="legend-item"><span class="legend-dot dot-sw"></span>SOFTWARE & AI</div>
        <div class="legend-item"><span class="legend-dot dot-app"></span>COMMUTER & DISPATCH APP</div>
        <div class="legend-item"><span class="legend-dot dot-int"></span>SYSTEM INTEGRATION</div>
        <div class="legend-item"><span class="legend-dot dot-test"></span>FIELD EVALUATION</div>
      </div>

      <!-- Timeline Viewport -->
      <div class="timeline-viewport">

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

        <!-- 16 Progress Bars (Exact 44px Row Height) -->
        <div class="bars-stack">

          <!-- 1. Procurement: W1 - W8 (0% - 40%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-hw" style="left: 0%; width: 39%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 2. Circuit design: W2 - W8 (5% - 40%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-hw" style="left: 5%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 3. Enclosure fabrication: W5 - W9 (20% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-hw" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 4. Hardware assembly: W3 - W9 (10% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-hw" style="left: 10%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 5. GPS & cellular firmware: W3 - W9 (10% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-sw" style="left: 10%; width: 34%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 6. Dual IR directional transit: W3 - W8 (10% - 39%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-sw" style="left: 10%; width: 29%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 7. Doorway vision pipeline: W6 - W9 (25% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-sw" style="left: 25%; width: 19%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 8. Random Forest load model: W7 - W9 (30% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 9. ETA engine: W7 - W9 (30% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-sw" style="left: 30%; width: 14%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 10. React 19 / Capacitor commuter UI: W5 - W9 (20% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-app" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 11. MAVANODA dispatcher console: W5 - W9 (20% - 44%) -->
          <div class="bar-lane">
            <div class="gantt-pill bg-app" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 12. Fleet live heat-map rerouting: W11 - W14 (50% - 70%) -> 0% -->
          <div class="bar-lane">
            <div class="gantt-pill bg-app-light" style="left: 50%; width: 20%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

          <!-- 13. Laboratory link stress & bench test: W5 - W9 (20% - 44%) -> 100% -->
          <div class="bar-lane">
            <div class="gantt-pill bg-int" style="left: 20%; width: 24%;">
              <span class="badge-pct">100%</span>
            </div>
          </div>

          <!-- 14. Field calibration on pilot units: W8 - W15 (35% - 75%) -> 25% -->
          <div class="bar-lane">
            <div class="split-pill" style="left: 35%; width: 40%;">
              <div class="part-solid" style="width: 25%;"></div>
              <div class="part-faint" style="width: 75%;"></div>
              <span class="badge-pct">25%</span>
            </div>
          </div>

          <!-- 15. 10-day corridor evaluation: W11 - W17 (50% - 85%) -> 0% -->
          <div class="bar-lane">
            <div class="gantt-pill bg-test-light" style="left: 50%; width: 35%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

          <!-- 16. Commuter & driver ISO survey: W14 - W19 (65% - 95%) -> 0% -->
          <div class="bar-lane">
            <div class="gantt-pill bg-test-light" style="left: 65%; width: 30%;">
              <span class="badge-pct">0%</span>
            </div>
          </div>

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

    </div>

  </div>

</body>
</html>
"""

html_file = os.path.abspath(r"paper\gantt_chart_71_percent.html")
png_file = os.path.abspath(r"paper\flowjeep_gantt_chart_71_percent.png")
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
subprocess.run(cmd, capture_output=True, text=True)
print("Rendered successfully to:", png_file)
