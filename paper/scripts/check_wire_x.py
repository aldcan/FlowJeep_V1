import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)

# Wire is green:
wire = (g > r + 15) & (g > b + 15) & (g < 240)
# Dark lines/dots (black or dark green):
dark = (r < 100) & (g < 120) & (b < 100)
wire_or_dot = wire | dark

# Let's inspect a horizontal slice across x in [150..350] at y=360 (IR1 OUT):
# In EasyEDA:
# IR1 connector OUT pin is at x ≈ 180.
# Between x=180 and x=280: there is R3 (pullup) and a wire.
# Let's print x coordinates where wire is present at y=360:
print("Wire x at y=360 (IR1):", np.where(wire[360, :])[0])
print("Wire x at y=375 (IR1):", np.where(wire[375, :])[0])
print("Wire x at y=456 (GPS):", np.where(wire[456, :])[0])
print("Wire x at y=521 (IR2):", np.where(wire[521, :])[0])
print("Wire x at y=667 (Air TX):", np.where(wire[667, :])[0])
print("Wire x at y=682 (Air RX):", np.where(wire[682, :])[0])
