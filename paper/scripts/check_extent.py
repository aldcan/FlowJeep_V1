import docx

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101_updated.docx')
p387 = doc.paragraphs[387]

# Find extent
extents = p387._p.xpath('.//*[local-name()="extent"]')
for ext in extents:
    cx = int(ext.get('cx', 0))
    cy = int(ext.get('cy', 0))
    # 1 inch = 914400 EMUs
    print(f"Drawing extent: cx={cx} EMUs ({cx/914400:.2f} inches), cy={cy} EMUs ({cy/914400:.2f} inches)")
