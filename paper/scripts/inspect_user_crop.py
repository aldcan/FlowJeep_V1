import numpy as np
from PIL import Image

uploaded_img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793120667445_88628d4f.png').convert('RGB')
arr = np.array(uploaded_img)
h, w, _ = arr.shape
print("Uploaded image shape:", w, h)

# Let's inspect where the bars are in this image
# The bars are:
# 1. Purple bar
# 2. Orange bar
# 3. Yellow bar
# 4. Another yellow bar

# Let's find horizontal slices with bar colors
# Purple: R > 180, B > 230, G < 200
# Orange: R > 240, G ~ 200..230, B ~ 150..180
# Yellow: R > 240, G > 220, B < 150

for y in range(h):
    row = arr[y]
    has_purple = np.any((row[:, 0] > 180) & (row[:, 2] > 230) & (row[:, 1] < 200))
    has_orange = np.any((row[:, 0] > 240) & (row[:, 1] > 180) & (row[:, 1] < 235) & (row[:, 2] > 140) & (row[:, 2] < 200))
    has_yellow = np.any((row[:, 0] > 240) & (row[:, 1] > 220) & (row[:, 2] < 150))
    types = []
    if has_purple: types.append("Purple")
    if has_orange: types.append("Orange")
    if has_yellow: types.append("Yellow")
    if types:
        if y % 3 == 0:
            print(f"y={y:3d}: {' + '.join(types)}")
