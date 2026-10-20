import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = "FlowJeep_Prototype_3D_Model_Views/Orthographic_Views"
os.makedirs(out_dir, exist_ok=True)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 26)
    font_h1 = ImageFont.truetype("arialbd.ttf", 19)
    font_body = ImageFont.truetype("arial.ttf", 14)
    font_bold = ImageFont.truetype("arialbd.ttf", 14)
    font_small = ImageFont.truetype("arial.ttf", 12)
    font_dim = ImageFont.truetype("arialbd.ttf", 13)
except Exception:
    font_title = font_h1 = font_body = font_bold = font_small = font_dim = ImageFont.load_default()

def draw_centered_text(draw, x, y, text, fill, font):
    """Draws multiline text centered horizontally at (x, y)."""
    lines = text.split("\n")
    curr_y = y
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text((x - w // 2, curr_y), line, fill=fill, font=font)
        curr_y += h + 4

def create_fdm_texture(w, h, base_color=(42, 45, 52), layer_pitch=3, vertical=False):
    """Generates authentic FDM 3D printing surface texture with layer striations and micro-noise."""
    arr = np.ones((h, w, 3), dtype=np.float32)
    base = np.array(base_color, dtype=np.float32)
    arr[:, :] = base
    
    noise = np.random.normal(0, 3.5, (h, w, 3))
    arr += noise
    
    if vertical:
        for x in range(w):
            phase = x % layer_pitch
            if phase == 0:
                arr[:, x, :] -= 14.0
            elif phase == 1:
                arr[:, x, :] += 7.0
    else:
        for y in range(h):
            phase = y % layer_pitch
            if phase == 0:
                arr[y, :, :] -= 15.0
            elif phase == 1:
                arr[y, :, :] += 8.0
                
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)

def draw_metallic_screw(draw, cx, cy, radius=9, screw_type="hex"):
    for r in range(radius, 0, -1):
        frac = r / radius
        val = int(160 + 60 * np.sin(frac * np.pi))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(val, val + 2, val + 5), outline=(100, 105, 115))
    inner_r = int(radius * 0.55)
    if screw_type == "hex":
        angles = np.linspace(0, 2 * np.pi, 7)[:-1]
        pts = [(cx + inner_r * np.cos(a), cy + inner_r * np.sin(a)) for a in angles]
        draw.polygon(pts, fill=(35, 38, 44), outline=(20, 22, 26))
    else:
        draw.rectangle([cx - inner_r, cy - 2, cx + inner_r, cy + 2], fill=(30, 32, 38))
        draw.rectangle([cx - 2, cy - inner_r, cx + 2, cy + inner_r], fill=(30, 32, 38))

