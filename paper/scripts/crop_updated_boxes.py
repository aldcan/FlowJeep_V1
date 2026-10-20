from PIL import Image

im = Image.open('paper/scripts/extracted_images/updated_flowchart_1x.png')

crops = {
    'up_sprint1': (218, 88, 382, 134),
    'up_sprint3': (228, 199, 372, 245),
    'up_sprint6': (227, 365, 373, 412),
    'up_rq42_fusion': (662, 220, 777, 266)
}

for name, box in crops.items():
    cropped = im.crop(box)
    cropped.save(f'paper/scripts/crops/{name}.png')
    print(f'Saved paper/scripts/crops/{name}.png')
