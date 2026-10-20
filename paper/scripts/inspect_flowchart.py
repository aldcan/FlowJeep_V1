import docx
import os

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101_updated.docx')
p387 = doc.paragraphs[387]
blips = p387._p.xpath('.//*[local-name()="blip"]')
for b in blips:
    rId = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
    rel = doc.part.rels[rId]
    print('P387 image rel:', rId, rel.target_ref)
    
    # Save image to disk so we can inspect it
    img_part = rel.target_part
    os.makedirs('paper/scripts/extracted_images', exist_ok=True)
    out_path = os.path.join('paper/scripts/extracted_images', os.path.basename(rel.target_ref))
    with open(out_path, 'wb') as f:
        f.write(img_part.blob)
    print(f'Extracted image saved to: {out_path}, size: {len(img_part.blob)} bytes')

# Also check Figure 3 image
for i, p in enumerate(doc.paragraphs):
    if "Figure 3" in p.text:
        print(f"Figure 3 caption at P{i}: {p.text}")
        # check preceding or following paragraph for drawings
        for offset in [-2, -1, 1, 2]:
            idx = i + offset
            if 0 <= idx < len(doc.paragraphs):
                bs = doc.paragraphs[idx]._p.xpath('.//*[local-name()="blip"]')
                if bs:
                    for b in bs:
                        rId = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        rel = doc.part.rels[rId]
                        print(f"P{idx} image rel near Fig 3: {rId}, target: {rel.target_ref}")
                        out_path = os.path.join('paper/scripts/extracted_images', os.path.basename(rel.target_ref))
                        with open(out_path, 'wb') as f:
                            f.write(rel.target_part.blob)
                        print(f"Extracted Fig 3 image to: {out_path}")