def draw_led(draw, cx, cy, radius=11, color_type="green"):
    draw.ellipse([cx - radius - 3, cy - radius - 3, cx + radius + 3, cy + radius + 3], fill=(70, 75, 85), outline=(30, 32, 38))
    if color_type == "green":
        base_c = (34, 197, 94)
        hi_c = (187, 247, 208)
    else:
        base_c = (245, 158, 11)
        hi_c = (254, 243, 199)
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=base_c, outline=(20, 50, 20))
    draw.ellipse([cx - radius//2, cy - radius//2, cx, cy], fill=hi_c)

def draw_camera_lens(draw, cx, cy, outer_r=32):
    draw.ellipse([cx - outer_r, cy - outer_r, cx + outer_r, cy + outer_r], fill=(30, 33, 38), outline=(60, 65, 75), width=2)
    draw.ellipse([cx - outer_r + 5, cy - outer_r + 5, cx + outer_r - 5, cy + outer_r - 5], fill=(20, 22, 26), outline=(45, 48, 55), width=2)
    glass_r = outer_r - 10
    draw.ellipse([cx - glass_r, cy - glass_r, cx + glass_r, cy + glass_r], fill=(12, 18, 32), outline=(10, 12, 20))
    draw.ellipse([cx - glass_r + 5, cy - glass_r + 5, cx + glass_r - 5, cy + glass_r - 5], fill=(5, 8, 16))
    draw.ellipse([cx - 6, cy - 6, cx + 1, cy + 1], fill=(56, 189, 248, 180))
    draw.ellipse([cx + 3, cy + 3, cx + 7, cy + 7], fill=(192, 132, 252, 160))

def draw_dim_h(draw, x1, x2, y, text, offset=12):
    draw.line([x1, y - 5, x1, y + 5], fill=(2, 132, 199), width=2)
    draw.line([x2, y - 5, x2, y + 5], fill=(2, 132, 199), width=2)
    draw.line([x1, y, x2, y], fill=(2, 132, 199), width=2)
    mid_x = (x1 + x2) // 2
    draw.text((mid_x, y - offset), text, fill=(2, 132, 199), font=font_dim, anchor="ms")

def draw_dim_v(draw, x, y1, y2, text, offset=12):
    draw.line([x - 5, y1, x + 5, y1], fill=(2, 132, 199), width=2)
    draw.line([x - 5, y2, x + 5, y2], fill=(2, 132, 199), width=2)
    draw.line([x, y1, x, y2], fill=(2, 132, 199), width=2)
    mid_y = (y1 + y2) // 2
    draw.text((x + offset, mid_y), text, fill=(2, 132, 199), font=font_dim, anchor="lm")


# ==============================================================================
# 1. FRONT ELEVATION VIEW
# ==============================================================================
print("Rendering View 1: Front Elevation...")
canvas_w, canvas_h = 1400, 950
bg1 = Image.new("RGB", (canvas_w, canvas_h), color=(241, 245, 249))
draw1 = ImageDraw.Draw(bg1)

# Header
draw1.rectangle([(50, 30), (canvas_w - 50, 95)], fill=(15, 23, 42))
draw1.text((70, 42), "FLOWJEEP PROTOTYPE — VIEW 1: FRONT ELEVATION", fill=(255, 255, 255), font=font_title)
draw1.text((70, 70), "Facing 45° Downward Angled Sensor Faceplate | Width: 125.0 mm, Height: 36.0 mm", fill=(148, 163, 184), font=font_body)

sc = 5.2
w_px = int(125 * sc)  # 650 px
h_px = int(36 * sc)   # 187 px
bx = (canvas_w - w_px) // 2
by = 380

tex1 = create_fdm_texture(w_px, h_px, base_color=(42, 45, 52), layer_pitch=3)
mask1 = Image.new("L", (w_px, h_px), 0)
mask_draw1 = ImageDraw.Draw(mask1)
mask_draw1.rounded_rectangle([0, 0, w_px, h_px], radius=16, fill=255)
bg1.paste(tex1, (bx, by), mask1)
draw1.rounded_rectangle([bx, by, bx + w_px, by + h_px], radius=16, outline=(85, 92, 105), width=3)

# Seam line
seam_y = by + int(16 * sc)
draw1.line([bx + 4, seam_y, bx + w_px - 4, seam_y], fill=(20, 22, 26), width=2)
draw1.line([bx + 4, seam_y + 1, bx + w_px - 4, seam_y + 1], fill=(70, 75, 88), width=1)

# Outer Mounting Tabs
tab_w = int(12 * sc)
tab_h = int(10 * sc)
draw1.rounded_rectangle([bx - tab_w, by + h_px - tab_h, bx, by + h_px], radius=6, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw_metallic_screw(draw1, bx - tab_w // 2, by + h_px - tab_h // 2, radius=8, screw_type="hex")

draw1.rounded_rectangle([bx + w_px, by + h_px - tab_h, bx + w_px + tab_w, by + h_px], radius=6, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw_metallic_screw(draw1, bx + w_px + tab_w // 2, by + h_px - tab_h // 2, radius=8, screw_type="hex")

# 4x Faceplate M3 assembly screws
screw_margin = int(7 * sc)
draw_metallic_screw(draw1, bx + screw_margin, by + screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw1, bx + w_px - screw_margin, by + screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw1, bx + screw_margin, by + h_px - screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw1, bx + w_px - screw_margin, by + h_px - screw_margin, radius=8, screw_type="hex")

# ESP32-CAM Lens
cam_x = bx + int(38 * sc)
cam_y = by + int(20 * sc)
draw_camera_lens(draw1, cam_x, cam_y, outer_r=int(6.5 * sc))
draw_centered_text(draw1, cam_x, by + h_px + 20, "ESP32-CAM Lens\n(OV2640 / OV3660)", fill=(15, 23, 42), font=font_bold)

# LEDs
led1_x = bx + int(82 * sc)
led1_y = by + int(15 * sc)
draw_led(draw1, led1_x, led1_y, radius=int(3 * sc), color_type="green")
draw1.text((led1_x, by - 35), "PWR (5mm)", fill=(22, 101, 52), font=font_bold, anchor="mb")

led2_x = bx + int(102 * sc)
led2_y = by + int(15 * sc)
draw_led(draw1, led2_x, led2_y, radius=int(3 * sc), color_type="amber")
draw1.text((led2_x, by - 35), "STAT (5mm)", fill=(180, 83, 9), font=font_bold, anchor="mb")

# Reset button
btn_x = bx + int(92 * sc)
btn_y = by + int(26 * sc)
draw1.ellipse([btn_x - 9, btn_y - 9, btn_x + 9, btn_y + 9], fill=(25, 27, 32), outline=(100, 105, 115), width=2)
draw1.ellipse([btn_x - 5, btn_y - 5, btn_x + 5, btn_y + 5], fill=(70, 75, 85))
draw1.text((btn_x, by + h_px + 20), "RESET (Tactile)", fill=(71, 85, 105), font=font_bold, anchor="mt")

# 3D Embossed FlowJeep logo
logo_y = by + int(28 * sc)
draw1.text((bx + int(38 * sc), logo_y), "FlowJeep", fill=(75, 82, 95), font=font_bold, anchor="ms")

# Dimension Callouts
draw_dim_h(draw1, bx, bx + w_px, by - 75, "125.0 mm (Enclosure Width)")
draw_dim_h(draw1, bx - tab_w, bx + w_px + tab_w, by + h_px + 78, "149.0 mm (Flange Width)")
draw_dim_v(draw1, bx + w_px + tab_w + 35, by, by + h_px, "36.0 mm (Thickness)")

# Notes Box
draw1.rectangle([(50, 830), (canvas_w - 50, 915)], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
draw1.text((70, 842), "MATERIAL & FABRICATION SPECIFICATIONS:", fill=(15, 23, 42), font=font_bold)
draw1.text((70, 868), "• Material: Matte Charcoal PETG / PLA+ filament (FDM 3D printed with 0.20mm layer height).", fill=(51, 65, 85), font=font_body)
draw1.text((70, 888), "• Fasteners: 4x M3 x 16mm socket head cap screws into brass heat-set threaded inserts (M3 x 4mm).", fill=(51, 65, 85), font=font_body)

bg1.save(f"{out_dir}/FlowJeep_Ortho_Front_View.png", quality=95)


# ==============================================================================
# 2. TOP PLAN VIEW
# ==============================================================================
print("Rendering View 2: Top Plan View...")
bg2 = Image.new("RGB", (canvas_w, canvas_h), color=(241, 245, 249))
draw2 = ImageDraw.Draw(bg2)

draw2.rectangle([(50, 30), (canvas_w - 50, 95)], fill=(15, 23, 42))
draw2.text((70, 42), "FLOWJEEP PROTOTYPE — VIEW 2: TOP PLAN VIEW", fill=(255, 255, 255), font=font_title)
draw2.text((70, 70), "Ceiling Interface & Internal 140x113mm PCB Footprint | Length: 152.0 mm, Width: 125.0 mm", fill=(148, 163, 184), font=font_body)

sc2 = 4.2
len_px = int(152 * sc2) # 638 px
wid_px = int(125 * sc2) # 525 px
top_x = (canvas_w - len_px) // 2
top_y = 220

tex_top = create_fdm_texture(len_px, wid_px, base_color=(40, 43, 50), layer_pitch=2)
mask_top = Image.new("L", (len_px, wid_px), 0)
mask_top_draw = ImageDraw.Draw(mask_top)
mask_top_draw.rounded_rectangle([0, 0, len_px, wid_px], radius=16, fill=255)
bg2.paste(tex_top, (top_x, top_y), mask_top)
draw2.rounded_rectangle([top_x, top_y, top_x + len_px, top_y + wid_px], radius=16, outline=(80, 86, 98), width=3)

# 45-degree slope transition line
slope_x = top_x + int(130 * sc2)
draw2.line([slope_x, top_y + 2, slope_x, top_y + wid_px - 2], fill=(148, 163, 184), width=2)
draw2.rectangle([slope_x, top_y + 2, top_x + len_px - 2, top_y + wid_px - 2], fill=(32, 35, 42, 120))
draw_centered_text(draw2, slope_x + (top_x + len_px - slope_x)//2, top_y + wid_px//2 - 15, "45° DOWNWARD\nCAMERA FACET", fill=(148, 163, 184), font=font_bold)

# 4x Ceiling Mounting Tabs on corners
ear_len = int(11.5 * sc2)
ear_wid = int(15 * sc2)
# Left ears:
draw2.rounded_rectangle([top_x - ear_len, top_y + int(10*sc2), top_x, top_y + int(10*sc2) + ear_wid], radius=5, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw2.ellipse([top_x - ear_len + 6, top_y + int(10*sc2) + ear_wid//2 - 6, top_x - ear_len + 18, top_y + int(10*sc2) + ear_wid//2 + 6], fill=(241, 245, 249), outline=(15, 23, 42), width=2)

draw2.rounded_rectangle([top_x - ear_len, top_y + wid_px - int(10*sc2) - ear_wid, top_x, top_y + wid_px - int(10*sc2)], radius=5, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw2.ellipse([top_x - ear_len + 6, top_y + wid_px - int(10*sc2) - ear_wid//2 - 6, top_x - ear_len + 18, top_y + wid_px - int(10*sc2) - ear_wid//2 + 6], fill=(241, 245, 249), outline=(15, 23, 42), width=2)

# Right ears:
draw2.rounded_rectangle([top_x + len_px, top_y + int(10*sc2), top_x + len_px + ear_len, top_y + int(10*sc2) + ear_wid], radius=5, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw2.ellipse([top_x + len_px + ear_len - 18, top_y + int(10*sc2) + ear_wid//2 - 6, top_x + len_px + ear_len - 6, top_y + int(10*sc2) + ear_wid//2 + 6], fill=(241, 245, 249), outline=(15, 23, 42), width=2)

draw2.rounded_rectangle([top_x + len_px, top_y + wid_px - int(10*sc2) - ear_wid, top_x + len_px + ear_len, top_y + wid_px - int(10*sc2)], radius=5, fill=(35, 38, 44), outline=(75, 82, 95), width=2)
draw2.ellipse([top_x + len_px + ear_len - 18, top_y + wid_px - int(10*sc2) - ear_wid//2 - 6, top_x + len_px + ear_len - 6, top_y + wid_px - int(10*sc2) - ear_wid//2 + 6], fill=(241, 245, 249), outline=(15, 23, 42), width=2)

# Features on Side Edges:
# KCD1 Switch on bottom edge
sw_w = int(22 * sc2)
sw_h = int(5 * sc2)
draw2.rectangle([top_x + int(65*sc2), top_y + wid_px, top_x + int(65*sc2) + sw_w, top_y + wid_px + sw_h], fill=(220, 38, 38), outline=(252, 165, 165), width=2)
draw2.text((top_x + int(65*sc2) + sw_w//2, top_y + wid_px + 18), "KCD1 Rocker Switch (Side)", fill=(220, 38, 38), font=font_bold, anchor="mt")

# PG7 Gland on Left edge
draw2.rectangle([top_x - int(8*sc2), top_y + int(35*sc2), top_x, top_y + int(35*sc2) + int(14*sc2)], fill=(51, 65, 85), outline=(253, 186, 116), width=2)
draw_centered_text(draw2, top_x - 55, top_y + int(35*sc2) - 5, "PG7 Cable\nGland", fill=(234, 88, 12), font=font_bold)

# Internal PCB Outline
pcb_px_w = int(140 * sc2)
pcb_px_h = int(113 * sc2)
pcb_x0 = top_x + (len_px - pcb_px_w)//2
pcb_y0 = top_y + (wid_px - pcb_px_h)//2
draw2.rectangle([pcb_x0, pcb_y0, pcb_x0 + pcb_px_w, pcb_y0 + pcb_px_h], outline=(37, 99, 235), width=2)
draw2.text((pcb_x0 + 15, pcb_y0 + 15), "INTERNAL 140 x 113 mm PCB ENVELOPE", fill=(37, 99, 235), font=font_bold)

# Dimensions
draw_dim_h(draw2, top_x, top_x + len_px, top_y - 35, "152.0 mm (Enclosure Body Length)")
draw_dim_h(draw2, top_x - ear_len, top_x + len_px + ear_len, top_y - 75, "175.0 mm (Overall Flange Footprint)")
draw_dim_v(draw2, top_x + len_px + ear_len + 35, top_y, top_y + wid_px, "125.0 mm (Enclosure Width)")

draw2.rectangle([(50, 830), (canvas_w - 50, 915)], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
draw2.text((70, 842), "MOUNTING & CEILING ATTACHMENT:", fill=(15, 23, 42), font=font_bold)
draw2.text((70, 868), "• Mounts flush against wooden or galvanized jeepney ceiling rib (~40 cm inside from rear doorway).", fill=(51, 65, 85), font=font_body)
draw2.text((70, 888), "• 4x 4.2mm slotted eyelet tabs allow direct self-tapping sheet metal / wood screws with rubber vibration washers.", fill=(51, 65, 85), font=font_body)

bg2.save(f"{out_dir}/FlowJeep_Ortho_Top_View.png", quality=95)


# ==============================================================================
# 3. RIGHT SIDE ELEVATION VIEW
# ==============================================================================
print("Rendering View 3: Right Side Elevation...")
bg3 = Image.new("RGB", (canvas_w, canvas_h), color=(241, 245, 249))
draw3 = ImageDraw.Draw(bg3)

draw3.rectangle([(50, 30), (canvas_w - 50, 95)], fill=(15, 23, 42))
draw3.text((70, 42), "FLOWJEEP PROTOTYPE — VIEW 3: RIGHT SIDE ELEVATION", fill=(255, 255, 255), font=font_title)
draw3.text((70, 70), "Low-Profile 36.0 mm Wedge & 45° Camera Angle | Passenger View", fill=(148, 163, 184), font=font_body)

sc3 = 5.5
side_len = int(152 * sc3) # 836 px
side_h = int(36 * sc3)    # 198 px
sx = (canvas_w - side_len) // 2
sy = 400

poly_pts = [
    (sx, sy),
    (sx + int(130 * sc3), sy),
    (sx + side_len, sy + int(22 * sc3)),
    (sx + side_len, sy + side_h),
    (sx, sy + side_h)
]

tex_side = create_fdm_texture(side_len, side_h, base_color=(42, 45, 52), layer_pitch=3)
mask_side = Image.new("L", (side_len, side_h), 0)
mask_side_draw = ImageDraw.Draw(mask_side)
local_pts = [(p[0] - sx, p[1] - sy) for p in poly_pts]
mask_side_draw.polygon(local_pts, fill=255)
bg3.paste(tex_side, (sx, sy), mask_side)
draw3.polygon(poly_pts, outline=(85, 92, 105), width=3)

# Seam line
seam_sy = sy + side_h - int(16 * sc3)
draw3.line([sx + 3, seam_sy, sx + side_len - 3, seam_sy], fill=(20, 22, 26), width=2)
draw3.line([sx + 3, seam_sy + 1, sx + side_len - 3, seam_sy + 1], fill=(70, 75, 88), width=1)
draw3.text((sx + 20, seam_sy - 15), "TOP COVER LID", fill=(148, 163, 184), font=font_small)
draw3.text((sx + 20, seam_sy + 5), "BASE TRAY", fill=(148, 163, 184), font=font_small)

# KCD1 Switch
sw_px_w = int(21 * sc3)
sw_px_h = int(14 * sc3)
sw_x0 = sx + int(70 * sc3)
sw_y0 = seam_sy - sw_px_h // 2
draw3.rectangle([sw_x0, sw_y0, sw_x0 + sw_px_w, sw_y0 + sw_px_h], fill=(25, 27, 32), outline=(15, 17, 20), width=2)
draw3.rectangle([sw_x0 + 4, sw_y0 + 3, sw_x0 + sw_px_w - 4, sw_y0 + sw_px_h - 3], fill=(185, 28, 28), outline=(239, 68, 68), width=1)
draw3.text((sw_x0 + 8, sw_y0 + 4), "I", fill=(255, 255, 255), font=font_bold)
draw3.text((sw_x0 + sw_px_w - 14, sw_y0 + 4), "O", fill=(255, 255, 255), font=font_bold)
draw3.text((sw_x0 + sw_px_w // 2, sw_y0 + sw_px_h + 15), "KCD1 Rocker Switch (12V)", fill=(220, 38, 38), font=font_bold, anchor="mt")

# PG7 Gland
gland_w = int(16 * sc3)
gland_h = int(14 * sc3)
gy0 = seam_sy - gland_h // 2
draw3.rectangle([sx - gland_w, gy0, sx, gy0 + gland_h], fill=(30, 33, 40), outline=(75, 82, 95), width=2)
draw3.rectangle([sx - gland_w - 16, gy0 + 4, sx - gland_w, gy0 + gland_h - 4], fill=(20, 22, 26))
draw3.rectangle([sx - gland_w - 55, gy0 + 7, sx - gland_w - 16, gy0 + gland_h - 7], fill=(15, 17, 20), outline=(40, 44, 52))
draw3.text((sx - gland_w - 28, gy0 - 15), "PG7 Gland & Cable", fill=(234, 88, 12), font=font_bold, anchor="mb")

# 45-degree angle marker
front_slope_x0 = sx + int(130 * sc3)
front_slope_x1 = sx + side_len
front_slope_y0 = sy
front_slope_y1 = sy + int(22 * sc3)
draw3.line([front_slope_x1, front_slope_y0, front_slope_x1, front_slope_y1], fill=(100, 116, 139), width=1)
draw3.text((front_slope_x0 + 25, front_slope_y0 + 15), "45°", fill=(245, 158, 11), font=font_h1)

# Downward sightline arrow
vec_x = sx + side_len - 15
vec_y = sy + int(11 * sc3)
draw3.line([vec_x, vec_y, vec_x + 75, vec_y + 75], fill=(245, 158, 11), width=3)
draw3.polygon([(vec_x + 75, vec_y + 75), (vec_x + 60, vec_y + 73), (vec_x + 73, vec_y + 60)], fill=(245, 158, 11))
draw_centered_text(draw3, vec_x + 130, vec_y + 85, "FOV: 45° Look-Down\nVector to Passenger Step", fill=(245, 158, 11), font=font_bold)

# Ceiling interface line
draw3.line([sx - 40, sy, sx + side_len + 40, sy], fill=(71, 85, 105), width=3)
for hx in range(sx - 40, sx + side_len + 40, 15):
    draw3.line([hx, sy, hx + 10, sy - 12], fill=(148, 163, 184), width=1)
draw3.text((sx + side_len // 2, sy - 20), "JEEPNEY CEILING FRAME (FLUSH MOUNT)", fill=(71, 85, 105), font=font_bold, anchor="mb")

# Dimensions
# Dimensions
draw_dim_h(draw3, sx, sx + side_len, sy + side_h + 40, "152.0 mm (Enclosure Length)")
draw_dim_v(draw3, sx - 120, sy, sy + side_h, "36.0 mm (Thickness)")

draw3.rectangle([(50, 830), (canvas_w - 50, 915)], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
draw3.text((70, 842), "HEADROOM CLEARANCE ADVANTAGE:", fill=(15, 23, 42), font=font_bold)
draw3.text((70, 868), "• Ultra-slim 36mm (1.4 inch) depth maintains maximum passenger headroom in traditional low-roof jeepneys.", fill=(51, 65, 85), font=font_body)
draw3.text((70, 888), "• Prevents accidental strikes from passengers boarding with tall hats, backpacks, or oversized market cargo.", fill=(51, 65, 85), font=font_body)

bg3.save(f"{out_dir}/FlowJeep_Ortho_RightSide_View.png", quality=95)


# ==============================================================================
# 4. REAR ELEVATION VIEW
# ==============================================================================
print("Rendering View 4: Rear Elevation...")
bg4 = Image.new("RGB", (canvas_w, canvas_h), color=(241, 245, 249))
draw4 = ImageDraw.Draw(bg4)

draw4.rectangle([(50, 30), (canvas_w - 50, 95)], fill=(15, 23, 42))
draw4.text((70, 42), "FLOWJEEP PROTOTYPE — VIEW 4: REAR ELEVATION", fill=(255, 255, 255), font=font_title)
draw4.text((70, 70), "Cable Entry, 4G LTE Antenna Port & Rear Bulkhead Interface | Width: 125.0 mm, Height: 36.0 mm", fill=(148, 163, 184), font=font_body)

rx = (canvas_w - w_px) // 2
ry = 380

tex_rear = create_fdm_texture(w_px, h_px, base_color=(42, 45, 52), layer_pitch=3)
mask_rear = Image.new("L", (w_px, h_px), 0)
mask_rear_draw = ImageDraw.Draw(mask_rear)
mask_rear_draw.rounded_rectangle([0, 0, w_px, h_px], radius=16, fill=255)
bg4.paste(tex_rear, (rx, ry), mask_rear)
draw4.rounded_rectangle([rx, ry, rx + w_px, ry + h_px], radius=16, outline=(85, 92, 105), width=3)

# Seam line
seam_ry = ry + int(16 * sc)
draw4.line([rx + 4, seam_ry, rx + w_px - 4, seam_ry], fill=(20, 22, 26), width=2)
draw4.line([rx + 4, seam_ry + 1, rx + w_px - 4, seam_ry + 1], fill=(70, 75, 88), width=1)

# Screws
draw_metallic_screw(draw4, rx + screw_margin, ry + screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw4, rx + w_px - screw_margin, ry + screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw4, rx + screw_margin, ry + h_px - screw_margin, radius=8, screw_type="hex")
draw_metallic_screw(draw4, rx + w_px - screw_margin, ry + h_px - screw_margin, radius=8, screw_type="hex")

# PG7 Cable Gland
gland_center_x = rx + int(35 * sc)
gland_center_y = ry + int(18 * sc)
draw4.polygon([
    (gland_center_x - 22, gland_center_y - 12),
    (gland_center_x, gland_center_y - 25),
    (gland_center_x + 22, gland_center_y - 12),
    (gland_center_x + 22, gland_center_y + 12),
    (gland_center_x, gland_center_y + 25),
    (gland_center_x - 22, gland_center_y + 12)
], fill=(30, 33, 40), outline=(75, 82, 95), width=2)
draw4.ellipse([gland_center_x - 12, gland_center_y - 12, gland_center_x + 12, gland_center_y + 12], fill=(12, 14, 18), outline=(50, 55, 65))
draw_centered_text(draw4, gland_center_x, ry + h_px + 20, "PG7 Waterproof Cable Gland\n(12V DC & IR Sensor Harness)", fill=(234, 88, 12), font=font_bold)

# SMA Female Antenna Port
sma_x = rx + int(90 * sc)
sma_y = ry + int(18 * sc)
draw4.polygon([
    (sma_x - 16, sma_y - 9),
    (sma_x, sma_y - 18),
    (sma_x + 16, sma_y - 9),
    (sma_x + 16, sma_y + 9),
    (sma_x, sma_y + 18),
    (sma_x - 16, sma_y + 9)
], fill=(202, 138, 4), outline=(254, 240, 138), width=2)
draw4.ellipse([sma_x - 8, sma_y - 8, sma_x + 8, sma_y + 8], fill=(161, 98, 7), outline=(234, 179, 8))
draw4.ellipse([sma_x - 3, sma_y - 3, sma_x + 3, sma_y + 3], fill=(254, 240, 138))
draw_centered_text(draw4, sma_x, ry + h_px + 20, "SMA Female Bulkhead Port\n(External 4G LTE Antenna)", fill=(161, 98, 7), font=font_bold)

# Label plate
label_w = int(35 * sc)
label_h = int(18 * sc)
label_x = rx + (w_px - label_w)//2
draw4.rectangle([label_x, ry + 15, label_x + label_w, ry + 15 + label_h], fill=(255, 255, 255), outline=(148, 163, 184), width=1)
draw4.text((label_x + label_w//2, ry + 22), "FLOWJEEP EDGE UNIT", fill=(15, 23, 42), font=font_small, anchor="mt")
draw4.text((label_x + label_w//2, ry + 36), "12V DC • Model FJ-01", fill=(71, 85, 105), font=font_small, anchor="mt")
draw4.text((label_x + label_w//2, ry + 50), "MAVANODA Jeepney Study", fill=(71, 85, 105), font=font_small, anchor="mt")

# Dimensions
draw_dim_h(draw4, rx, rx + w_px, ry - 45, "125.0 mm (Width)")
draw_dim_v(draw4, rx + w_px + 35, ry, ry + h_px, "36.0 mm (Thickness)")

draw4.rectangle([(50, 830), (canvas_w - 50, 915)], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
draw4.text((70, 842), "HARNESS & CELLULAR CONNECTIVITY:", fill=(15, 23, 42), font=font_bold)
draw4.text((70, 868), "• PG7 gland seals incoming 12V vehicle power and twin 3-pin E18-D80NK infrared sensor wiring harnesses.", fill=(51, 65, 85), font=font_body)
draw4.text((70, 888), "• SMA connector allows attaching a low-profile high-gain rubber ducky or adhesive window blade antenna for the Air780E module.", fill=(51, 65, 85), font=font_body)

bg4.save(f"{out_dir}/FlowJeep_Ortho_Rear_View.png", quality=95)


# ==============================================================================
# 5. MASTER COMPOSITE SHEET (2400 x 1600 px)
# ==============================================================================
print("Rendering Master Composite Sheet...")
master_w, master_h = 2400, 1600
master = Image.new("RGB", (master_w, master_h), color=(15, 23, 42))
draw_m = ImageDraw.Draw(master)

# Title Block Header
draw_m.rectangle([(0, 0), (master_w, 130)], fill=(2, 6, 23))
draw_m.text((60, 26), "FLOWJEEP HARDWARE PROTOTYPE — MASTER ORTHOGRAPHIC VIEWS", fill=(255, 255, 255), font=font_title)
draw_m.text((60, 80), "Engineering Drawings | Custom Enclosure for 140 mm x 113 mm FlowJeep Mainboard | 3D-Printed FDM Capstone Unit", fill=(56, 189, 248), font=font_body)

p_w = 1110
p_h = 660

def place_panel(img_path, target_x, target_y, title_text, desc_text):
    draw_m.rectangle([(target_x, target_y), (target_x + p_w, target_y + p_h)], fill=(30, 41, 59), outline=(51, 65, 85), width=2)
    draw_m.text((target_x + 25, target_y + 18), title_text, fill=(248, 250, 252), font=font_h1)
    draw_m.text((target_x + 25, target_y + 46), desc_text, fill=(148, 163, 184), font=font_small)
    
    img = Image.open(img_path)
    # Crop the drawing content from y=120 to y=810 to eliminate duplicate header/footer bars
    cropped = img.crop((40, 120, img.width - 40, 820))
    w_fit = p_w - 40
    h_fit = p_h - 90
    aspect = cropped.width / cropped.height
    if w_fit / aspect <= h_fit:
        h_fit = int(w_fit / aspect)
    else:
        w_fit = int(h_fit * aspect)
    img_res = cropped.resize((w_fit, h_fit), Image.Resampling.LANCZOS)
    x_pos = target_x + (p_w - w_fit) // 2
    y_pos = target_y + 75 + (p_h - 75 - h_fit) // 2
    master.paste(img_res, (x_pos, y_pos))

place_panel(f"{out_dir}/FlowJeep_Ortho_Front_View.png", 60, 160, 
            "VIEW 1: FRONT ELEVATION (SENSOR FACE)", 
            "125.0 mm Width | ESP32-CAM Aperture (Ø14mm), Dual 5mm Status LEDs, Reset Button & Assembly Screws")

place_panel(f"{out_dir}/FlowJeep_Ortho_Top_View.png", 1230, 160, 
            "VIEW 2: TOP PLAN VIEW (CEILING INTERFACE)", 
            "152.0 x 125.0 mm | Internal 140x113mm PCB Fitment, 4x Corner Ceiling Flange Tabs (175mm Span)")

place_panel(f"{out_dir}/FlowJeep_Ortho_RightSide_View.png", 60, 850, 
            "VIEW 3: RIGHT SIDE ELEVATION (WEDGE PROFILE)", 
            "36.0 mm Ultra-Flat Thickness | 45° Look-Down Camera Vector, KCD1 Rocker Switch & PG7 Gland")

place_panel(f"{out_dir}/FlowJeep_Ortho_Rear_View.png", 1230, 850, 
            "VIEW 4: REAR ELEVATION (HARNESS & ANTENNA)", 
            "Bulkhead Interface | PG7 Waterproof Compression Gland for 12V/IR Wiring & SMA Female 4G Port")

# Footer
draw_m.rectangle([(0, 1540), (master_w, 1600)], fill=(2, 6, 23))
draw_m.text((60, 1558), "FlowJeep Capstone Project • First Angle Orthographic Projection • Material: Matte Black PETG/PLA+ (FDM 0.2mm) • All Dimensions in Millimeters (mm)", fill=(148, 163, 184), font=font_body)

master_output = f"{out_dir}/00_FlowJeep_Master_Orthographic_Blueprint.png"
master.save(master_output, quality=95)
print("Saved Master Composite Sheet:", master_output)
