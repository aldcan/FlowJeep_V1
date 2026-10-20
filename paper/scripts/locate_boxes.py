import cv2
import numpy as np
from PIL import Image

im = Image.open('paper/scripts/extracted_images/final_ms_image3.png').convert('L')
gray = np.array(im)

# Threshold: background is white (255), lines are black (0)
_, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

# Find contours
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

boxes = []
for cnt in contours:
    approx = cv2.approxPolyDP(cnt, 0.02 * cv2.arcLength(cnt, True), True)
    x, y, w, h = cv2.boundingRect(cnt)
    if w > 60 and h > 20 and w < 400 and h < 200: # filter out whole image or tiny noise
        boxes.append((x, y, w, h))

# Sort boxes by y, then x
boxes = sorted(boxes, key=lambda b: (b[0] // 100, b[1]))
print(f"Found {len(boxes)} candidate boxes:")
for idx, (x, y, w, h) in enumerate(boxes):
    print(f"Box {idx:02d}: x={x}, y={y}, w={w}, h={h}")
