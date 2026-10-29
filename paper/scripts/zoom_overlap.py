import numpy as np
from PIL import Image

crop = Image.open('paper/crop_overlap_debug.png')
print("crop size:", crop.size)

# Let's crop smaller slices around y=100..200
# and save an enlarged version to see what is touching or overlapping!
slice1 = crop.crop((50, 80, 500, 220))
slice1_zoom = slice1.resize((slice1.width * 2, slice1.height * 2), Image.NEAREST)
slice1_zoom.save('paper/slice1_zoom.png')
print("Saved slice1_zoom.png")
