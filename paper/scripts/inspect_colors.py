import numpy as np
from PIL import Image

img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png').convert('RGB')
arr = np.array(img)

# Let's inspect bar colors:
# Hardware bar (row 1, x ~ 400, y ~ 135)
print("Hardware bar color (sample):", arr[130:135, 400:410].mean(axis=(0,1)))
# Software bar (x ~ 400, y ~ 240)
print("Software bar color (sample):", arr[235:240, 400:410].mean(axis=(0,1)))
# Mobile app bar (x ~ 500, y ~ 300)
print("Mobile app bar color (sample):", arr[295:300, 500:510].mean(axis=(0,1)))
# Orange bar (x ~ 500, y ~ 370)
print("Orange bar color (sample):", arr[365:370, 500:510].mean(axis=(0,1)))
# Yellow bar (x ~ 600, y ~ 440)
print("Yellow bar color (sample):", arr[435:440, 600:610].mean(axis=(0,1)))
# Light blue bar (0%)
print("Light blue (0%) bar color (sample):", arr[315:320, 680:690].mean(axis=(0,1)))
# Light purple (0%) bar color
print("Light purple (0%) bar color (sample):", arr[340:345, 680:690].mean(axis=(0,1)))
# Defense week column color
print("Defense week column color:", arr[200:205, 640:650].mean(axis=(0,1)))
