import numpy as np
from PIL import Image

user_crop = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793120667445_88628d4f.png').convert('RGB')
ref_img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png').convert('RGB')
our_img = Image.open('paper/flowjeep_gantt_chart_71_percent.png').convert('RGB')

arr_crop = np.array(user_crop)
arr_ref = np.array(ref_img)
arr_our = np.array(our_img)

print("Crop shape:", arr_crop.shape)
print("Ref shape:", arr_ref.shape)
print("Our shape:", arr_our.shape)

# Let's search if arr_crop is a sub-image of ref_img or our_img
# Check small 20x20 patch
patch = arr_crop[50:70, 50:70]

def find_patch(src, p):
    sh, sw, _ = src.shape
    ph, pw, _ = p.shape
    for y in range(0, sh - ph, 5):
        for x in range(0, sw - pw, 5):
            if np.all(np.abs(src[y:y+ph, x:x+pw].astype(int) - p.astype(int)) < 3):
                return (x, y)
    return None

print("In ref_img:", find_patch(arr_ref, patch))
print("In our_img:", find_patch(arr_our, patch))
