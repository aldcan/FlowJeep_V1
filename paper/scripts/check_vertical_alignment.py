import numpy as np
from PIL import Image

img = Image.open('paper/gantt_chart_71_percent.png').convert('RGB')
arr = np.array(img)

# Let's find vertical centers of text in the label column (x: 200-350)
label_strip = arr[:, 250:350]
# dark text pixels: luminance < 80
text_pixels = np.where(label_strip.mean(axis=2) < 80)
unique_ys = np.unique(text_pixels[0])

# Let's find vertical centers of green bars in the chart (x: 450-500)
bar_strip = arr[:, 450:500]
# green bar pixels: G > 100, R < 70, B < 70
green_pixels = np.where((bar_strip[:, :, 1] > 90) & (bar_strip[:, :, 0] < 70) & (bar_strip[:, :, 2] < 70))
green_ys = np.unique(green_pixels[0])

print(f"Text y-range: {unique_ys.min()} to {unique_ys.max()}, total y-values: {len(unique_ys)}")
print(f"Green bar y-range: {green_ys.min()} to {green_ys.max()}, total y-values: {len(green_ys)}")
