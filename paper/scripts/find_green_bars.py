import numpy as np
from PIL import Image

crop_center = Image.open('paper/crop_center_test.png')
arr = np.array(crop_center)

# In crop_center (y: 120..600, x: 500..1200)
# Look at green bars at x around 600..700 (which is 100..200 in crop_center)
sub = arr[:, 100:200]
# green bar: G > 110, R < 80, B < 80
is_green = (sub[:, :, 1] > 100) & (sub[:, :, 0] < 80) & (sub[:, :, 2] < 80)
row_has_green = np.any(is_green, axis=1)

blocks = []
in_b = False
sy = 0
for y, has_g in enumerate(row_has_green):
    if has_g and not in_b:
        in_b = True
        sy = y
    elif not has_g and in_b:
        in_b = False
        blocks.append((sy + 120, y + 120, (sy + y)/2 + 120))

print(f"Detected {len(blocks)} green bars in y=120..600:")
for i, (s, e, c) in enumerate(blocks):
    print(f"  Green Bar {i+1}: y={s}..{e} (center={c:.1f})")
