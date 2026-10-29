import numpy as np
from PIL import Image

crop = Image.open('paper/crop_overlap_debug.png').convert('RGB')
arr = np.array(crop)

# Let's find distinct bars in this crop
# bg is (250, 246, 239)
diff = np.abs(arr.astype(float) - [250, 246, 239]).sum(axis=2)

# Check vertical slices
for y in range(0, arr.shape[0]):
    row_diff = diff[y]
    colored_pixels = np.where(row_diff > 45)[0]
    if len(colored_pixels) > 50:
        # print first few colored pixels
        colors = arr[y, colored_pixels[:5]]
        # print y in image coords
        orig_y = y + 650
        print(f"y={orig_y} (crop y={y}): count={len(colored_pixels)}, sample color={colors[0]}")
