"""
Generate the Simple FlowJeep Hardware Block Diagram following the EXACT layout
of the original manuscript block diagram (image1.png):
- 3 sensory input boxes stacked vertically on the left
- 1 central microcontroller box in the center
- 1 cellular module box on the right
- Solid WIRED connection between ESP32 and Luat Air780E
- Softwares (Firebase, Flask/ML Backend, Mobile App, Blynk) completely removed
- ONLY component names inside each box (NO descriptions)
- Crisp academic styling (rounded rectangles, clean dark outlines, pure white background)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import shutil
import os

def generate_diagram(output_path):
    fig, ax = plt.subplots(figsize=(13, 6.5), dpi=300)
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    ax.set_xlim(0, 13.5)
    ax.set_ylim(0, 6.5)
    ax.axis('off')

    BOX_BORDER = '#1E293B'  # Clean dark slate
    BOX_FILL = '#FFFFFF'    # Pure white
    TEXT_COLOR = '#0F172A'
    LINE_COLOR = '#1E293B'
    LINE_WIDTH = 2.0
    CORNER_RADIUS = 0.12

    def draw_box(x, y, w, h, text, font_size=11.5):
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
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
        elif len(lines) == 2:
            ax.text(cx, cy + 0.18, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.18, lines[1], ha='center', va='center',
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
        elif len(lines) == 3:
            ax.text(cx, cy + 0.25, lines[0], ha='center', va='center',
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy, lines[1], ha='center', va='center',
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)
            ax.text(cx, cy - 0.25, lines[2], ha='center', va='center',
                    fontsize=font_size, fontweight='bold',
                    color=TEXT_COLOR, family='DejaVu Sans', zorder=4)

    # ----------------------------------------------------
    # 1. Left Column: 3 Input Modules (matching image1.png)
    # ----------------------------------------------------
    inp_w, inp_h = 3.2, 1.2
    inp_x = 0.8
    y_gps = 5.0
    y_ir = 3.25
    y_cam = 1.5

    draw_box(inp_x, y_gps - inp_h/2, inp_w, inp_h, "u-blox NEO-6M\nGPS Module")
    draw_box(inp_x, y_ir - inp_h/2, inp_w, inp_h, "Dual E18-D80NK\nIR Sensors")
    draw_box(inp_x, y_cam - inp_h/2, inp_w, inp_h, "OmniVision OV3660\nCamera Module")

    # ----------------------------------------------------
    # 2. Center Column: Microcontroller (matching image1.png)
    # ----------------------------------------------------
    mcu_w, mcu_h = 2.8, 4.7
    mcu_x = 5.3
    mcu_y = 3.25 - mcu_h/2

    draw_box(mcu_x, mcu_y, mcu_w, mcu_h, "ESP32\nMicrocontroller", font_size=13)

    # Arrows from 3 inputs into MCU
    for y_val in [y_gps, y_ir, y_cam]:
        ax.annotate('', xy=(mcu_x, y_val), xytext=(inp_x + inp_w, y_val),
                    arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15),
                    zorder=2)

    # ----------------------------------------------------
    # 3. Right Column: Cellular Module (Solid WIRED to MCU)
    # ----------------------------------------------------
    mod_w, mod_h = 3.4, 1.35
    mod_x = 9.3
    y_mod = 3.25

    draw_box(mod_x, y_mod - mod_h/2, mod_w, mod_h, "Luat Air780E\n4G LTE Module")

    # Solid WIRED connection between ESP32 and Luat Air780E (Bidirectional)
    ax.annotate('', xy=(mod_x, y_mod + 0.2), xytext=(mcu_x + mcu_w, y_mod + 0.2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15),
                zorder=2)
    ax.annotate('', xy=(mcu_x + mcu_w, y_mod - 0.2), xytext=(mod_x, y_mod - 0.2),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15),
                zorder=2)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='white', edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Original format simple hardware diagram generated at: {output_path}")

if __name__ == '__main__':
    script_dir = os.path.dirname(os.path.abspath(__file__))
    figures_dir = os.path.abspath(os.path.join(script_dir, "..", "figures"))
    os.makedirs(figures_dir, exist_ok=True)

    out_file = os.path.join(figures_dir, 'flowjeep_simple_original_format_hardware_block_diagram.png')
    generate_diagram(out_file)

    # Also overwrite the active files
    shutil.copyfile(out_file, os.path.join(figures_dir, 'flowjeep_simple_hardware_block_diagram.png'))
    shutil.copyfile(out_file, os.path.join(figures_dir, 'flowjeep_block_diagram_manuscript_format.png'))

    # Copy to artifacts directory
    artifact_dir = r'C:\Users\LENOVO\.gemini\antigravity\brain\ca002cf1-7141-4505-9861-220eee389d47'
    if os.path.exists(artifact_dir):
        for fn in ['flowjeep_simple_original_format_hardware_block_diagram.png', 'flowjeep_simple_hardware_block_diagram.png', 'flowjeep_block_diagram_manuscript_format.png']:
            shutil.copyfile(out_file, os.path.join(artifact_dir, fn))
    print("Synchronized all image files across paper/figures and artifacts.")
