# -*- coding: utf-8 -*-
"""
Generate a Minimal, High-Impact 1-Slide Presentation for FlowJeep Cost-Benefit Analysis (CBA).
Strictly follows user directive: "dont add too much text just make it simple and minimal"
- 3 Clean, Bold Pillars:
  1. INVESTMENT: ₱3,556 CapEx + ₱115/mo OpEx (86% cheaper than commercial)
  2. SAVINGS: +₱6,775/mo Net Cash Gain (+₱260.58/day in driver take-home)
  3. PAYBACK: 14 Days (Full capital recovery in under 2 weeks)
- Ultra-clean visual layout, large bold hero numbers (56-72px), zero dense text or clutter.
- 1920x1080 Full HD slide matching PUP university presentation standards.
"""

import os
import subprocess
import shutil

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FlowJeep Cost-Benefit Analysis — Minimal Slide</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Montserrat:ital,wght@0,700;0,800;0,900;1,700&display=swap');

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
      top: 36px;
      display: flex;
      align-items: center;
      gap: 24px;
      z-index: 5;
    }

    .chart-title {
      font-family: 'Montserrat', sans-serif;
      font-size: 54px;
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

    /* Main Content Container: 3 Symmetrical Pillars */
    .pillars-container {
      position: absolute;
      left: 105px;
      top: 130px;
      width: 1710px;
      height: 870px;
      display: flex;
      gap: 32px;
      z-index: 2;
    }

    /* Individual Pillar Card */
    .pillar-card {
      flex: 1;
      background: #FAF6EF;
      border: 3.5px solid #82141A;
      border-radius: 26px;
      padding: 36px 36px 32px 36px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: 0 6px 20px rgba(0,0,0,0.04);
      position: relative;
    }

    /* Pillar Top Header */
    .pillar-tag {
      font-size: 14px;
      font-weight: 900;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      padding: 6px 16px;
      border-radius: 20px;
      width: fit-content;
      margin-bottom: 20px;
    }
    .tag-cost    { background: #FEE2E2; color: #991B1B; border: 1.5px solid #F87171; }
    .tag-benefit { background: #DCFCE7; color: #166534; border: 1.5px solid #4ADE80; }
    .tag-payback { background: #FEF3C7; color: #92400E; border: 1.5px solid #FBBF24; }

    .pillar-title {
      font-family: 'Montserrat', sans-serif;
      font-size: 26px;
      font-weight: 800;
      color: #0F172A;
      margin-bottom: 18px;
    }

    /* Big Hero Stat Box */
    .hero-stat-box {
      background: #FFFFFF;
      border-radius: 20px;
      padding: 24px;
      border: 2px solid #E2E8F0;
      margin-bottom: 24px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.02);
    }

    .hero-stat-label {
      font-size: 13px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: #64748B;
      margin-bottom: 6px;
    }

    .hero-stat-value {
      font-family: 'Montserrat', sans-serif;
      font-size: 56px;
      font-weight: 900;
      line-height: 1;
      margin-bottom: 8px;
      display: flex;
      align-items: baseline;
      gap: 6px;
    }
    .val-cost    { color: #82141A; }
    .val-benefit { color: #15803D; }
    .val-payback { color: #B45309; }

    .hero-stat-unit {
      font-size: 20px;
      font-weight: 700;
      color: #64748B;
    }

    .hero-stat-sub {
      font-size: 15px;
      font-weight: 700;
      color: #475569;
    }

    /* Breakdown Items */
    .items-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex-grow: 1;
    }

    .item-pill {
      background: #FFFFFF;
      border: 1.5px solid #E2E8F0;
      border-radius: 14px;
      padding: 14px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .item-name {
      font-size: 16.5px;
      font-weight: 700;
      color: #1E293B;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .item-val {
      font-size: 17px;
      font-weight: 800;
      font-family: 'Montserrat', sans-serif;
    }
    .ival-cost    { color: #82141A; }
    .ival-benefit { color: #15803D; }
    .ival-payback { color: #B45309; }

    /* Bottom Highlight Banner inside Pillar */
    .pillar-footer {
      margin-top: 24px;
      padding: 16px 20px;
      border-radius: 16px;
      font-size: 15px;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .footer-cost    { background: #FEE2E2; color: #7F1D1D; border: 1.5px solid #FECACA; }
    .footer-benefit { background: #DCFCE7; color: #14532D; border: 1.5px solid #BBF7D0; }
    .footer-payback { background: #FEF3C7; color: #78350F; border: 1.5px solid #FDE68A; }

    .footer-icon {
      font-size: 22px;
      font-weight: 900;
      flex-shrink: 0;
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
    <div class="chart-subtitle">Economic Feasibility (Per Vehicle)</div>
  </div>

  <!-- 3 Minimal Pillars Container -->
  <div class="pillars-container">

    <!-- PILLAR 1: TOTAL INVESTMENT (CapEx & OpEx) -->
    <div class="pillar-card">
      <div>
        <div class="pillar-tag tag-cost">1. Hardware & Setup</div>
        <div class="pillar-title">Total Investment</div>

        <!-- Hero Stat 1 -->
        <div class="hero-stat-box">
          <div class="hero-stat-label">Initial Capital Outlay (CapEx)</div>
          <div class="hero-stat-value val-cost">
            <span>₱3,556</span>
            <span class="hero-stat-unit">.64</span>
          </div>
          <div class="hero-stat-sub">One-time prototype & installation</div>
        </div>
      </div>

      <!-- Itemized Breakdown -->
      <div class="items-list">
        <div class="item-pill">
          <span class="item-name">🔌 On-Board Hardware (COTS)</span>
          <span class="item-val ival-cost">₱3,056.64</span>
        </div>
        <div class="item-pill">
          <span class="item-name">🛠️ Vehicle Mount & Wiring</span>
          <span class="item-val ival-cost">₱500.00</span>
        </div>
        <div class="item-pill">
          <span class="item-name">📶 Cellular SIM Data (Monthly)</span>
          <span class="item-val ival-cost">₱65.00 / mo</span>
        </div>
        <div class="item-pill">
          <span class="item-name">🔧 Preventive Maintenance</span>
          <span class="item-val ival-cost">₱50.00 / mo</span>
        </div>
      </div>

      <!-- Bottom Pillar Highlight -->
      <div class="pillar-footer footer-cost">
        <span class="footer-icon">⚡</span>
        <span><strong>86% lower cost</strong> than commercial telematics systems (₱25,000+).</span>
      </div>
    </div>

    <!-- PILLAR 2: MONTHLY BENEFITS (Net Savings) -->
    <div class="pillar-card">
      <div>
        <div class="pillar-tag tag-benefit">2. Operating Returns</div>
        <div class="pillar-title">Monthly Benefits</div>

        <!-- Hero Stat 2 -->
        <div class="hero-stat-box">
          <div class="hero-stat-label">Net Monthly Take-Home Gain</div>
          <div class="hero-stat-value val-benefit">
            <span>+₱6,775</span>
            <span class="hero-stat-unit">.00 / mo</span>
          </div>
          <div class="hero-stat-sub">+₱260.58 / day net cash dividend</div>
        </div>
      </div>

      <!-- Itemized Breakdown -->
      <div class="items-list">
        <div class="item-pill">
          <span class="item-name">⛽ Fuel Savings (2.7L diesel/day)</span>
          <span class="item-val ival-benefit">+₱4,550 / mo</span>
        </div>
        <div class="item-pill">
          <span class="item-name">🎫 Terminal Barker Fees Avoided</span>
          <span class="item-val ival-benefit">+₱1,300 / mo</span>
        </div>
        <div class="item-pill">
          <span class="item-name">👥 Increased Seat Turnover</span>
          <span class="item-val ival-benefit">+₱1,040 / mo</span>
        </div>
        <div class="item-pill" style="background:#F0FDF4; border-color:#86EFAC;">
          <span class="item-name" style="color:#14532D; font-weight:800;">Gross Economic Value</span>
          <span class="item-val ival-benefit">+₱6,890 / mo</span>
        </div>
      </div>

      <!-- Bottom Pillar Highlight -->
      <div class="pillar-footer footer-benefit">
        <span class="footer-icon">📈</span>
        <span>Fuel savings alone generate <strong>₱4,550/mo</strong> by eliminating empty cruising.</span>
      </div>
    </div>

    <!-- PILLAR 3: FINANCIAL AMORTIZATION (Payback Period) -->
    <div class="pillar-card">
      <div>
        <div class="pillar-tag tag-payback">3. Return on Investment</div>
        <div class="pillar-title">Payback Period</div>

        <!-- Hero Stat 3 -->
        <div class="hero-stat-box">
          <div class="hero-stat-label">Amortization Timeframe</div>
          <div class="hero-stat-value val-payback">
            <span>13.6</span>
            <span class="hero-stat-unit">Days</span>
          </div>
          <div class="hero-stat-sub">Under 2 weeks of route service</div>
        </div>
      </div>

      <!-- Itemized Breakdown -->
      <div class="items-list">
        <div class="item-pill">
          <span class="item-name">📦 Total Capital Invested</span>
          <span class="item-val" style="color:#1E293B;">₱3,556.64</span>
        </div>
        <div class="item-pill">
          <span class="item-name">💰 Net Daily Cash Dividend</span>
          <span class="item-val ival-benefit">+₱260.58 / day</span>
        </div>
        <div class="item-pill">
          <span class="item-name">⏱️ Break-Even Point</span>
          <span class="item-val ival-payback">Day 14</span>
        </div>
        <div class="item-pill" style="background:#FEF9C3; border-color:#FDE047;">
          <span class="item-name" style="color:#713F12; font-weight:800;">10-Unit Pilot Fleet Dividend</span>
          <span class="item-val ival-payback">+₱67,750 / mo</span>
        </div>
      </div>

      <!-- Bottom Pillar Highlight -->
      <div class="pillar-footer footer-payback">
        <span class="footer-icon">🎯</span>
        <span>Investment is <strong>100% recovered in 14 days</strong>, yielding pure net profit onward.</span>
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
    print(f"Generated Minimal HTML slide at: {html_path}")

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
    print(f"Rendered Minimal Full HD 1920x1080 slide image at: {png_path}")

    # Sync to brain artifacts directory
    artifact_dir = r"C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47"
    shutil.copyfile(png_path, os.path.join(artifact_dir, "cost_benefit_analysis_slide.png"))
    print("Synced minimal slide image to artifact directory successfully.")

if __name__ == "__main__":
    main()
