# -*- coding: utf-8 -*-
"""
Generate the Perfect FlowJeep Hardware Block Diagram with Power Source.
Conforms strictly to PUP Engineering Design Project standards:
1. Pure hardware (NO software, NO cloud, NO databases, NO ML, NO apps).
2. Explicitly includes the Power Source:
   - "Power Source (12V DC Vehicle Battery)"
   - "XL4015 Step-Down Buck Converter (12V to 5V)"
   - Connected with clear power lines (labeled "12V DC" and "5V DC Regulated Power").
3. Includes all 3 Sensory Input Modules:
   - "u-blox NEO-6M GPS Module"
   - "Dual E18-D80NK IR Sensors"
   - "OmniVision OV3660 Camera Module"
4. Central Processing Unit:
   - "ESP32 Microcontroller (Xtensa LX6 / 8MB PSRAM)"
5. Cellular Communication Module & Antenna:
   - "Luat Air780E 4G LTE Module" (Bidirectional UART TX/RX)
   - "4G LTE Antenna" (RF Coaxial)
6. Clean academic aesthetic: rounded rectangular boxes, clean dark slate borders (#1E293B),
   pure white background, balanced margins, crisp typography.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def generate_hardware_block_diagram(output_path):
    # Dimensions: 14.5 x 8.0 inches, 300 DPI
    fig, ax = plt.subplots(figsize=(14.5, 8.0), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 8.8)
    ax.axis('off')

    # Styling Constants
    BOX_BORDER = '#1E293B'      # Dark slate border
    BOX_FILL = '#FFFFFF'        # Pure white fill
    PWR_BORDER = '#B91C1C'      # Subtle crimson/dark red border for power
    PWR_FILL = '#FEF2F2'        # Very light red/rose fill for power
    TEXT_COLOR = '#0F172A'      # Deep charcoal text
    LINE_COLOR = '#1E293B'      # Dark slate for signal lines
    PWR_LINE_COLOR = '#DC2626'  # Crimson for power lines
    LINE_WIDTH = 2.0
    CORNER_RADIUS = 0.14

    def draw_box(x, y, w, h, text, font_size=11, bold=True, is_power=False):
        edgecolor = PWR_BORDER if is_power else BOX_BORDER
        facecolor = PWR_FILL if is_power else BOX_FILL
        
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.0,rounding_size={CORNER_RADIUS}",
            facecolor=facecolor,
            edgecolor=edgecolor,
            linewidth=LINE_WIDTH,
            zorder=3
        )
        ax.add_patch(box)

        cx = x + w / 2.0
        cy = y + h / 2.0

        lines = text.split('\n')
        num_lines = len(lines)
        
        if num_lines == 1:
            ax.text(cx, cy, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
        elif num_lines == 2:
            ax.text(cx, cy + 0.16, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.16, lines[1], ha='center', va='center',
                    fontsize=font_size - 1.0, fontweight='medium',
                    color='#334155', family='DejaVu Sans', zorder=4)
        elif num_lines == 3:
            ax.text(cx, cy + 0.24, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy, lines[1], ha='center', va='center',
                    fontsize=font_size - 1.0, fontweight='medium',
                    color='#334155', family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.24, lines[2], ha='center', va='center',
                    fontsize=font_size - 1.8, fontweight='normal',
                    color='#64748B', family='DejaVu Sans', zorder=4)

    # =========================================================================
    # 1. TOP: POWER SUBSYSTEM (Explicit Power Source)
    # =========================================================================
    pwr_y = 7.3
    pwr_h = 1.25

    # Power Source Box
    pwr_src_x = 3.6
    pwr_src_w = 3.2
    draw_box(pwr_src_x, pwr_y - pwr_h/2, pwr_src_w, pwr_h, 
             "Power Source\n12V DC Vehicle Battery\n(Jeepney Power Tap)", 
             font_size=11, is_power=True)

    # Buck Converter Box
    reg_x = 8.8
    reg_w = 3.4
    draw_box(reg_x, pwr_y - pwr_h/2, reg_w, pwr_h, 
             "XL4015 Buck Converter\n12V to 5V DC Regulator\n(Step-Down Power Stage)", 
             font_size=11, is_power=True)

    # Power Line from Battery to Buck Converter
    ax.annotate('', xy=(reg_x, pwr_y), xytext=(pwr_src_x + pwr_src_w, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=PWR_LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                zorder=2)
    ax.text((pwr_src_x + pwr_src_w + reg_x)/2, pwr_y + 0.22, "12V DC", 
            ha='center', va='bottom', fontsize=9.5, fontweight='bold', color=PWR_LINE_COLOR, family='DejaVu Sans')

    # Power Line from Buck Converter Down to Microcontroller
    # Reg center X = 8.8 + 1.7 = 10.5
    # MCU center X = 6.6 + 1.6 = 8.2
    # Let's route down and into MCU top at x=8.2
    mcu_x, mcu_w = 6.6, 3.2
    mcu_y, mcu_h = 1.0, 4.6
    mcu_top = mcu_y + mcu_h  # 5.6

    pwr_turn_x = reg_x + reg_w/2  # 10.5
    mcu_pwr_in_x = mcu_x + mcu_w/2  # 8.2

    ax.plot([pwr_turn_x, pwr_turn_x, mcu_pwr_in_x, mcu_pwr_in_x], 
            [pwr_y - pwr_h/2, 6.1, 6.1, mcu_top],
            color=PWR_LINE_COLOR, lw=LINE_WIDTH, zorder=2)
    ax.annotate('', xy=(mcu_pwr_in_x, mcu_top), xytext=(mcu_pwr_in_x, 6.1),
                arrowprops=dict(arrowstyle="-|>", color=PWR_LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                zorder=2)
    ax.text((pwr_turn_x + mcu_pwr_in_x)/2, 6.22, "5V DC Regulated Power", 
            ha='center', va='bottom', fontsize=9.5, fontweight='bold', color=PWR_LINE_COLOR, family='DejaVu Sans')

    # =========================================================================
    # 2. LEFT: SENSORY INPUT MODULES
    # =========================================================================
    inp_x, inp_w = 0.8, 3.4
    inp_h = 1.18
    y_gps = 5.0
    y_ir = 3.3
    y_cam = 1.6

    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h, 
             "u-blox NEO-6M\nGPS Receiver Module\n(UART1 @ 9600 bps)", font_size=10.5)
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h, 
             "Dual E18-D80NK\nInfrared Sensors\n(Directional GPIO FSM)", font_size=10.5)
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h, 
             "OmniVision OV3660\nCamera Sensor\n(8-bit DVP Parallel Bus)", font_size=10.5)

    # Arrows from Sensory Inputs into MCU
    for y_val in [y_gps, y_ir, y_cam]:
        ax.annotate('', xy=(mcu_x, y_val), xytext=(inp_x + inp_w, y_val),
                    arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                    zorder=2)

    # Labels for signal paths
    ax.text((inp_x + inp_w + mcu_x)/2, y_gps + 0.16, "NMEA 0183 (UART)", ha='center', va='bottom',
            fontsize=8.5, color='#475569', family='DejaVu Sans')
    ax.text((inp_x + inp_w + mcu_x)/2, y_ir + 0.16, "Interrupt Signals", ha='center', va='bottom',
            fontsize=8.5, color='#475569', family='DejaVu Sans')
    ax.text((inp_x + inp_w + mcu_x)/2, y_cam + 0.16, "JPEG Frame (DVP)", ha='center', va='bottom',
            fontsize=8.5, color='#475569', family='DejaVu Sans')

    # =========================================================================
    # 3. CENTER: MICROCONTROLLER
    # =========================================================================
    draw_box(mcu_x, mcu_y, mcu_w, mcu_h, 
             "ESP32-CAM\nMicrocontroller\n(Dual-Core Xtensa LX6\n240 MHz, 8MB PSRAM)", 
             font_size=12)

    # =========================================================================
    # 4. RIGHT: CELLULAR TELECOMMUNICATION & ANTENNA
    # =========================================================================
    mod_x, mod_w = 12.0, 3.4
    mod_h = 1.30
    y_mod = 3.3

    draw_box(mod_x, y_mod - mod_h/2, mod_w, mod_h, 
             "Luat Air780E\n4G LTE Cat-1 Module\n(UART2 @ 115200 bps)", font_size=10.5)

    # Solid WIRED bidirectional connection between ESP32 and Luat Air780E
    ax.annotate('', xy=(mod_x, y_mod + 0.22), xytext=(mcu_x + mcu_w, y_mod + 0.22),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                zorder=2)
    ax.annotate('', xy=(mcu_x + mcu_w, y_mod - 0.22), xytext=(mod_x, y_mod - 0.22),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                zorder=2)
    
    ax.text((mcu_x + mcu_w + mod_x)/2, y_mod + 0.38, "AT Commands / TX", ha='center', va='bottom',
            fontsize=8.5, color='#475569', family='DejaVu Sans')
    ax.text((mcu_x + mcu_w + mod_x)/2, y_mod - 0.44, "Telemetry / RX", ha='center', va='top',
            fontsize=8.5, color='#475569', family='DejaVu Sans')

    # 4G Antenna Box above Air780E
    ant_y = 5.2
    ant_h = 1.15
    draw_box(mod_x, ant_y - ant_h/2, mod_w, ant_h, 
             "External 4G LTE\nPatch / Whip Antenna\n(SMA Coaxial RF Port)", font_size=10.5)

    # Arrow from Air780E up to Antenna
    ant_cx = mod_x + mod_w/2
    ax.annotate('', xy=(ant_cx, ant_y - ant_h/2), xytext=(ant_cx, y_mod + mod_h/2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15), 
                zorder=2)
    ax.text(ant_cx + 0.12, (y_mod + mod_h/2 + ant_y - ant_h/2)/2, "RF Coaxial", ha='left', va='center',
            fontsize=8.5, color='#475569', family='DejaVu Sans')

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Hardware Block Diagram with Power Source successfully saved to: {output_path}")

if __name__ == '__main__':
    figures_dir = os.path.join("paper", "figures")
    os.makedirs(figures_dir, exist_ok=True)
    
    out_file = os.path.join(figures_dir, 'flowjeep_simple_hardware_block_diagram.png')
    generate_hardware_block_diagram(out_file)

    # Also sync to artifact directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    for fn in ['flowjeep_simple_hardware_block_diagram.png', 'flowjeep_hardware_block_diagram.png', 'flowjeep_simple_original_format_hardware_block_diagram.png']:
        art_path = os.path.join(artifact_dir, fn)
        try:
            shutil.copyfile(out_file, art_path)
            print(f"Synced to artifact: {art_path}")
        except Exception as e:
            print(f"Error copying to artifact {fn}: {e}")
