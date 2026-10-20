"""
Generate FlowJeep Pure Hardware Block Diagram.
Conforms strictly to engineering thesis standards:
1. ONLY physical hardware modules, components, and interconnections (NO software, NO cloud, NO databases, NO ML algorithms, NO apps).
2. Blynk is completely removed.
3. Solid WIRED serial connection (UART TX/RX) between ESP32 and Luat Air780E cellular module.
4. Clean, minimalist manuscript aesthetic (crisp rounded boxes, black/slate outlines, pure white background, clear signal and power buses).
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def create_hardware_block_diagram(output_path):
    # Dimensions: 15 x 8.5 inches, 300 DPI
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 9.2)
    ax.axis('off')

    # Styling constants
    BOX_BORDER = '#1E293B'  # Clean dark slate
    BOX_FILL = '#FFFFFF'    # Pure white
    PWR_FILL = '#F8FAFC'    # Very subtle slate for power
    TEXT_COLOR = '#0F172A'
    LINE_COLOR = '#1E293B'
    PWR_LINE_COLOR = '#DC2626' # Red for power bus
    LINE_WIDTH = 1.8
    CORNER_RADIUS = 0.14

    def draw_box(x, y, w, h, title, subtitle="", detail="", font_size=10.5, facecolor=BOX_FILL, border_color=BOX_BORDER, linestyle='-'):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.0,rounding_size={CORNER_RADIUS}",
            facecolor=facecolor,
            edgecolor=border_color,
            linewidth=LINE_WIDTH,
            linestyle=linestyle,
            zorder=3
        )
        ax.add_patch(box)

        cx = x + w / 2.0
        cy = y + h / 2.0

        if detail:
            ax.text(cx, cy + 0.28, title, ha='center', va='center',
                    fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                    family='DejaVu Sans', zorder=4)
            ax.text(cx, cy, subtitle, ha='center', va='center',
                    fontsize=font_size - 1.2, color='#334155',
                    family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.28, detail, ha='center', va='center',
                    fontsize=font_size - 2.0, color='#64748B',
                    family='DejaVu Sans', zorder=4)
        elif subtitle:
            ax.text(cx, cy + 0.16, title, ha='center', va='center',
                    fontsize=font_size, fontweight='bold', color=TEXT_COLOR,
                    family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.18, subtitle, ha='center', va='center',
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

    # =========================================================================
    # 1. TOP SECTION: POWER REGULATION & CONDITIONING SUBSYSTEM
    # =========================================================================
    pwr_y = 7.7
    pwr_h = 1.05

    # Outer container outline for Power Subsystem
    pwr_container = patches.FancyBboxPatch(
        (0.6, 7.0), 15.3, 2.0,
        boxstyle="round,pad=0.0,rounding_size=0.18",
        facecolor='#F8FAFC',
        edgecolor='#94A3B8',
        linewidth=1.2,
        linestyle='--',
        zorder=1
    )
    ax.add_patch(pwr_container)
    ax.text(1.0, 8.78, "VEHICLE POWER REGULATION & PROTECTION SUBSYSTEM",
            fontsize=9.5, fontweight='bold', color='#475569', family='DejaVu Sans', zorder=2)

    # Block 1: 12V Vehicle Battery
    draw_box(0.9, pwr_y - pwr_h/2, 2.2, pwr_h, "12V DC Battery", "Jeepney Power Supply", font_size=10)

    # Arrow 1 -> 2
    ax.annotate('', xy=(3.5, pwr_y), xytext=(3.1, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=12), zorder=3)

    # Block 2: Rocker Switch
    draw_box(3.5, pwr_y - pwr_h/2, 2.0, pwr_h, "12V Rocker Switch", "Main Latching (SW1)", font_size=10)

    # Arrow 2 -> 3
    ax.annotate('', xy=(5.9, pwr_y), xytext=(5.5, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=12), zorder=3)

    # Block 3: Fuse & Protection
    draw_box(5.9, pwr_y - pwr_h/2, 2.6, pwr_h, "Circuit Protection", "3A Fuse & 1N5408 Diode", "1.5KE27CA TVS Diode", font_size=9.5)

    # Arrow 3 -> 4
    ax.annotate('', xy=(8.9, pwr_y), xytext=(8.5, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=12), zorder=3)

    # Block 4: XL4015 Buck Converter
    draw_box(8.9, pwr_y - pwr_h/2, 2.8, pwr_h, "XL4015 Buck Converter", "5A DC-DC Step-Down", "470µF / 1000µF Filters", font_size=9.5)

    # Arrow 4 -> 5
    ax.annotate('', xy=(12.1, pwr_y), xytext=(11.7, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=12), zorder=3)

    # Block 5: Regulated 5V Rail
    draw_box(12.1, pwr_y - pwr_h/2, 3.4, pwr_h, "Regulated 5.0V DC Rail", "VCC System Power Bus", "Distributes to all modules", font_size=10, border_color='#B91C1C')

    # =========================================================================
    # 2. MAIN HARDWARE MODULES (INPUT PERIPHERALS, MCU, TELECOM, CONTROLS)
    # =========================================================================

    # Central Processing Unit: ESP32-CAM / ESP32 Microcontroller
    mcu_x, mcu_w = 6.2, 3.6
    mcu_y, mcu_h = 1.2, 5.0

    mcu_box = patches.FancyBboxPatch(
        (mcu_x, mcu_y), mcu_w, mcu_h,
        boxstyle="round,pad=0.0,rounding_size=0.18",
        facecolor='#FFFFFF',
        edgecolor='#0F172A',
        linewidth=2.2,
        zorder=3
    )
    ax.add_patch(mcu_box)

    # MCU Text & Labeling
    mcu_cx = mcu_x + mcu_w / 2.0
    ax.text(mcu_cx, mcu_y + mcu_h - 0.45, "ESP32-CAM / ESP32-S3",
            ha='center', va='center', fontsize=12, fontweight='bold', color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
    ax.text(mcu_cx, mcu_y + mcu_h - 0.78, "Edge Microcontroller (U1)",
            ha='center', va='center', fontsize=10, fontweight='semibold', color='#2563EB', family='DejaVu Sans', zorder=4)

    # Internal sub-blocks / features inside ESP32
    mcu_features = [
        "• Dual-Core Xtensa LX6 @ 240 MHz",
        "• 520 KB SRAM + 4 MB / 8 MB PSRAM",
        "• Hardware UART0, UART1, UART2",
        "• GPIO Interrupt Controllers",
        "• 8-Bit DVP High-Speed Camera Bus",
        "• Directional State Machine Firmware"
    ]
    feat_y = mcu_y + mcu_h - 1.3
    for f in mcu_features:
        ax.text(mcu_x + 0.35, feat_y, f, fontsize=8.5, color='#334155', family='DejaVu Sans', zorder=4)
        feat_y -= 0.35

    # -------------------------------------------------------------------------
    # LEFT COLUMN: INPUT SENSING PERIPHERALS
    # -------------------------------------------------------------------------
    inp_x, inp_w = 0.8, 3.4
    inp_h = 1.25

    # Input 1: GPS Receiver
    y_gps = 5.2
    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h,
             "u-blox NEO-6M GPS (U4)", "GY-NEO6MV2 Module", "External SMA Active Patch Antenna", font_size=10)

    # Line from GPS to MCU (UART)
    ax.annotate('', xy=(mcu_x, y_gps), xytext=(inp_x + inp_w, y_gps),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.text((inp_x + inp_w + mcu_x)/2, y_gps + 0.16, "UART1 (9600 bps)",
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#1E40AF', family='DejaVu Sans', zorder=4)
    ax.text((inp_x + inp_w + mcu_x)/2, y_gps - 0.22, "NMEA 0183 ($GPRMC)",
            ha='center', va='top', fontsize=8, color='#475569', family='DejaVu Sans', zorder=4)

    # Input 2: Dual IR Sensors
    y_ir = 3.4
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h,
             "Dual E18-D80NK Sensors", "Photoelectric IR Beams (IR1 & IR2)", "Doorway Threshold Entry / Exit Pair", font_size=10)

    # Line from IR to MCU (GPIO Interrupts)
    ax.annotate('', xy=(mcu_x, y_ir), xytext=(inp_x + inp_w, y_ir),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.text((inp_x + inp_w + mcu_x)/2, y_ir + 0.16, "GPIO 13 / 14 (Interrupts)",
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#1E40AF', family='DejaVu Sans', zorder=4)
    ax.text((inp_x + inp_w + mcu_x)/2, y_ir - 0.22, "Active-LOW Beam Pulse",
            ha='center', va='top', fontsize=8, color='#475569', family='DejaVu Sans', zorder=4)

    # Input 3: OmniVision Camera Module
    y_cam = 1.6
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h,
             "OmniVision OV3660 / OV2640", "Doorway Camera Module", "FPC 24-Pin Extension Cable", font_size=10)

    # Line from Camera to MCU (DVP Bus)
    ax.annotate('', xy=(mcu_x, y_cam), xytext=(inp_x + inp_w, y_cam),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.text((inp_x + inp_w + mcu_x)/2, y_cam + 0.16, "8-Bit DVP / SCCB Bus",
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#1E40AF', family='DejaVu Sans', zorder=4)
    ax.text((inp_x + inp_w + mcu_x)/2, y_cam - 0.22, "JPEG Snapshot Frame",
            ha='center', va='top', fontsize=8, color='#475569', family='DejaVu Sans', zorder=4)

    # -------------------------------------------------------------------------
    # RIGHT COLUMN: CELLULAR MODEM (SOLID WIRED UART) & SYSTEM CONTROLS
    # -------------------------------------------------------------------------
    out_x, out_w = 11.8, 3.8
    out_h = 2.0

    # Block: Luat Air780E Cellular Breakout
    y_air = 4.7
    draw_box(out_x, y_air - out_h/2, out_w, out_h,
             "Luat Air780E Cellular Module (U2)", "LTE Cat-1 Wireless Breakout", "Nano SIM Slot + SMA 4G Antenna", font_size=10.5)

    # Solid WIRED Connection: ESP32 <---> Luat Air780E
    ax.annotate('', xy=(out_x, y_air + 0.25), xytext=(mcu_x + mcu_w, y_air + 0.25),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.annotate('', xy=(mcu_x + mcu_w, y_air - 0.25), xytext=(out_x, y_air - 0.25),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    ax.text((mcu_x + mcu_w + out_x)/2, y_air + 0.44, "HARDWARE WIRED",
            ha='center', va='bottom', fontsize=9, fontweight='bold', color='#B91C1C', family='DejaVu Sans', zorder=4)
    ax.text((mcu_x + mcu_w + out_x)/2, y_air + 0.05, "UART2 (115200 bps)",
            ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1E40AF', family='DejaVu Sans', zorder=4)
    ax.text((mcu_x + mcu_w + out_x)/2, y_air - 0.50, "AT Command / IP Bus",
            ha='center', va='top', fontsize=8, color='#475569', family='DejaVu Sans', zorder=4)

    # RF Wireless Antenna Output from Air780E
    ant_x = out_x + out_w + 0.5
    ax.annotate('', xy=(ant_x, y_air), xytext=(out_x + out_w, y_air),
                arrowprops=dict(arrowstyle="-|>", color='#059669', lw=LINE_WIDTH * 1.2, mutation_scale=14), zorder=2)
    ax.text(out_x + out_w - 0.1, y_air + 0.35, "RF", ha='right', fontsize=8.5, fontweight='bold', color='#059669', zorder=4)

    # 4G LTE Antenna symbol
    ax.plot([ant_x, ant_x], [y_air - 0.35, y_air + 0.35], color='#059669', lw=2.5, zorder=3)
    ax.plot([ant_x, ant_x + 0.25], [y_air + 0.35, y_air + 0.6], color='#059669', lw=2.0, zorder=3)
    ax.plot([ant_x, ant_x - 0.25], [y_air + 0.35, y_air + 0.6], color='#059669', lw=2.0, zorder=3)
    ax.text(ant_x + 0.1, y_air - 0.55, "4G LTE\nCellular", ha='center', fontsize=8, fontweight='bold', color='#059669', zorder=4)

    # Block: Indicators & Control Block
    y_ctrl = 2.1
    ctrl_h = 1.45
    draw_box(out_x, y_ctrl - ctrl_h/2, out_w, ctrl_h,
             "Status Indicators & Controls", "Power & Status LEDs (5mm)", "Manual Boot / Reset Switch (SW2)", font_size=10)

    # Line from MCU to Controls
    ax.annotate('', xy=(out_x, y_ctrl), xytext=(mcu_x + mcu_w, y_ctrl),
                arrowprops=dict(arrowstyle="<|-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.text((mcu_x + mcu_w + out_x)/2, y_ctrl + 0.16, "GPIO / EN Lines",
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#1E40AF', family='DejaVu Sans', zorder=4)

    # -------------------------------------------------------------------------
    # POWER DISTRIBUTION BUS (5V Regulated Rail to Components)
    # -------------------------------------------------------------------------
    # Draw red dashed power distribution lines from the 5V Rail down to MCU, Air780E, GPS, and IR
    pwr_bus_x = 10.4
    ax.plot([13.8, 13.8, pwr_bus_x, pwr_bus_x],
            [pwr_y - pwr_h/2, 6.7, 6.7, 6.2],
            color='#DC2626', lw=1.5, linestyle=':', zorder=2)
    ax.plot([pwr_bus_x, mcu_x + mcu_w/2], [6.4, 6.4], color='#DC2626', lw=1.5, linestyle=':', zorder=2)
    ax.annotate('', xy=(mcu_x + mcu_w/2, mcu_y + mcu_h), xytext=(mcu_x + mcu_w/2, 6.4),
                arrowprops=dict(arrowstyle="-|>", color='#DC2626', lw=1.5, mutation_scale=10), zorder=2)
    ax.text(mcu_x + mcu_w/2 + 0.15, 6.55, "+5V VCC Power", fontsize=8, fontweight='bold', color='#DC2626', zorder=4)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Hardware Block Diagram successfully generated at: {output_path}")

if __name__ == '__main__':
    out_file = 'flowjeep_hardware_block_diagram.png'
    create_hardware_block_diagram(out_file)

    # Also overwrite the block diagram file used by Chapter 3
    shutil.copyfile(out_file, 'flowjeep_block_diagram_manuscript_format.png')

    # Copy to artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    for fn in [out_file, 'flowjeep_block_diagram_manuscript_format.png']:
        art_path = os.path.join(artifact_dir, fn)
        shutil.copyfile(out_file, art_path)
    print("Copied to artifacts and synchronized to manuscript format diagram.")
