import numpy as np
from PIL import Image

crop_left = Image.open('paper/crop_left_test.png')
arr = np.array(crop_left)
print("Crop left shape:", arr.shape)
print("Min pixel val:", arr.min(axis=(0,1)))
print("Max pixel val:", arr.max(axis=(0,1)))
# Check if there are dark pixels (text) in crop_left
dark_pixels = np.where(arr.mean(axis=2) < 80)
print("Count of dark pixels in crop_left:", len(dark_pixels[0]))
if len(dark_pixels[0]) > 0:
    print("X-range of dark pixels:", dark_pixels[1].min(), dark_pixels[1].max())
    print("Y-range of dark pixels:", dark_pixels[0].min(), dark_pixels[0].max())
