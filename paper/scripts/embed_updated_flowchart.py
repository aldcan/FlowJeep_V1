import docx
import os

doc_path = 'paper/manuscripts/Final Manuscript - 3101_updated.docx'
img_path = 'paper/scripts/extracted_images/final_updated_flowchart.png'

doc = docx.Document(doc_path)
p387 = doc.paragraphs[387]
blips = p387._p.xpath('.//*[local-name()="blip"]')
print('Found blips in p387:', len(blips))

for b in blips:
    rId = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
    rel = doc.part.rels[rId]
    print('Updating image for rId:', rId, 'target:', rel.target_ref)
    with open(img_path, 'rb') as f:
        new_bytes = f.read()
    rel.target_part._blob = new_bytes
    print('Replaced image part blob with new image bytes (size:', len(new_bytes), 'bytes)')

temp_save_path = 'paper/manuscripts/Final Manuscript - 3101_flowchart_updated.docx'
doc.save(temp_save_path)
print('Successfully saved updated manuscript to', temp_save_path)

import shutil

# Try to overwrite updated docx
try:
    shutil.copy2(temp_save_path, doc_path)
    print(f'Successfully copied to {doc_path}')
except Exception as e:
    print(f'Could not copy to {doc_path} (likely locked by Word): {e}')

# Try to overwrite original docx
orig_path = 'Final Manuscript - 3101.docx'
try:
    shutil.copy2(temp_save_path, orig_path)
    print(f'Successfully copied to {orig_path}')
except Exception as e:
    print(f'Could not copy to {orig_path} (likely locked by Word): {e}')
