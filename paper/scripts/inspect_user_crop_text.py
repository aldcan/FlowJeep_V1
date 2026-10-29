import numpy as np
from PIL import Image

user_crop = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793120667445_88628d4f.png')
w, h = user_crop.size

# Let's inspect where dark pixels (text) are in user_crop
arr = np.array(user_crop.convert('RGB'))
text_pixels = np.where(arr.mean(axis=2) < 80)
print("Dark text pixels count:", len(text_pixels[0]))

# Let's find connected components or x, y ranges of each text "0%"
# Row 1 (purple bar text): y ~ 20..45
# Row 2 (orange bar): has text?
# Row 3 (yellow bar text): y ~ 130..165
# Row 4 (yellow bar text): y ~ 170..205

for band_idx, (y1, y2) in enumerate([(15, 50), (90, 130), (130, 170), (170, 210)]):
    sub = arr[y1:y2, :]
    ys, xs = np.where(sub.mean(axis=2) < 80)
    if len(xs) > 0:
        print(f"Band {band_idx+1} (y={y1}..{y2}): text found at x={xs.min()}..{xs.max()}")
    else:
        print(f"Band {band_idx+1} (y={y1}..{y2}): NO text found")
