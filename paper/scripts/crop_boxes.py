from PIL import Image
import os

im = Image.open('paper/scripts/extracted_images/final_ms_image3.png')

crops = {
    'sprint1': (218, 88, 382, 134),
    'sprint2': (239, 144, 361, 190),
    'sprint3': (228, 199, 372, 245),
    'sprint4': (225, 255, 375, 301),
    'sprint5': (221, 310, 379, 356),
    'sprint6': (227, 365, 373, 412),
    'rq42_fusion': (662, 220, 777, 266)
}

os.makedirs('paper/scripts/crops', exist_ok=True)
for name, box in crops.items():
    cropped = im.crop(box)
    cropped.save(f'paper/scripts/crops/{name}.png')
    print(f'Saved paper/scripts/crops/{name}.png, size={cropped.size}')
