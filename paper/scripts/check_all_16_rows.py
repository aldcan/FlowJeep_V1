import numpy as np
from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)

# For each of the 16 rows, let's find the bar center by checking x from 590 to 1700
print("--- Checking All 16 Rows ---")
for row_idx in range(16):
    expected_y = 196 + row_idx * 45 + 22.5
    y_min = int(expected_y - 15)
    y_max = int(expected_y + 15)
    
    # Check text label at x: 80..500
    label_sub = arr[y_min:y_max, 80:500]
    dark_ys, dark_xs = np.where(label_sub.mean(axis=2) < 90)
    label_cy = (dark_ys.mean() + y_min) if len(dark_ys) > 0 else None
    
    # Check bar at x: 590..1700 (card background is [250, 246, 239])
    card_sub = arr[y_min:y_max, 590:1700]
    diff = np.abs(card_sub.astype(float) - [250, 246, 239]).sum(axis=2)
    # Defense week is [255, 216, 222] (diff from bg is ~35)
    # True bar pixels have diff > 45
    bar_ys, bar_xs = np.where(diff > 45)
    bar_cy = (bar_ys.mean() + y_min) if len(bar_ys) > 0 else None
    
    diff_px = (bar_cy - label_cy) if (label_cy is not None and bar_cy is not None) else None
    diff_str = f"diff={diff_px:+.1f}px" if diff_px is not None else "N/A"
    
    print(f"Row {row_idx+1:02d}: label_y={label_cy:.1f}, bar_y={bar_cy:.1f} | {diff_str}")
