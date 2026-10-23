import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
# Convert BGR to RGB
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Green wire mask:
# Wires are green: G is significantly higher than R and B
g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)
wire_mask = (g > r + 15) & (g > b + 15) & (g < 240)

# Also junction dots (dark filled circles at intersections):
# Junction dots are dark green/black: r < 80, g < 120, b < 80
dot_mask = (r < 80) & (g < 120) & (b < 80) & ((g > r + 5) | (r < 40))

# Save debug visualization of wire mask
cv2.imwrite('paper/scripts/wire_mask.png', (wire_mask * 255).astype(np.uint8))

# Let's check each peripheral pin coordinate:
# IR1:
# Connector IR1 has 3 pins:
# Pin 1 (-/GND): connected to GND symbol
# Pin 2 (OUT): connected to R3 (10k pullup to 3V) and to wire
# Pin 3 (+/5V): connected to 5V

# Let's inspect the exact coordinate of IR1 OUT:
# Let's search around x in [180..240], y in [340..380]
print("Checking IR1 area:")
for y in range(350, 375):
    for x in range(180, 240):
        if wire_mask[y, x]:
            # find horizontal wire leaving OUT
            pass

# Let's trace from IR1 OUT (around x=220, y=360):
# Find all wire pixels connected to IR1 OUT:
# In the schematic:
# IR1 OUT wire goes horizontally right. Where does it end?
# Let's trace it to the right:
y_ir1 = 360
for y in range(358, 363):
    if wire_mask[y, 220:250].any():
        y_ir1 = y
        break

x_ir1 = 220
while x_ir1 < 800 and (wire_mask[y_ir1, x_ir1] or dot_mask[y_ir1, x_ir1]):
    x_ir1 += 1
print(f"IR1 OUT wire at y={y_ir1} extends right to x={x_ir1}")

# Check vertical at x_ir1:
y_min = y_ir1
while y_min > 50 and (wire_mask[y_min, x_ir1-1] or dot_mask[y_min, x_ir1-1]):
    y_min -= 1
y_max = y_ir1
while y_max < 800 and (wire_mask[y_max, x_ir1-1] or dot_mask[y_max, x_ir1-1]):
    y_max += 1
print(f"At x={x_ir1-1}, vertical line extends from y={y_min} to y={y_max}")

# Now IR2 OUT (around y=521, x=220):
y_ir2 = 521
x_ir2 = 220
while x_ir2 < 800 and (wire_mask[y_ir2, x_ir2] or dot_mask[y_ir2, x_ir2]):
    x_ir2 += 1
print(f"IR2 OUT wire at y={y_ir2} extends right to x={x_ir2}")

y_min2 = y_ir2
while y_min2 > 50 and (wire_mask[y_min2, x_ir2-1] or dot_mask[y_min2, x_ir2-1]):
    y_min2 -= 1
y_max2 = y_ir2
while y_max2 < 800 and (wire_mask[y_max2, x_ir2-1] or dot_mask[y_max2, x_ir2-1]):
    y_max2 += 1
print(f"At x={x_ir2-1}, vertical line extends from y={y_min2} to y={y_max2}")
