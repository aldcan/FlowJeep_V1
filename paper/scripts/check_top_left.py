import cv2
import numpy as np

img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
# let's save a zoomed image of this region:
crop = img[50:150, 270:370]
cv2.imwrite('paper/scripts/zoom_top_left.png', crop)

# Let's check what is in that region
for y in range(80, 110):
    for x in range(280, 310):
        b, g, r = img[y, x]
        if not (b > 240 and g > 240 and r > 240): # not white
            # print if not white
            pass
print("Saved zoom_top_left.png")
