import numpy as np
from PIL import Image

img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png').convert('RGB')
arr = np.array(img)

# Filter for the card outline (ignoring the far left edge x < 50)
maroon_mask = (arr[:, :, 0] > 110) & (arr[:, :, 0] < 170) & (arr[:, :, 1] < 45) & (arr[:, :, 2] < 45)
maroon_mask[:, :60] = False # exclude left margin
ys, xs = np.where(maroon_mask)

print(f"Card Box Outline:")
print(f"  left: {xs.min()}, right: {xs.max()}, top: {ys.min()}, bottom: {ys.max()}")

# Let's inspect where the week labels are
# Below ys.max(), what is the y coordinate of W1..W20?
print(f"Image height: {arr.shape[0]}")
