import numpy as np
from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape
print(f"Image dimensions: {w}x{h}")

# Check labels: x between 100 and 550
label_area = arr[:, 100:550]
is_text = label_area.mean(axis=2) < 80
row_has_text = np.any(is_text, axis=1)

text_blocks = []
in_block = False
start_y = 0
for y, has_text in enumerate(row_has_text):
    if y < 140 or y > 1020:
        continue
    if has_text and not in_block:
        in_block = True
        start_y = y
    elif not has_text and in_block:
        in_block = False
        text_blocks.append((start_y, y, (start_y + y) / 2))

print(f"Found {len(text_blocks)} text labels:")

# Check bars: x between 700 and 1100
bar_rows = []
for y in range(150, 1020):
    row_slice = arr[y, 700:1100]
    # Card bg is around (250, 246, 239)
    diff = np.abs(row_slice.astype(float) - [250, 246, 239]).sum(axis=1)
    if np.sum(diff > 45) > 60:
        bar_rows.append(y)

bar_blocks = []
in_block = False
start_y = 0
for y in range(150, 1020):
    is_bar = y in bar_rows
    if is_bar and not in_block:
        in_block = True
        start_y = y
    elif not is_bar and in_block:
        in_block = False
        bar_blocks.append((start_y, y, (start_y + y) / 2))

print(f"Found {len(bar_blocks)} bars:")
for i in range(max(len(text_blocks), len(bar_blocks))):
    t_center = text_blocks[i][2] if i < len(text_blocks) else None
    b_center = bar_blocks[i][2] if i < len(bar_blocks) else None
    diff = (b_center - t_center) if (t_center is not None and b_center is not None) else None
    diff_str = f"diff={diff:+.1f}px" if diff is not None else ""
    print(f"  Row {i+1:02d}: text_y={t_center:.1f}, bar_y={b_center:.1f} | {diff_str}")
