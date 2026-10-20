"""
Generate Simple Hardware Block Diagram for FlowJeep.
Requirements:
- ONLY the names of the components in each box (NO descriptions).
- Pure hardware (NO software, NO cloud, NO databases, NO ML, NO apps).
- Wired connection between ESP32 and Luat Air780E.
- Clean academic thesis aesthetics (rounded rectangles, black outlines, pure white background).
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import shutil
import os

def generate_simple_hardware_diagram(output_path):
    fig, ax = plt.subplots(figsize=(14, 7.5), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 8.5)
    ax.axis('off')

    BOX_BORDER = '#1E293B'  # Clean dark slate
    BOX_FILL = '#FFFFFF'    # Pure white
    TEXT_COLOR = '#0F172A'
    LINE_COLOR = '#1E293B'
    LINE_WIDTH = 1.8
    CORNER_RADIUS = 0.12

    def draw_box(x, y, w, h, text, font_size=11, bold=True):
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

        lines = text.split('\n')
        if len(lines) == 1:
            ax.text(cx, cy, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
        elif len(lines) == 2:
            ax.text(cx, cy + 0.15, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.15, lines[1], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
        elif len(lines) == 3:
            ax.text(cx, cy + 0.22, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy, lines[1], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.22, lines[2], ha='center', va='center',
                    fontsize=font_size, fontweight='bold' if bold else 'semibold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)

    # =========================================================================
    # 1. TOP: POWER SUBSYSTEM
    # =========================================================================
    pwr_y = 7.1
    pwr_h = 1.15

    # 12V Vehicle Battery
    draw_box(4.2, pwr_y - pwr_h/2, 2.6, pwr_h, "12V Vehicle\nBattery", font_size=11)

    # Arrow -> XL4015 Buck Converter
    ax.annotate('', xy=(7.8, pwr_y), xytext=(6.8, pwr_y),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    # XL4015 Buck Converter
    draw_box(7.8, pwr_y - pwr_h/2, 2.8, pwr_h, "XL4015 Buck\nConverter", font_size=11)

    # Arrow Down into ESP32 Microcontroller
    ax.annotate('', xy=(9.2, 5.4), xytext=(9.2, pwr_y - pwr_h/2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    # =========================================================================
    # 2. LEFT: SENSORY INPUTS
    # =========================================================================
    inp_x, inp_w = 1.0, 3.2
    inp_h = 1.15
    y_gps = 4.8
    y_ir = 3.2
    y_cam = 1.6

    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h, "u-blox NEO-6M\nGPS Module", font_size=11)
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h, "Dual E18-D80NK\nIR Sensors", font_size=11)
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h, "OmniVision OV3660\nCamera Module", font_size=11)

    # =========================================================================
    # 3. CENTER: MICROCONTROLLER
    # =========================================================================
    mcu_x, mcu_w = 7.6, 3.2
    mcu_y, mcu_h = 1.0, 4.4

    draw_box(mcu_x, mcu_y, mcu_w, mcu_h, "ESP32\nMicrocontroller", font_size=13)

    # Arrows from Inputs into MCU
    for y_val in [y_gps, y_ir, y_cam]:
        ax.annotate('', xy=(mcu_x, y_val), xytext=(inp_x + inp_w, y_val),
                    arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    # =========================================================================
    # 4. RIGHT: CELLULAR TELECOM (WIRED) & ANTENNA
    # =========================================================================
    mod_x, mod_w = 11.8, 3.2
    mod_h = 1.25
    y_mod = 3.2

    draw_box(mod_x, y_mod - mod_h/2, mod_w, mod_h, "Luat Air780E\n4G LTE Module", font_size=11)

    # Solid WIRED connection between ESP32 and Luat Air780E (Bidirectional)
    ax.annotate('', xy=(mod_x, y_mod + 0.18), xytext=(mcu_x + mcu_w, y_mod + 0.18),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)
    ax.annotate('', xy=(mcu_x + mcu_w, y_mod - 0.18), xytext=(mod_x, y_mod - 0.18),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    # Antenna Block above Air780E
    ant_y = 5.2
    ant_h = 1.15
    draw_box(mod_x, ant_y - ant_h/2, mod_w, ant_h, "4G LTE\nAntenna", font_size=11)

    # Arrow from Air780E up to Antenna
    ax.annotate('', xy=(mod_x + mod_w/2, ant_y - ant_h/2), xytext=(mod_x + mod_w/2, y_mod + mod_h/2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=14), zorder=2)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Simple Hardware Block Diagram saved to: {output_path}")

if __name__ == '__main__':
    out_file = 'flowjeep_simple_hardware_block_diagram.png'
    generate_simple_hardware_diagram(out_file)

    # Copy to artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    for fn in [out_file, 'flowjeep_block_diagram_manuscript_format.png']:
        art_path = os.path.join(artifact_dir, fn)
        shutil.copyfile(out_file, art_path)
    print("Copied to artifacts and synchronized.")
