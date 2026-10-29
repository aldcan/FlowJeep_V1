from PIL import Image

img = Image.open('paper/flowjeep_gantt_chart_71_percent.png')

# Let's save a reduced thumbnail and check where elements are
thumb = img.resize((960, 540))
thumb.save('paper/thumb_flowjeep_gantt.png')

# Let's crop the left area x: 0..600, y: 150..600
crop_left = img.crop((0, 150, 600, 600))
crop_left.save('paper/crop_left_test.png')

# Let's crop the center card x: 500..1200, y: 120..600
crop_center = img.crop((500, 120, 1200, 600))
crop_center.save('paper/crop_center_test.png')

print("Saved test crops")
