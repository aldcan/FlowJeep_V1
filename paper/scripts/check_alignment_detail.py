import numpy as np
from PIL import Image

img = Image.open('paper/gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)

# Labels column: x between 100 and 390
# Let's find rows with text pixels
label_area = arr[:, 100:390]
is_text = label_area.mean(axis=2) < 100
row_has_text = np.any(is_text, axis=1)

# Find contiguous text blocks
text_blocks = []
in_block = False
start_y = 0
for y, has_text in enumerate(row_has_text):
    if y < 100 or y > 660:
        continue
    if has_text and not in_block:
        in_block = True
        start_y = y
    elif not has_text and in_block:
        in_block = False
        text_blocks.append((start_y, y, (start_y + y) / 2))

print(f"Found {len(text_blocks)} text label rows:")
for idx, (sy, ey, cy) in enumerate(text_blocks):
    print(f"  Label {idx+1:02d}: y={sy}..{ey} (center={cy:.1f})")

# Let's find bar centers across y = 100..660
# Look at x ~ 600
bar_col = arr[:, 600]
# Card bg is around (250, 246, 239). Any pixel differing significantly is a bar or grid or defense week
# Specifically, check across x from 450 to 800
bar_rows = []
for y in range(120, 650):
    row_slice = arr[y, 450:850]
    # check if there's any colored pixel (std dev of rgb > 20 or luminance < 200)
    # defense week is pink (255, 216, 222) -> std is ~17
    # bars have vivid colors
    diff = np.abs(row_slice.astype(float) - [250, 246, 239]).sum(axis=1)
    # if many pixels differ, it's a bar row
    if np.sum(diff > 40) > 100:
        bar_rows.append(y)

# Find contiguous bar blocks
bar_blocks = []
in_block = False
start_y = 0
for y in range(120, 650):
    is_bar = y in bar_rows
    if is_bar and not in_block:
        in_block = True
        start_y = y
    elif not is_bar and in_block:
        in_block = False
        bar_blocks.append((start_y, y, (start_y + y) / 2))

print(f"\nFound {len(bar_blocks)} bar rows:")
for idx, (sy, ey, cy) in enumerate(bar_blocks):
    diff_from_text = (cy - text_blocks[idx][2]) if idx < len(text_blocks) else None
    diff_str = f"diff={diff_from_text:+.1f}px" if diff_from_text is not None else ""
    print(f"  Bar {idx+1:02d}: y={sy}..{ey} (center={cy:.1f}) | {diff_str}")
