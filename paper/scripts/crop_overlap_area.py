from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png')
# Bottom area where rows 12 to 16 are
# x from 1000 to 1800, y from 650 to 950
crop_overlap = img.crop((1000, 650, 1800, 950))
crop_overlap.save('paper/crop_overlap_debug.png')
print("Saved crop_overlap_debug.png")
