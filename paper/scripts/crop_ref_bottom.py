from PIL import Image

ref_img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png')
# bottom area of ref_img
w, h = ref_img.size
crop_ref_bottom = ref_img.crop((550, 280, 1010, 480))
crop_ref_bottom.save('paper/ref_bottom_crop.png')
print("Saved ref_bottom_crop.png")
