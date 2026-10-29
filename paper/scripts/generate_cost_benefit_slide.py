# -*- coding: utf-8 -*-
"""
Generate a defense-ready 1-slide graphic for FlowJeep Cost-Benefit Analysis (CBA).
Matches PUP Engineering thesis defense visual standards:
- 1920 x 1080 Full HD 16:9 presentation slide
- PUP color scheme (Maroon, Gold, White, Slate) with University Seal
- 4 High-impact KPI Stat Cards (CapEx, OpEx, Net Monthly Benefit, 13.6-Day Payback)
- Commercial Telematics vs FlowJeep Cost Comparison table
- Tangible Daily & Monthly Economic Gains table (Malinta–Novaliches corridor)
- Bottom Amortization Formula banner
- Rendered via Microsoft Edge headless to high-resolution PNG
"""

import os
import subprocess
import shutil

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FlowJeep Cost-Benefit Analysis & Economic Feasibility</title>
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

    /* Left Side Accent Stripes (PUP Theme) */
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

    /* Main Slide Header */
    .header-area {
      position: absolute;
      left: 105px;
      top: 32px;
      display: flex;
      align-items: center;
      gap: 24px;
      z-index: 5;
    }

    .chart-title {
      font-family: 'Montserrat', sans-serif;
      font-size: 50px;
      font-weight: 900;
      color: #111111;
      letter-spacing: -1px;
      text-shadow: 2px 4px 6px rgba(0, 0, 0, 0.18);
    }

    .chart-subtitle {
      font-size: 19px;
      font-weight: 700;
      color: #721217;
      background: #FFFFFF;
      padding: 6px 20px;
      border-radius: 20px;
      border: 1.5px solid #82141A;
      box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }

    /* Main Card Box Frame */
    .card-box {
      position: absolute;
      left: 105px;
      top: 116px;
      width: 1710px;
      height: 890px;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 24px;
      z-index: 1;
      box-shadow: 0 6px 20px rgba(0,0,0,0.05);
      padding: 24px 32px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    /* 1. TOP SECTION: 4 KPI STAT CARDS */
    .kpi-row {
      display: flex;
      gap: 24px;
      width: 100%;
      height: 145px;
    }

    .kpi-card {
      flex: 1;
      background: #FFFFFF;
      border-radius: 16px;
      border: 2px solid #E2E8F0;
      padding: 16px 20px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: 0 4px 10px rgba(0,0,0,0.03);
      position: relative;
      overflow: hidden;
    }

    .kpi-card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 6px;
      height: 100%;
    }
    .kpi-capex::before   { background-color: #82141A; }
    .kpi-opex::before    { background-color: #475569; }
    .kpi-benefit::before { background-color: #16A34A; }
    .kpi-payback::before { background-color: #D97706; }

    .kpi-label {
      font-size: 13px;
      font-weight: 800;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      color: #64748B;
    }

    .kpi-value-row {
      display: flex;
      align-items: baseline;
      gap: 8px;
    }

    .kpi-value {
      font-size: 38px;
      font-weight: 900;
      font-family: 'Montserrat', sans-serif;
      line-height: 1;
    }
    .kpi-capex .kpi-value   { color: #82141A; }
    .kpi-opex .kpi-value    { color: #1E293B; }
    .kpi-benefit .kpi-value { color: #15803D; }
    .kpi-payback .kpi-value { color: #B45309; }

    .kpi-unit {
      font-size: 16px;
      font-weight: 700;
      color: #64748B;
    }

    .kpi-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 8px;
      width: fit-content;
    }
    .badge-capex   { background: #FEE2E2; color: #991B1B; }
    .badge-opex    { background: #F1F5F9; color: #334155; }
    .badge-benefit { background: #DCFCE7; color: #166534; }
    .badge-payback { background: #FEF3C7; color: #92400E; }

    /* 2. MIDDLE SECTION: TWO SIDE-BY-SIDE PANELS */
    .content-grid {
      display: flex;
      gap: 28px;
      width: 100%;
      height: 520px;
    }

    .panel {
      flex: 1;
      background: #FFFFFF;
      border-radius: 18px;
      border: 2px solid #E2E8F0;
      padding: 22px 24px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.03);
      display: flex;
      flex-direction: column;
    }

    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 2px solid #F1F5F9;
      padding-bottom: 12px;
      margin-bottom: 16px;
    }

    .panel-title {
      font-family: 'Montserrat', sans-serif;
      font-size: 20px;
      font-weight: 800;
      color: #0F172A;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .panel-pill {
      font-size: 12px;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: 12px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    .pill-red  { background: #FEE2E2; color: #991B1B; }
    .pill-green { background: #DCFCE7; color: #166534; }

    /* Tables inside Panels */
    .data-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0;
      font-size: 14.5px;
    }

    .data-table th {
      background: #F8FAFC;
      color: #475569;
      font-weight: 800;
      text-align: left;
      padding: 10px 14px;
      font-size: 12.5px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      border-bottom: 2px solid #E2E8F0;
    }
    .data-table th:last-child { text-align: right; }

    .data-table td {
      padding: 12px 14px;
      border-bottom: 1px solid #F1F5F9;
      color: #1E293B;
      font-weight: 500;
      vertical-align: middle;
    }
    .data-table td:last-child { text-align: right; font-weight: 700; }

    .data-table tr:last-child td {
      border-bottom: none;
    }

    .table-highlight-row {
      background-color: #FAF5FF;
      font-weight: 700 !important;
    }
    .table-total-row {
      background-color: #F8FAFC;
      font-weight: 800 !important;
      border-top: 2px solid #CBD5E1;
    }

    .tag-saved {
      color: #15803D;
      font-weight: 800;
      background: #DCFCE7;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 13px;
    }

    .tag-cost {
      color: #991B1B;
      font-weight: 800;
      background: #FEE2E2;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 13px;
    }

    /* Bullet insight lists */
    .insight-box {
      margin-top: 14px;
      background: #F8FAFC;
      border-radius: 12px;
      padding: 12px 16px;
      border-left: 4px solid #82141A;
      font-size: 13.5px;
      color: #334155;
      line-height: 1.45;
    }
    .insight-box strong { color: #0F172A; }

    /* 3. BOTTOM SECTION: AMORTIZATION BANNER */
    .bottom-banner {
      width: 100%;
      height: 98px;
      background: #FFFFFF;
      border-radius: 16px;
      border: 2px solid #E2E8F0;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 28px;
      box-shadow: 0 4px 10px rgba(0,0,0,0.02);
    }

    .formula-area {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .formula-badge {
      background: #82141A;
      color: #FFFFFF;
      font-weight: 800;
      font-size: 13px;
      padding: 6px 14px;
      border-radius: 8px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .formula-math {
      font-size: 17px;
      font-weight: 700;
      color: #1E293B;
      font-family: 'Inter', sans-serif;
    }
    .formula-math span.math-res {
      color: #B45309;
      font-weight: 900;
      font-size: 20px;
    }

    .verdict-area {
      display: flex;
      align-items: center;
      gap: 12px;
      background: #F0FDF4;
      border: 1.5px solid #BBF7D0;
      padding: 8px 18px;
      border-radius: 12px;
    }

    .verdict-icon {
      width: 28px;
      height: 28px;
      background: #16A34A;
      color: #FFFFFF;
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      font-weight: 900;
    }

    .verdict-text {
      font-size: 14.5px;
      font-weight: 800;
      color: #14532D;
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

  <!-- Header Title -->
  <div class="header-area">
    <h1 class="chart-title">Cost-Benefit Analysis</h1>
    <div class="chart-subtitle">Economic Feasibility & ROI Case Study (MAVANODA Paratransit Fleet)</div>
  </div>

  <!-- Card Frame Box -->
  <div class="card-box">

    <!-- 1. TOP KPI ROW -->
    <div class="kpi-row">
      <!-- Card 1: Initial Investment -->
      <div class="kpi-card kpi-capex">
        <div class="kpi-label">Initial Investment (CapEx)</div>
        <div class="kpi-value-row">
          <span class="kpi-value">₱3,556</span>
          <span class="kpi-unit">.64 / unit</span>
        </div>
        <div class="kpi-badge badge-capex">
          <span>↓ 85.8% Lower than Commercial Systems (₱25k+)</span>
        </div>
      </div>

      <!-- Card 2: Monthly Operating Expense -->
      <div class="kpi-card kpi-opex">
        <div class="kpi-label">Monthly Operating Cost (OpEx)</div>
        <div class="kpi-value-row">
          <span class="kpi-value">₱115</span>
          <span class="kpi-unit">.00 / month</span>
        </div>
        <div class="kpi-badge badge-opex">
          <span>&lt; 0.5% of Monthly Gross Earnings</span>
        </div>
      </div>

      <!-- Card 3: Net Monthly Economic Gain -->
      <div class="kpi-card kpi-benefit">
        <div class="kpi-label">Net Monthly Financial Dividend</div>
        <div class="kpi-value-row">
          <span class="kpi-value">+₱6,775</span>
          <span class="kpi-unit">.00 / month</span>
        </div>
        <div class="kpi-badge badge-benefit">
          <span>+₱260.58 / Day in Driver Net Take-Home Pay</span>
        </div>
      </div>

      <!-- Card 4: Payback Period -->
      <div class="kpi-card kpi-payback">
        <div class="kpi-label">Amortized Payback Period</div>
        <div class="kpi-value-row">
          <span class="kpi-value">13.6</span>
          <span class="kpi-unit">Days</span>
        </div>
        <div class="kpi-badge badge-payback">
          <span>Full CapEx Recovery in Under 2 Weeks</span>
        </div>
      </div>
    </div>

    <!-- 2. MIDDLE CONTENT GRID -->
    <div class="content-grid">

      <!-- Panel 1: Cost Structure & Commercial Comparison -->
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">
            <span>Expenditure Structure (CapEx vs. OpEx)</span>
          </div>
          <span class="panel-pill pill-red">Cost Side</span>
        </div>

        <table class="data-table">
          <thead>
            <tr>
              <th>Expense Category / Component</th>
              <th>Commercial Benchmark</th>
              <th>FlowJeep Actual</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>On-board Telematics Edge Hardware</td>
              <td>₱25,000.00 / unit</td>
              <td><span class="tag-cost">₱3,056.64</span></td>
            </tr>
            <tr>
              <td>Vehicle Installation & Harnessing</td>
              <td>₱3,500.00 / unit</td>
              <td><span class="tag-cost">₱500.00</span></td>
            </tr>
            <tr class="table-total-row">
              <td><strong>Total Initial Capital Outlay (CapEx)</strong></td>
              <td><strong>₱28,500.00</strong></td>
              <td><strong>₱3,556.64</strong></td>
            </tr>
            <tr>
              <td>Monthly Cellular SIM Data Package</td>
              <td>₱800.00 / mo (Video)</td>
              <td><span class="tag-cost">₱65.00 / mo</span></td>
            </tr>
            <tr>
              <td>Preventive Cleaning & Fuse Reserve</td>
              <td>₱400.00 / mo (Vendor)</td>
              <td><span class="tag-cost">₱50.00 / mo</span></td>
            </tr>
            <tr class="table-total-row">
              <td><strong>Total Monthly Recurring Cost (OpEx)</strong></td>
              <td><strong>₱1,200.00 / mo</strong></td>
              <td><strong>₱115.00 / mo</strong></td>
            </tr>
          </tbody>
        </table>

        <div class="insight-box">
          <strong>Key Engineering Cost Drivers:</strong>
          Utilizes off-the-shelf COTS electronics (ESP32-CAM, Luat Air780E LTE Cat-1, u-blox NEO-6M, XL4015 buck). Lightweight MQTT telemetry (< 1.5 GB/mo) avoids continuous video streaming bandwidth fees.
        </div>
      </div>

      <!-- Panel 2: Tangible Daily & Monthly Economic Gains -->
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">
            <span>Quantified Economic Gains (Per Vehicle)</span>
          </div>
          <span class="panel-pill pill-green">Benefit Side</span>
        </div>

        <table class="data-table">
          <thead>
            <tr>
              <th>Operational Benefit Mechanism</th>
              <th>Daily Impact</th>
              <th>Monthly Total (26 Days)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>
                <strong>Cruising Fuel Reduction ("Patok" Avoidance)</strong><br>
                <small style="color:#64748B;">Eliminates empty wandering; saves 2.7L diesel/day @ ₱65/L</small>
              </td>
              <td><span class="tag-saved">+₱175.00 / day</span></td>
              <td>+₱4,550.00 / mo</td>
            </tr>
            <tr>
              <td>
                <strong>Terminal Dispatch & Barker Fee Avoidance</strong><br>
                <small style="color:#64748B;">Direct commuter wait signals bypass informal terminal barkers</small>
              </td>
              <td><span class="tag-saved">+₱50.00 / day</span></td>
              <td>+₱1,300.00 / mo</td>
            </tr>
            <tr>
              <td>
                <strong>Reduced Deadheading & Intermediate Boarding</strong><br>
                <small style="color:#64748B;">Capacity transparency increases pickups along General Luis St.</small>
              </td>
              <td><span class="tag-saved">+₱40.00 / day</span></td>
              <td>+₱1,040.00 / mo</td>
            </tr>
            <tr class="table-highlight-row">
              <td><strong>Gross Economic Value Generated</strong></td>
              <td><strong>+₱265.00 / day</strong></td>
              <td><strong>+₱6,890.00 / mo</strong></td>
            </tr>
            <tr class="table-total-row">
              <td><strong>Net Financial Gain (Gross Benefit − Monthly OpEx)</strong></td>
              <td><strong style="color:#15803D;">+₱260.58 / day</strong></td>
              <td><strong style="color:#15803D; font-size:16px;">+₱6,775.00 / mo</strong></td>
            </tr>
          </tbody>
        </table>

        <div class="insight-box" style="border-left-color: #16A34A;">
          <strong>Cooperative Fleet Impact:</strong>
          For a pilot fleet of 10 jeepneys, FlowJeep generates <strong>+₱67,750.00 in net monthly cash dividends</strong> for cooperative drivers while conserving over <strong>700 liters of diesel fuel</strong> each month.
        </div>
      </div>

    </div>

    <!-- 3. BOTTOM BANNER -->
    <div class="bottom-banner">
      <div class="formula-area">
        <div class="formula-badge">Payback Formula</div>
        <div class="formula-math">
          Payback Period = 
          <span>CapEx (₱3,556.64)</span> ÷ 
          <span>Net Daily Gain (₱260.58 / day)</span> = 
          <span class="math-res">13.6 Operational Days</span>
        </div>
      </div>

      <div class="verdict-area">
        <div class="verdict-icon">✓</div>
        <div class="verdict-text">Feasible: Investment fully amortized within 2 weeks of active route service</div>
      </div>
    </div>

  </div>

</body>
</html>
"""

def main():
    paper_dir = os.path.abspath("paper")
    html_path = os.path.join(paper_dir, "cost_benefit_analysis_slide.html")
    png_path = os.path.join(paper_dir, "cost_benefit_analysis_slide.png")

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
    shutil.copyfile(png_path, os.path.join(artifact_dir, "cost_benefit_analysis_slide.png"))
    print("Synced slide image to artifact directory successfully.")

if __name__ == "__main__":
    main()
