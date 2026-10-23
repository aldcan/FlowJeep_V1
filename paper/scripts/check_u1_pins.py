import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')

# Left side of U1 has 8 pins.
# Let's crop x in [345..420] from y=100 to y=250:
crop_left = img[90:240, 340:430]
cv2.imwrite('paper/scripts/u1_left_pins.png', crop_left)

# Let's print ASCII of u1_left_pins.png:
gray = cv2.cvtColor(crop_left, cv2.COLOR_BGR2GRAY)
print("=== U1 Left Pins (y=90 to 240, x=340 to 430) ===")
for r_idx, row in enumerate(gray[::2, ::2]):
    line = ''.join('#' if p < 200 else ' ' for p in row)
    print(f"{(90+r_idx*2):3d}: {line}")
