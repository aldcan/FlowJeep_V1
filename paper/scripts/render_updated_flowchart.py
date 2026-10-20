from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

# Load original image
orig_im = Image.open('paper/scripts/extracted_images/final_ms_image3.png').convert('RGB')
w_orig, h_orig = orig_im.size

# Let's scale up by 3x for crisp text rendering:
SCALE = 3
w_scaled, h_scaled = w_orig * SCALE, h_orig * SCALE

# Resize using high-quality Lanczos or Box/Nearest for crisp line art
# Since line art has sharp 1px lines, BICUBIC or LANCZOS keeps it smooth
scaled_im = orig_im.resize((w_scaled, h_scaled), Image.Resampling.LANCZOS)
draw = ImageDraw.Draw(scaled_im)

# Font path on Windows
font_path = "C:\\Windows\\Fonts\\arial.ttf"

# In original 1x image:
# Box height is 42 px.
# At 3x scale, box height is 126 px.
# Sprint 1 has 3 lines:
# Line 1: Sprint 1: GPS cloud pipeline (size ~ 10 * 3 = 30)
# Line 2: NEO-6M → ESP32 → Air780E → MQTT
# Line 3: → Firebase

# Let's define the 4 boxes to update:
# (x, y, w, h) in original 1x coordinates:
boxes = {
    'Sprint 1': {
        'rect': (220, 90, 160, 42),
        'lines': [
            ("Sprint 1: GPS cloud pipeline", 27),
            ("NEO-6M → ESP32 → Air780E → MQTT", 27),
            ("→ Firebase", 27)
        ]
    },
    'Sprint 3': {
        'rect': (230, 201, 140, 42),
        'lines': [
            ("Sprint 3: Vision Verification", 28),
            ("OV3660 / OV2640 → YOLOv8n", 28)
        ]
    },
    'Sprint 6': {
        'rect': (229, 367, 142, 43),
        'lines': [
            ("Sprint 6: Commuter & Operator Apps", 26),
            ("React 19 + Capacitor mobile app", 26),
            ("& web dashboard", 26)
        ]
    },
    'RQ 4.2': {
        'rect': (664, 222, 111, 42),
        'lines': [
            ("IR & YOLOv8n", 28),
            ("vs. Actual", 28)
        ]
    }
}

for name, info in boxes.items():
    x, y, w, h = info['rect']
    # Scaled coordinates
    sx, sy, sw, sh = x * SCALE, y * SCALE, w * SCALE, h * SCALE
    
    # Clear interior: leave 2px (scaled: 2*SCALE) border
    pad = 2 * SCALE
    draw.rectangle([sx + pad, sy + pad, sx + sw - pad, sy + sh - pad], fill=(255, 255, 255))
    
    # Compute total text height
    lines = info['lines']
    # Measure line heights
    line_metrics = []
    total_text_h = 0
    line_spacing = 4 * SCALE
    
    for text, fsize in lines:
        font = ImageFont.truetype(font_path, fsize)
        bbox = draw.textbbox((0, 0), text, font=font)
        lw = bbox[2] - bbox[0]
        lh = bbox[3] - bbox[1]
        line_metrics.append((text, font, lw, lh))
        total_text_h += lh
    
    total_text_h += (len(lines) - 1) * line_spacing
    
    # Starting Y to center text vertically in box
    curr_y = sy + (sh - total_text_h) / 2.0 - 2
    
    for text, font, lw, lh in line_metrics:
        # Center horizontally
        curr_x = sx + (sw - lw) / 2.0
        draw.text((curr_x, curr_y), text, font=font, fill=(0, 0, 0))
        curr_y += lh + line_spacing

out_path = 'paper/scripts/extracted_images/updated_flowchart_3x.png'
scaled_im.save(out_path, dpi=(300, 300))
print(f"Saved updated flowchart to {out_path}, size={scaled_im.size}")

# Also save 1x version for direct comparison or replacement
im_1x = scaled_im.resize((w_orig, h_orig), Image.Resampling.LANCZOS)
out_1x = 'paper/scripts/extracted_images/updated_flowchart_1x.png'
im_1x.save(out_1x)
print(f"Saved 1x flowchart to {out_1x}")
