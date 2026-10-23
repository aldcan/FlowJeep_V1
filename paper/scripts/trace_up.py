import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)
wire = (g > r + 15) & (g > b + 15) & (g < 240)

# Trace x=295 going UP from y=140:
y = 140
while y > 10 and wire[y, 295]:
    y -= 1
print(f"x=295 going up ends/turns at y={y}")
# Check horizontal line at y or y+1:
for test_y in [y, y+1]:
    row = np.where(wire[test_y, :])[0]
    print(f"  At y={test_y}, horizontal wire at x={row}")

# Check where it turns or goes from there:
