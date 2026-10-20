from PIL import Image, ImageFont, ImageDraw
import numpy as np

# Load sprint 2
im_s2 = Image.open('paper/scripts/crops/sprint2.png').convert('RGB')
print("Sprint 2 size:", im_s2.size)

# Let's inspect available system fonts on Windows
import matplotlib.font_manager as fm
fonts = [f.name for f in fm.fontManager.ttflist]
for candidate in ['Arial', 'Calibri', 'DejaVu Sans', 'Liberation Sans', 'Tahoma']:
    matches = [f.fname for f in fm.fontManager.ttflist if candidate.lower() in f.name.lower()]
    print(f"Font {candidate}: found {len(matches)} files: {matches[:1]}")
