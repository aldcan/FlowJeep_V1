"""
Generate FlowJeep System Block Diagram matching the exact visual format
of the original manuscript diagram (rounded boxes, layout, wireless wave icons,
elbow routing, dashed feedback), but with the updated, accurate system details.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def create_block_diagram(output_path):
    fig, ax = plt.subplots(figsize=(15, 7.5), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    # Coordinate limits
    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 8.5)
    ax.axis('off')

    # Styling constants
    BOX_BORDER = '#1E293B'  # Clean dark slate
    BOX_FILL = '#FFFFFF'    # Pure white
    TEXT_COLOR = '#0F172A'
    LINE_COLOR = '#1E293B'
    LINE_WIDTH = 1.8
    CORNER_RADIUS = 0.14

    def draw_box(x, y, w, h, title, subtitle="", font_size=10.5):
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
            # Multi-line or title + subtitle
            t_lines = title.split('\n')
            s_lines = subtitle.split('\n')
            total_lines = len(t_lines) + len(s_lines)

            if total_lines == 2:
                ax.text(cx, cy + 0.17, title, ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.17, subtitle, ha='center', va='center',
                        fontsize=font_size - 1, color='#334155',
                        family='DejaVu Sans', zorder=4)
            else:
                ax.text(cx, cy + 0.22, title, ha='center', va='center',
                        fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                        family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.20, subtitle, ha='center', va='center',
                        fontsize=font_size - 1.2, color='#334155',
                        family='DejaVu Sans', zorder=4)
        else:
            lines = title.split('\n')
            if len(lines) == 1:
                ax.text(cx, cy, title, ha='center', va='center',
                        fontsize=font_size, fontweight='semibold',
                        color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            elif len(lines) == 2:
                ax.text(cx, cy + 0.16, lines[0], ha='center', va='center',
                        fontsize=font_size, fontweight='semibold',
                        color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
                ax.text(cx, cy - 0.16, lines[1], ha='center', va='center',
                        fontsize=font_size, fontweight='semibold',
                        color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            else:
                y_offsets = np.linspace(0.24, -0.24, len(lines))
                for line, yo in zip(lines, y_offsets):
                    ax.text(cx, cy + yo, line, ha='center', va='center',
                            fontsize=font_size - 0.5, color=TEXT_COLOR,
                            family='DejaVu Sans', zorder=4)

    def draw_wifi(cx, cy, size=0.45):
        # Draw the solid dot
        ax.plot([cx - size * 0.40], [cy], 'o', color=LINE_COLOR, markersize=5.5, zorder=4)
        # Draw 3 concentric arcs radiating to the right
        radii = [size * 0.35, size * 0.65, size * 0.95]
        for r in radii:
            theta = np.linspace(-np.pi / 3.0, np.pi / 3.0, 40)
            xs = cx - size * 0.40 + r * np.cos(theta)
            ys = cy + r * np.sin(theta)
            ax.plot(xs, ys, color=LINE_COLOR, lw=LINE_WIDTH * 1.1, solid_capstyle='round', zorder=4)

    # ----------------------------------------------------
    # 1. Left Column: Input Modules
    # ----------------------------------------------------
    inp_w, inp_h = 2.4, 1.15
    inp_x = 0.8
    y_gps = 6.8
    y_ir = 5.2
    y_cam = 3.6

    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h, "u-blox NEO-6M GPS\nModule", font_size=10.5)
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h, "Dual E18-D80NK IR\nPassenger Sensors", font_size=10.5)
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h, "OmniVision OV3660 /\nOV2640 Camera", font_size=10.5)

    # ----------------------------------------------------
    # 2. Center-Left Column: Microcontroller
    # ----------------------------------------------------
    mcu_w, mcu_h = 1.9, 4.6
    mcu_x = 4.3
    mcu_y = 5.2 - mcu_h/2  # Centered at 5.2, spans [2.9, 7.5]

    draw_box(mcu_x, mcu_y, mcu_w, mcu_h, "ESP32-S3 / ESP32\nMicrocontroller", font_size=11)

    # Arrows from Inputs into MCU
    for y_val in [y_gps, y_ir, y_cam]:
        ax.annotate('', xy=(mcu_x, y_val), xytext=(inp_x + inp_w, y_val),
                    arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                    zorder=2)

    # ----------------------------------------------------
    # 3. Top Row: Cellular -> Cloud -> Client
    # ----------------------------------------------------
    top_y = 6.4
    box_h_top = 1.25

    # Gaps and placements for top row:
    # MCU ends at 6.2.
    # Gap 1: [6.2, 7.4] (w=1.2, center=6.8) -> WiFi 1
    # Air780E: [7.4, 9.5] (w=2.1)
    # Gap 2: [9.5, 10.7] (w=1.2, center=10.1) -> WiFi 2
    # Firebase: [10.7, 12.8] (w=2.1)
    # Gap 3: [12.8, 14.0] (w=1.2, center=13.4) -> WiFi 3
    # Mobile App: [14.0, 16.1] (w=2.1)

    draw_wifi(6.8, top_y, size=0.42)

    air_x, air_w = 7.4, 2.1
    draw_box(air_x, top_y - box_h_top/2, air_w, box_h_top,
             "Luat Air780E 4G\nLTE Cat-1 / MQTT", font_size=10.5)

    draw_wifi(10.1, top_y, size=0.42)

    fb_x, fb_w = 10.7, 2.1
    draw_box(fb_x, top_y - box_h_top/2, fb_w, box_h_top,
             "Firebase Realtime\nDatabase", font_size=10.5)

    draw_wifi(13.4, top_y, size=0.42)

    app_x, app_w = 14.0, 2.2
    draw_box(app_x, top_y - box_h_top/2, app_w, box_h_top,
             "Mobile Application", "(Capacitor / Android\n& iOS Web)", font_size=10.5)

    # ----------------------------------------------------
    # 4. Bottom Row: Backend Server & Blynk Cloud
    # ----------------------------------------------------
    bot_y = 2.4
    srv_x, srv_w = 7.0, 3.4
    srv_h = 1.35
    draw_box(srv_x, bot_y - srv_h/2, srv_w, srv_h,
             "Backend Server", "(Flask / YOLOv8n / ML)", font_size=11)

    blynk_x, blynk_w = 10.7, 2.1
    blynk_h = 1.25
    blynk_y = 4.2  # Positioned directly beneath Firebase (fb_x = 10.7)
    draw_box(blynk_x, blynk_y - blynk_h/2, blynk_w, blynk_h,
             "Blynk IoT Cloud\n(Fleet Operator)", font_size=10.5)

    # ----------------------------------------------------
    # 5. Routing Lines & Arrows
    # ----------------------------------------------------
    # (a) Line from MCU down to Backend Server
    # Exits MCU right at y=3.7, goes right to x=6.6, down to y=bot_y, right into Backend Server at x=7.0
    mcu_exit_y = 3.6
    turn_x = 6.6
    ax.plot([mcu_x + mcu_w, turn_x, turn_x, srv_x],
            [mcu_exit_y, mcu_exit_y, bot_y, bot_y],
            color=LINE_COLOR, lw=LINE_WIDTH, zorder=2)
    ax.annotate('', xy=(srv_x, bot_y), xytext=(turn_x, bot_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)

    # (b) Line from Backend Server to Blynk Cloud
    # Exits Backend Server right at y=bot_y, goes right to x=11.75 (center of Blynk Cloud), goes up into Blynk bottom
    blynk_cx = blynk_x + blynk_w / 2.0
    ax.plot([srv_x + srv_w, blynk_cx, blynk_cx],
            [bot_y, bot_y, blynk_y - blynk_h/2],
            color=LINE_COLOR, lw=LINE_WIDTH, zorder=2)
    ax.annotate('', xy=(blynk_cx, blynk_y - blynk_h/2), xytext=(blynk_cx, bot_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)

    # (c) Arrow from Blynk Cloud straight UP to Firebase
    ax.annotate('', xy=(blynk_cx, top_y - box_h_top/2), xytext=(blynk_cx, blynk_y + blynk_h/2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14),
                zorder=2)

    # (d) Dashed FEEDBACK loop from Blynk Cloud back to Backend Server
    # Exits bottom-right of Blynk at x=12.2, goes down to y=0.8, goes left to x=8.7 (center of Backend Server), goes up into Backend Server
    fb_exit_x = 12.1
    fb_entry_x = srv_x + srv_w / 2.0
    fb_bottom_y = 0.8

    ax.plot([fb_exit_x, fb_exit_x], [blynk_y - blynk_h/2, fb_bottom_y], color=LINE_COLOR,
            lw=LINE_WIDTH, linestyle='--', dashes=(5, 4), zorder=2)
    ax.plot([fb_exit_x, fb_entry_x], [fb_bottom_y, fb_bottom_y], color=LINE_COLOR,
            lw=LINE_WIDTH, linestyle='--', dashes=(5, 4), zorder=2)
    ax.annotate('', xy=(fb_entry_x, bot_y - srv_h/2), xytext=(fb_entry_x, fb_bottom_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, linestyle='--',
                                mutation_scale=14),
                zorder=2)

    # Text label for FEEDBACK
    ax.text((fb_exit_x + fb_entry_x)/2, fb_bottom_y + 0.22, 'FEEDBACK', ha='center', va='bottom',
            fontsize=10.5, fontweight='bold', color=TEXT_COLOR, family='DejaVu Sans', zorder=4)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Diagram successfully generated at: {output_path}")

if __name__ == '__main__':
    out_file = 'flowjeep_block_diagram_manuscript_format.png'
    create_block_diagram(out_file)

    # Copy to artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    artifact_path = os.path.join(artifact_dir, out_file)
    shutil.copyfile(out_file, artifact_path)
    print(f"Copied to artifact path: {artifact_path}")
