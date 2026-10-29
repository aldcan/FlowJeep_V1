import os
import subprocess
import shutil
from pathlib import Path

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Recommendations and Revisions - Presentation Slide</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800;900&family=JetBrains+Mono:wght@600;700&display=swap');

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      width: 1920px;
      height: 1080px;
      overflow: hidden;
      background: #800000; /* Official PUP Maroon */
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      position: relative;
    }

    /* Left Accent Vertical Bars */
    .left-accent {
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 44px;
      background: #800000;
      z-index: 10;
      display: flex;
      flex-direction: column;
    }

    .accent-maroon-top {
      height: 480px;
      background: #800000;
    }

    .accent-divider {
      height: 44px;
      background: #FFA500; /* Vivid Orange divider */
      border-top: 5px solid #FFFFFF;
      border-bottom: 5px solid #FFFFFF;
    }

    .accent-yellow-bottom {
      flex: 1;
      background: #FFD700; /* PUP Gold / Yellow */
    }

    /* Right Accent Vertical Bar */
    .right-accent {
      position: absolute;
      right: 0;
      top: 0;
      bottom: 0;
      width: 44px;
      background: #800000;
      z-index: 10;
      display: flex;
      flex-direction: column;
    }

    /* Top Header Strip across the maroon top */
    .header-top {
      position: absolute;
      top: 16px;
      left: 64px;
      right: 64px;
      height: 64px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      z-index: 20;
    }

    .project-header-text {
      color: #FFFFFF;
      font-size: 14.5px;
      font-weight: 700;
      letter-spacing: 0.02em;
      line-height: 1.3;
      text-transform: uppercase;
    }

    .header-logo-badge {
      width: 72px;
      height: 72px;
      border-radius: 50%;
      background: #EDE8D1;
      border: 3px solid #FFD700;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }

    .header-logo-badge img {
      width: 100%;
      height: 100%;
      object-fit: contain;
    }

    /* Main Cream Card */
    .main-canvas {
      position: absolute;
      top: 90px;
      left: 56px;
      right: 56px;
      bottom: 50px;
      background: #EDE8D1; /* Template Cream */
      border-radius: 4px;
      box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
      z-index: 15;
      padding: 24px 36px 20px 36px;
      display: flex;
      flex-direction: column;
    }

    /* Exact Title Format matching user image */
    .slide-main-title {
      font-size: 44px;
      font-weight: 900;
      color: #000000;
      letter-spacing: -0.02em;
      line-height: 1.1;
      margin-bottom: 2px;
    }

    .slide-subtitle {
      font-size: 20px;
      font-weight: 800;
      color: #000000;
      margin-bottom: 16px;
      letter-spacing: -0.01em;
    }

    /* Table Container */
    .table-wrapper {
      flex: 1;
      background: #FFFFFF;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }

    /* Exact Table Format from user image */
    table {
      width: 100%;
      height: 100%;
      border-collapse: collapse;
      table-layout: fixed;
      border: 2px solid #555555;
    }

    thead {
      background: #E6E6E6; /* Light gray header from image */
    }

    th {
      padding: 10px 14px;
      text-align: left;
      font-size: 15.5px;
      font-weight: 800;
      color: #000000;
      border: 1.5px solid #888888;
      vertical-align: middle;
    }

    /* Column Width Distribution */
    th:nth-child(1) { width: 22%; } /* MOR Recommendation */
    th:nth-child(2) { width: 28%; } /* Previous Condition */
    th:nth-child(3) { width: 36%; } /* Revision / Action Taken */
    th:nth-child(4) { width: 14%; text-align: center; } /* Current Status */

    tbody tr {
      background: #FFFFFF;
    }

    tbody tr:nth-child(even) {
      background: #FAFAFA;
    }

    td {
      padding: 7px 14px;
      font-size: 14.5px;
      line-height: 1.35;
      vertical-align: middle;
      color: #111111;
      border: 1.5px solid #888888;
    }

    td:first-child {
      font-weight: 700;
      color: #000000;
    }

    td:last-child {
      text-align: center;
      font-weight: 700;
      color: #000000;
    }

    .status-text {
      color: #000000;
      font-weight: 700;
    }

    /* Bottom Yellow / Gold Strip */
    .footer-bottom {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      height: 44px;
      background: #FFD700; /* Gold */
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0 64px;
      z-index: 10;
      border-top: 3px solid #800000;
    }

    .footer-left {
      color: #800000;
      font-size: 13px;
      font-weight: 800;
      line-height: 1.2;
      text-transform: uppercase;
      letter-spacing: 0.02em;
    }

    .footer-right {
      color: #800000;
      font-size: 13px;
      font-weight: 800;
      line-height: 1.2;
      text-align: right;
      text-transform: uppercase;
      letter-spacing: 0.02em;
    }
  </style>
</head>
<body>

  <!-- Left Accent Strip -->
  <div class="left-accent">
    <div class="accent-maroon-top"></div>
    <div class="accent-divider"></div>
    <div class="accent-yellow-bottom"></div>
  </div>

  <!-- Right Accent Strip -->
  <div class="right-accent">
    <div class="accent-maroon-top"></div>
    <div class="accent-divider"></div>
    <div class="accent-yellow-bottom"></div>
  </div>

  <!-- Top Header Strip (On Maroon) -->
  <div class="header-top">
    <div class="project-header-text">
      FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load<br>
      Prediction System with Commuter Demand Mapping
    </div>
    <div class="header-logo-badge">
      <img src="extracted_pup_cpe_badge.png" alt="PUP CpE Department Badge">
    </div>
  </div>

  <!-- Main Canvas Card -->
  <main class="main-canvas">
    <h1 class="slide-main-title">Recommendations and Revisions</h1>
    <h2 class="slide-subtitle">Methods of Research (MOR) Defense Revisions Matrix</h2>

    <!-- Exact 4-Column Table matching user image format -->
    <div class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>MOR Recommendation</th>
            <th>Previous Condition</th>
            <th>Revision / Action Taken</th>
            <th>Current Status</th>
          </tr>
        </thead>
        <tbody>
          <!-- Item 1 -->
          <tr>
            <td>Clarify target market &amp; driver problems</td>
            <td>Lacked clear stakeholder validation under the boundary system.</td>
            <td>Added driver financial losses from empty cruising gas waste and terminal fees.</td>
            <td><span class="status-text">Validated</span></td>
          </tr>

          <!-- Item 2 -->
          <tr>
            <td>Internet connection backup plan</td>
            <td>Cellular dropouts were treated as an unaddressed limitation.</td>
            <td>Added 1,000-slot offline memory storage on the device with auto-upload.</td>
            <td><span class="status-text">Implemented</span></td>
          </tr>

          <!-- Item 3 -->
          <tr>
            <td>Fix sensor errors &amp; camera limitations</td>
            <td>IR sensors and doorway camera had no mutual error fallback plan.</td>
            <td>Combined IR and camera sensors so counts remain accurate in sunlight or shadows.</td>
            <td><span class="status-text">Integrated</span></td>
          </tr>

          <!-- Item 4 -->
          <tr>
            <td>Justify route selection with proof</td>
            <td>Corridor choice lacked stakeholder interviews and traffic data.</td>
            <td>Integrated MAVANODA cooperative interview results and choke point traffic data.</td>
            <td><span class="status-text">Documented</span></td>
          </tr>

          <!-- Item 5 -->
          <tr>
            <td>Make theoretical framework thematic</td>
            <td>Theory section was unstructured and lacked upfront problem validation.</td>
            <td>Organized theories into 5 clear engineering pillars and updated IPO framework.</td>
            <td><span class="status-text">Restructured</span></td>
          </tr>

          <!-- Item 6 -->
          <tr>
            <td>Use assumptions &amp; align with UN SDGs</td>
            <td>Lacked clear assumptions and global policy relevance.</td>
            <td>Added 6 explicit operational assumptions and mapped them to UN SDGs 9, 11, 12, 13.</td>
            <td><span class="status-text">Aligned</span></td>
          </tr>

          <!-- Item 7 -->
          <tr>
            <td>Revise block diagram to physical only</td>
            <td>Diagram mixed cloud databases, servers, and mobile apps together.</td>
            <td>Redrew diagram to show only physical onboard hardware and electrical wiring.</td>
            <td><span class="status-text">Revised</span></td>
          </tr>

          <!-- Item 8 -->
          <tr>
            <td>Provide project cost &amp; sustainability</td>
            <td>Lacked financial return proof and long-term maintenance plan.</td>
            <td>Added Cost-Benefit Analysis (14-day ROI) and 4-pillar cooperative maintenance model.</td>
            <td><span class="status-text">Completed</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </main>

  <!-- Bottom Yellow / Gold Strip -->
  <footer class="footer-bottom">
    <div class="footer-left">
      Polytechnic University of the Philippines | Computer Engineering Department
    </div>
    <div class="footer-right">
      Methods of Research | Title Presentation and Defense
    </div>
  </footer>

</body>
</html>
"""

def main():
    paper_dir = os.path.abspath("paper")
    html_path = os.path.join(paper_dir, "revision_matrix_slide.html")
    png_path = os.path.join(paper_dir, "revision_matrix_slide.png")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated HTML slide at: {html_path}")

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
    print(f"Rendered Full HD 1920x1080 slide image at: {png_path}")

    # Sync to brain artifacts directory
    artifact_dir = r"C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47"
    shutil.copyfile(png_path, os.path.join(artifact_dir, "revision_matrix_slide.png"))
    print("Synced slide image to artifact directory successfully.")

if __name__ == "__main__":
    main()
