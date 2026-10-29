import numpy as np
from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)

# Let's crop the bottom right area (x: 1000..1800, y: 650..950)
crop_bottom = img.crop((1000, 650, 1800, 950))
crop_bottom.save('paper/crop_bottom_verified.png')

# Let's find all text labels "0%" and "25%" in this bottom area
sub = arr[650:950, 1000:1800]
dark = sub.mean(axis=2) < 80
ys, xs = np.where(dark)

print(f"Total dark pixels in bottom right: {len(xs)}")
print(f"X-span: {xs.min()}..{xs.max()}, Y-span: {ys.min()}..{ys.max()}")

# Let's check the vertical center of each of rows 12, 13, 14, 15, 16
# Expected y:
# Row 12: 196 + 11*45 + 22.5 = 713.5
# Row 13: 196 + 12*45 + 22.5 = 758.5
# Row 14: 196 + 13*45 + 22.5 = 803.5
# Row 15: 196 + 14*45 + 22.5 = 848.5
# Row 16: 196 + 15*45 + 22.5 = 893.5

for r_idx in range(11, 16):
    ey = int(196 + r_idx * 45 + 22.5)
    row_slice = arr[ey-10:ey+10, 600:1750]
    # check colors present
    diff = np.abs(row_slice.astype(float) - [250, 246, 239]).sum(axis=2)
    has_bar = np.sum(diff > 45) > 50
    print(f"Row {r_idx+1:02d} (expected y={ey}): has_bar={has_bar}")
