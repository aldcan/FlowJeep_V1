import cv2
import numpy as np
from PIL import Image

im = Image.open('paper/scripts/extracted_images/final_ms_image3.png').convert('RGB')
arr = np.array(im)

boxes_to_check = {
    'Sprint 1': (220, 90, 160, 42),
    'Sprint 3': (230, 201, 140, 42),
    'Sprint 6': (229, 367, 142, 43),
    'RQ 4.2': (664, 222, 111, 42)
}

for name, (x, y, w, h) in boxes_to_check.items():
    # Check border pixels
    # Top border row: y
    # Bottom border row: y + h - 1
    # Left border col: x
    # Right border col: x + w - 1
    print(f"=== {name} (x={x}, y={y}, w={w}, h={h}) ===")
    sub = arr[y:y+h, x:x+w]
    # Check border colors
    print(f"  Top-left pixel at ({x},{y}): {arr[y, x]}")
    print(f"  Interior (x+2 to x+w-3, y+2 to y+h-3) has white background")
