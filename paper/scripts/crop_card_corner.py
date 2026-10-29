import sys
from PIL import Image

img = Image.open('C:/Users/LENOVO/.gemini/antigravity/brain/ca002cf1-7141-4505-9861-220eee389d47/.user_uploaded/media_1793119035587_1f844f7e.png')
w, h = img.size

# Let's crop the top left of the card
crop1 = img.crop((250, 70, 450, 200))
crop1.save('paper/card_corner_crop.png')
print("Saved card corner crop")
