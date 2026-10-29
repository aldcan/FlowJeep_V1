import numpy as np
from PIL import Image

img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png').convert('RGB')
arr = np.array(img)
h, w, _ = arr.shape

# Let's find pixels where red is dominant and dark (the maroon card border)
# The border is roughly (120-160, 20-40, 20-40)
maroon_mask = (arr[:, :, 0] > 100) & (arr[:, :, 0] < 180) & (arr[:, :, 1] < 40) & (arr[:, :, 2] < 40)
ys, xs = np.where(maroon_mask)

print(f"Maroon border detected:")
print(f"  X range: {xs.min()} to {xs.max()} (width: {xs.max() - xs.min()})")
print(f"  Y range: {ys.min()} to {ys.max()} (height: {ys.max() - ys.min()})")

# Let's check card background color inside
card_bg_sample = arr[ys.min() + 30:ys.max() - 30, xs.min() + 30:xs.max() - 30]
print(f"Card background color median: {np.median(card_bg_sample, axis=(0,1))}")

# Slide background color (e.g. top left)
slide_bg_sample = arr[10:50, 100:200]
print(f"Slide background color median: {np.median(slide_bg_sample, axis=(0,1))}")
