import numpy as np
from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)
w, h = img.size
print(f"Verified image size: {w}x{h}")

# Check top legend area
sub_legend = arr[130:175, 520:1820]
# Count colors
print("Legend area pixels inspected")

# Check rows from y=196 to y=920
for r_idx in range(16):
    cy = int(196 + r_idx * 45 + 22.5)
    
    # Check text at x: 100..500
    t_slice = arr[cy-10:cy+10, 100:500]
    has_text = np.sum(t_slice.mean(axis=2) < 80) > 30
    
    # Check bar at x: 590..1750
    b_slice = arr[cy-10:cy+10, 590:1750]
    diff = np.abs(b_slice.astype(float) - [250, 246, 239]).sum(axis=2)
    has_bar = np.sum(diff > 45) > 50
    
    # Check badge at x: 1000..1800
    badge_slice = arr[cy-10:cy+10, 1000:1800]
    has_badge = np.sum(badge_slice.mean(axis=2) < 80) > 10
    
    print(f"Row {r_idx+1:02d} (y={cy}): text={has_text}, bar={has_bar}, badge_present={has_badge}")
