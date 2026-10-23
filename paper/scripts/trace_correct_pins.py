import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
g = rgb[:, :, 1].astype(int)
r = rgb[:, :, 0].astype(int)
b = rgb[:, :, 2].astype(int)
wire = (g > r + 15) & (g > b + 15) & (g < 240)

pins = [
    (3, 'IO12', 156),
    (4, 'IO13', 170),
    (5, 'IO15', 184),
    (6, 'IO14', 198),
    (7, 'IO2',  214),
    (8, 'IO4',  228)
]

for pnum, pname, py in pins:
    # Trace wire horizontally to the left from x=353:
    x = 353
    while x > 50 and wire[py, x]:
        x -= 1
    turn_x = x + 1
    # Trace vertical segment at turn_x:
    up = py
    while up > 50 and wire[up, turn_x]:
        up -= 1
    down = py
    while down < 800 and wire[down, turn_x]:
        down += 1
    print(f"Pin {pnum} ({pname}, y={py}) goes left to x={turn_x}, then vertical: y={up+1}..{down-1}")
    
    # At the bottom or top of this vertical line, where does it turn?
    # Check at (down-1, turn_x):
    end_y = down - 1
    xl = turn_x
    while xl > 50 and wire[end_y, xl]:
        xl -= 1
    xr = turn_x
    while xr < 800 and wire[end_y, xr]:
        xr += 1
    print(f"   At bottom y={end_y}: turns horizontal x={xl+1}..{xr-1}")
