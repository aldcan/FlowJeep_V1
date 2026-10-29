# -*- coding: utf-8 -*-
"""
Generate the Perfect FlowJeep Software Block Diagram with explicit Commuter <-> Driver App connection.
Explicitly highlights the real-time operational loop between commuters and drivers:
- Commuter Mobile App <---> Driver Cockpit App: Direct bidirectional link for "I'm Waiting" pickup pings,
  live in-cab seat capacity, approach radar, and boarding acknowledgement.
- Both apps synchronize via Firebase Realtime Database.
- Operator Portal dispatches headway advisories to the Driver Cockpit App.
- Conforms strictly to existing manuscript block diagram layout and visual standards.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def generate_software_block_diagram(output_path):
    # Dimensions: 17.2 x 9.0 inches, 300 DPI
    fig, ax = plt.subplots(figsize=(17.2, 9.0), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 17.6)
    ax.set_ylim(0, 9.2)
    ax.axis('off')

    # Styling Constants matching existing block diagrams
    BOX_BORDER = '#1E293B'      # Dark slate border
    BOX_FILL = '#FFFFFF'        # Pure white fill
    TEXT_COLOR = '#0F172A'      # Deep charcoal text
    SUB_COLOR = '#334155'       # Dark slate subtitle
    LINE_COLOR = '#1E293B'      # Signal line color
    LINE_WIDTH = 1.9
    CORNER_RADIUS = 0.14

    def draw_box(x, y, w, h, title, subtitle="", font_size=10.0, is_mcu=False):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.0,rounding_size={CORNER_RADIUS}",
            facecolor=BOX_FILL,
            edgecolor=BOX_BORDER,
            linewidth=LINE_WIDTH,
            zorder=3
        )
        ax.add_patch(box)

        cx = x + w / 2.0
        cy = y + h / 2.0

        if subtitle:
            t_lines = title.split('\n')
            s_lines = subtitle.split('\n')
            total = len(t_lines) + len(s_lines)

            if total == 2:
                ax.text(cx, cy + 0.18, title, ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.18, subtitle, ha='center', va='center',
                        fontsize=font_size - 1.2, fontweight='medium', color=SUB_COLOR,
                        family='DejaVu Sans', zorder=4)
            elif total == 3:
                ax.text(cx, cy + 0.25, title, ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                sub_y = [cy - 0.05, cy - 0.28] if len(s_lines) == 2 else [cy + 0.02, cy - 0.22]
                for line, sy in zip(s_lines, sub_y):
                    ax.text(cx, sy, line, ha='center', va='center',
                            fontsize=font_size - 1.4, fontweight='medium', color=SUB_COLOR,
                            family='DejaVu Sans', zorder=4)
            else:
                ax.text(cx, cy + 0.40, title, ha='center', va='center',
                        fontsize=font_size + 0.5, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                y_offs = np.linspace(0.12, -0.40, len(s_lines))
                for line, yo in zip(s_lines, y_offs):
                    ax.text(cx, cy + yo, line, ha='center', va='center',
                            fontsize=font_size - 1.3, fontweight='medium', color=SUB_COLOR,
                            family='DejaVu Sans', zorder=4)
        else:
            lines = title.split('\n')
            if len(lines) == 1:
                ax.text(cx, cy, lines[0], ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
            elif len(lines) == 2:
                ax.text(cx, cy + 0.17, lines[0], ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.17, lines[1], ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)

    # -------------------------------------------------------------------------
    # 1. Left Column: 3 Input Processing Firmware Modules
    # -------------------------------------------------------------------------
    inp_x = 0.6
    inp_w = 2.6
    inp_h = 1.25
    y_gps = 7.1
    y_ir = 5.3
    y_cam = 3.5

    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h,
             "NMEA GPS Parser", "(TinyGPS++ / UART1 Driver)", font_size=10.0)
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h,
             "Dual IR Directional FSM", "(GPIO 4/5 Interrupt Handler)", font_size=10.0)
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h,
             "Doorway Image Capture", "(OV3660 DVP & JPEG Buffer)", font_size=10.0)

    # -------------------------------------------------------------------------
    # 2. Center-Left Column: ESP32 Edge Firmware Engine
    # -------------------------------------------------------------------------
    mcu_x = 4.1
    mcu_w = 2.3
    mcu_h = 4.8
    mcu_y = 5.3 - mcu_h/2  # Centered at 5.3, spans [2.90, 7.70]

    draw_box(mcu_x, mcu_y, mcu_w, mcu_h,
             "ESP32 Edge Firmware",
             "Dual-Core FreeRTOS Engine\nEvent Aggregator & Driver\nLittleFS Offline Flash Cache",
             font_size=11.0, is_mcu=True)

    # Arrows from 3 inputs into ESP32 Edge Firmware
    for y_val in [y_gps, y_ir, y_cam]:
        ax.annotate('', xy=(mcu_x, y_val), xytext=(inp_x + inp_w, y_val),
                    arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                    zorder=2)

    # Signal path labels between inputs and MCU
    ax.text((inp_x + inp_w + mcu_x)/2, y_gps + 0.16, "NMEA Sentences", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')
    ax.text((inp_x + inp_w + mcu_x)/2, y_ir + 0.16, "Interrupt Signals", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')
    ax.text((inp_x + inp_w + mcu_x)/2, y_cam + 0.16, "DVP Snapshot Frames", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # -------------------------------------------------------------------------
    # 3. Upper Middle Row: Cellular MQTT Client & Firebase RTDB
    # -------------------------------------------------------------------------
    top_y = 7.1
    box_h_top = 1.30

    air_x, air_w = 7.3, 2.3
    draw_box(air_x, top_y - box_h_top/2, air_w, box_h_top,
             "Cellular MQTT Client", "(Luat Air780E Driver\nTLS Port 8883)", font_size=10.0)

    fb_x, fb_w = 10.5, 2.4
    draw_box(fb_x, top_y - box_h_top/2, fb_w, box_h_top,
             "Firebase Realtime\nDatabase", "(Normalized JSON Hub\nSingapore Region)", font_size=10.0)

    # -------------------------------------------------------------------------
    # 4. Right Column: COMMUTER MOBILE APP & DRIVER COCKPIT APP
    # (Directly linked vertically as user-facing paratransit ecosystem)
    # -------------------------------------------------------------------------
    cli_x, cli_w = 14.1, 2.8
    cli_h = 1.30

    # 4a. Commuter Mobile App (Top Right, y = 7.1)
    y_commuter = 7.1
    draw_box(cli_x, y_commuter - cli_h/2, cli_w, cli_h,
             "Commuter Mobile App", "(React 19 / Capacitor PWA\nLive Radar & Occupancy Gauge)", font_size=9.8)

    # 4b. Driver Cockpit App (Middle Right, y = 4.6)
    y_driver = 4.6
    draw_box(cli_x, y_driver - cli_h/2, cli_w, cli_h,
             "Driver Cockpit App", "(React 19 / DriverInterface\nIn-Cab Gauge & Pickup Radar)", font_size=9.8)

    # -------------------------------------------------------------------------
    # 5. Middle Column (Directly Beneath Firebase): Operator Portal
    # -------------------------------------------------------------------------
    op_x, op_w = 10.5, 2.4
    op_h = 1.30
    mid_y = 4.6
    draw_box(op_x, mid_y - op_h/2, op_w, op_h,
             "Operator Portal", "(MAVANODA Web Console\nFleet Dispatch Radar)", font_size=10.0)

    # -------------------------------------------------------------------------
    # 6. Bottom Row: Backend AI Server
    # -------------------------------------------------------------------------
    bot_y = 2.2
    srv_x, srv_w = 7.1, 3.2
    srv_h = 1.45
    draw_box(srv_x, bot_y - srv_h/2, srv_w, srv_h,
             "Backend AI Server", "(Flask / YOLOv8n / ML\nRandom Forest & OSRM)", font_size=10.5)

    # -------------------------------------------------------------------------
    # 7. Routing Lines & Arrows
    # -------------------------------------------------------------------------
    # (a) MCU top-right exit to Cellular MQTT Client
    ax.annotate('', xy=(air_x, top_y), xytext=(mcu_x + mcu_w, top_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text((mcu_x + mcu_w + air_x)/2, top_y + 0.18, "UART2 / AT", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (b) Cellular MQTT Client to Firebase RTDB
    ax.annotate('', xy=(fb_x, top_y), xytext=(air_x + air_w, top_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text((air_x + air_w + fb_x)/2, top_y + 0.18, "4G LTE / MQTT", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (c) Firebase RTDB to Commuter Mobile App
    ax.annotate('', xy=(cli_x, top_y), xytext=(fb_x + fb_w, top_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text((fb_x + fb_w + cli_x)/2, top_y + 0.18, "WebSocket / SSE", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (d) DIRECT COMMUTER <-> DRIVER INTERACTION (Real-Time Passenger-Driver Handshake)
    cli_cx = cli_x + cli_w / 2.0
    com_bot_y = y_commuter - cli_h / 2.0  # Bottom of Commuter box
    drv_top_y = y_driver + cli_h / 2.0    # Top of Driver box
    mid_gap_y = (com_bot_y + drv_top_y) / 2.0

    # Downward arrow: Commuter to Driver ("I'm Waiting" Pickup Ping)
    ax.annotate('', xy=(cli_cx - 0.35, drv_top_y), xytext=(cli_cx - 0.35, com_bot_y),
                arrowprops=dict(arrowstyle="-|>", color='#B45309', lw=LINE_WIDTH, mutation_scale=14),
                zorder=3)
    # Upward arrow: Driver to Commuter (Live Vehicle Telemetry & Approach Radar)
    ax.annotate('', xy=(cli_cx + 0.35, com_bot_y), xytext=(cli_cx + 0.35, drv_top_y),
                arrowprops=dict(arrowstyle="-|>", color='#0369A1', lw=LINE_WIDTH, mutation_scale=14),
                zorder=3)

    # Centered Informational Pill Badge between the two arrows
    pill_w = 2.5
    pill_h = 0.44
    pill_box = patches.FancyBboxPatch(
        (cli_cx - pill_w/2.0, mid_gap_y - pill_h/2.0), pill_w, pill_h,
        boxstyle="round,pad=0.0,rounding_size=0.08",
        facecolor='#FFFFFF', edgecolor='#1E293B', linewidth=1.2, zorder=4
    )
    ax.add_patch(pill_box)
    ax.text(cli_cx, mid_gap_y + 0.08, "• Down: \"I'm Waiting\" Pickup Pings",
            ha='center', va='center', fontsize=7.2, fontweight='bold', color='#B45309', family='DejaVu Sans', zorder=5)
    ax.text(cli_cx, mid_gap_y - 0.10, "• Up: Vehicle Radar & Seat Capacity",
            ha='center', va='center', fontsize=7.2, fontweight='bold', color='#0369A1', family='DejaVu Sans', zorder=5)

    # (e) Line from MCU bottom-right down to Backend Server
    mcu_exit_y = 3.6
    turn_x = 6.8
    ax.plot([mcu_x + mcu_w, turn_x, turn_x, srv_x],
            [mcu_exit_y, mcu_exit_y, bot_y, bot_y],
            color=LINE_COLOR, lw=LINE_WIDTH, zorder=2)
    ax.annotate('', xy=(srv_x, bot_y), xytext=(turn_x, bot_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text(turn_x + 0.12, (mcu_exit_y + bot_y)/2, "Snapshot / Ingest", ha='left', va='center',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (f) Line from Backend Server to Operator Portal
    op_cx = op_x + op_w / 2.0
    ax.plot([srv_x + srv_w, op_cx, op_cx],
            [bot_y, bot_y, mid_y - op_h/2],
            color=LINE_COLOR, lw=LINE_WIDTH, zorder=2)
    ax.annotate('', xy=(op_cx, mid_y - op_h/2), xytext=(op_cx, bot_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text((srv_x + srv_w + op_cx)/2, bot_y + 0.16, "Enriched Telemetry", ha='center', va='bottom',
            fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (g) Arrow from Operator Portal straight UP to Firebase Realtime Database
    ax.annotate('', xy=(op_cx, top_y - box_h_top/2), xytext=(op_cx, mid_y + op_h/2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text(op_cx + 0.12, (mid_y + op_h/2 + top_y - box_h_top/2)/2, "Real-Time Sync",
            ha='left', va='center', fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (h) Horizontal Connection: Operator Portal to Driver Cockpit App
    ax.annotate('', xy=(cli_x, mid_y), xytext=(op_x + op_w, mid_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)
    ax.text((op_x + op_w + cli_x)/2, mid_y + 0.18, "Dispatch Headway Advisory",
            ha='center', va='bottom', fontsize=8.0, color='#475569', family='DejaVu Sans')

    # (i) Dashed FEEDBACK loop from Operator Portal back to Backend Server
    fb_exit_x = op_x + op_w - 0.2
    fb_entry_x = srv_x + srv_w / 2.0
    fb_bottom_y = 0.8

    ax.plot([fb_exit_x, fb_exit_x], [mid_y - op_h/2, fb_bottom_y], color=LINE_COLOR,
            lw=LINE_WIDTH, linestyle='--', dashes=(5, 4), zorder=2)
    ax.plot([fb_exit_x, fb_entry_x], [fb_bottom_y, fb_bottom_y], color=LINE_COLOR,
            lw=LINE_WIDTH, linestyle='--', dashes=(5, 4), zorder=2)
    ax.annotate('', xy=(fb_entry_x, bot_y - srv_h/2), xytext=(fb_entry_x, fb_bottom_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, linestyle='--',
                                mutation_scale=14),
                zorder=2)

    # Text label for FEEDBACK
    ax.text((fb_exit_x + fb_entry_x)/2, fb_bottom_y + 0.20, 'FEEDBACK / RETRAINING',
            ha='center', va='bottom', fontsize=9.5, fontweight='bold', color=TEXT_COLOR,
            family='DejaVu Sans', zorder=4)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Software Block Diagram successfully generated and saved to: {output_path}")

if __name__ == '__main__':
    figures_dir = os.path.join("paper", "figures")
    os.makedirs(figures_dir, exist_ok=True)

    out_file = os.path.join(figures_dir, 'flowjeep_software_block_diagram.png')
    generate_software_block_diagram(out_file)

    # Sync to brain artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    art_path = os.path.join(artifact_dir, 'flowjeep_software_block_diagram.png')
    try:
        shutil.copyfile(out_file, art_path)
        print(f"Synced to artifact: {art_path}")
    except Exception as e:
        print(f"Error copying to artifact: {e}")
