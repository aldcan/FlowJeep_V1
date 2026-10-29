import numpy as np
from PIL import Image

img = Image.open('paper/crop_overlap_debug.png').convert('RGB')
arr = np.array(img)

# In crop_overlap_debug (which was cropped from (1000, 650, 1800, 950) in 1920x1080)
# Look at y from 0 to 300:
# Row 12 (Purple): orig y ~ 691..736 -> crop y ~ 41..86
# Row 13 (bench test): ended at x=44% so NOT in this crop!
# Row 14 (Field calib): orig y ~ 781..826 -> crop y ~ 131..176
# Row 15 (10-day eval): orig y ~ 826..871 -> crop y ~ 176..221
# Row 16 (ISO survey): orig y ~ 871..916 -> crop y ~ 221..266

# NOTICE: Row 14 ends at crop y = 176, and Row 15 starts at crop y = 176!
# Are Row 14 and Row 15 touching or overlapping?
print("Let's check the y-range of Row 14 bar (orange) and Row 15 bar (yellow):")

# Find orange pixels
ys_orange, xs_orange = np.where((arr[:, :, 0] > 240) & (arr[:, :, 1] > 180) & (arr[:, :, 1] < 235) & (arr[:, :, 2] > 140) & (arr[:, :, 2] < 200))
print(f"Orange bar y-range: {ys_orange.min()} to {ys_orange.max()} (center: {ys_orange.mean():.1f})")

# Find yellow pixels
ys_yellow, xs_yellow = np.where((arr[:, :, 0] > 240) & (arr[:, :, 1] > 220) & (arr[:, :, 2] < 150))
print(f"Yellow bars y-range: {ys_yellow.min()} to {ys_yellow.max()}")
