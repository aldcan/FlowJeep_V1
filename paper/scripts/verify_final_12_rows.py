import numpy as np
from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)
w, h = img.size
print(f"Verified image size: {w}x{h}")

# Check 12 rows: top is 210, height 54
for r_idx in range(12):
    cy = int(210 + r_idx * 54 + 27.0)
    
    # Check text at x: 100..500
    t_slice = arr[cy-10:cy+10, 100:500]
    has_text = np.sum(t_slice.mean(axis=2) < 80) > 30
    
    # Check bar at x: 590..1750
    b_slice = arr[cy-10:cy+10, 590:1750]
    diff = np.abs(b_slice.astype(float) - [250, 246, 239]).sum(axis=2)
    has_bar = np.sum(diff > 45) > 50
    
    # Check badge at x: 700..1400
    badge_slice = arr[cy-10:cy+10, 700:1400]
    has_badge = np.sum(badge_slice.mean(axis=2) < 80) > 10
    
    # Find start and end x of bar
    bar_xs = np.where(diff > 45)[1] + 590
    b_min_x = bar_xs.min() if len(bar_xs) > 0 else 0
    b_max_x = bar_xs.max() if len(bar_xs) > 0 else 0
    
    print(f"Row {r_idx+1:02d} (y={cy}): text={has_text}, bar={has_bar}, x={b_min_x}..{b_max_x}, badge={has_badge}")
