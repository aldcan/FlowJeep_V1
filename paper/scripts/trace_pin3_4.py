import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)
wire = (g > r + 15) & (g > b + 15) & (g < 240)

# Let's inspect Pin 3 (y=140) and Pin 4 (y=155) at x in [250..355]:
# Pin 3 is IO12:
# Wire leaves at (140, 353), goes left.
# Does it go to x=295?
# Let's see what is at (140, 295):
print("At (140, 295):")
# Check where the wire goes from (140, 295):
# Up, down, left?
for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
    print(f"  dir ({dy}, {dx}): wire={wire[140+dy*3, 295+dx*3]}")

# Pin 4 is IO13:
# Wire leaves at (155, 353), goes left.
# Does it go to x=295?
print("At (155, 295):")
for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
    print(f"  dir ({dy}, {dx}): wire={wire[155+dy*3, 295+dx*3]}")

# Where does the line at x=310 come from?
# It runs y=213 to y=522.
# At y=213, where does it turn?
# Check horizontal line at y=213..215 from x=250 to 350:
print("Horizontal at y=213..214:")
for x in range(250, 355):
    if wire[213:215, x].any():
        print(f"  wire at x={x}")
