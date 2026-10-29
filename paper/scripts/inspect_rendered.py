from PIL import Image

img = Image.open('paper/gantt_chart_71_percent.png')
print('Image size:', img.size)

# Let's inspect small crops to ensure visual perfection
# Top left title
crop_title = img.crop((50, 10, 450, 90))
crop_title.save('paper/inspect_title.png')

# Left labels and card
crop_card = img.crop((50, 70, 700, 350))
crop_card.save('paper/inspect_card.png')

# Defense week area
crop_defense = img.crop((500, 70, 850, 400))
crop_defense.save('paper/inspect_defense.png')

# Bottom weeks
crop_weeks = img.crop((350, 580, 1300, 680))
crop_weeks.save('paper/inspect_weeks.png')

print("Saved inspection crops.")
