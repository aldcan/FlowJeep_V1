import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)
wire = (g > r + 15) & (g > b + 15) & (g < 240)

# Check top and bottom of each vertical wire:
cols = [295, 302, 310, 339, 347, 354]

for c in cols:
    ys = np.where(wire[:, c-1:c+2].any(axis=1))[0]
    # Find connected segments
    # break into contiguous segments
    segs = []
    start = ys[0]
    prev = ys[0]
    for y in ys[1:]:
        if y > prev + 5: # gap
            segs.append((start, prev))
            start = y
        prev = y
    segs.append((start, prev))
    print(f"Column x~{c}: segments {segs}")
