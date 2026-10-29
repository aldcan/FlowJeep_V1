import numpy as np
from PIL import Image

crop_left = Image.open('paper/crop_left_test.png')
arr = np.array(crop_left)

# In crop_left (y goes from 150 to 600 in original image, x goes from 0 to 600)
# Look at x between 100 and 480 (where the text is, avoiding the left stripes at x < 65)
sub = arr[:, 80:480]
is_dark = sub.mean(axis=2) < 100
row_has_text = np.any(is_dark, axis=1)

blocks = []
in_b = False
sy = 0
for y, has_t in enumerate(row_has_text):
    if has_t and not in_b:
        in_b = True
        sy = y
    elif not has_t and in_b:
        in_b = False
        blocks.append((sy + 150, y + 150, (sy + y)/2 + 150))

print(f"Detected {len(blocks)} text labels in y=150..600:")
for i, (s, e, c) in enumerate(blocks):
    print(f"  Row {i+1}: y={s}..{e} (center={c:.1f})")
