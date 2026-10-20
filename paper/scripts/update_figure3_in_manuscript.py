# -*- coding: utf-8 -*-
"""
Update Figure 3 in Final Manuscript - 3101.docx:
1. Replaces image4.png (Figure 3 Block Diagram) with the updated
   hardware block diagram that explicitly includes the Power Source:
   - Power Source (12V DC Vehicle Battery)
   - XL4015 Buck Converter (12V to 5V Regulator)
   - u-blox NEO-6M GPS Module
   - Dual E18-D80NK IR Sensors
   - OmniVision OV3660 Camera Module
   - ESP32-CAM Microcontroller
   - Luat Air780E 4G LTE Module & 4G Antenna
2. Updates drawing extents (cx, cy) to preserve true 100% aspect ratio without distortion.
3. Fixes minor caption typo at P484 ("Figure 4.. Slovin's Formula" -> "Figure 4. Slovin's Formula").
4. Synchronizes to root and paper/manuscripts/.
"""

import os
import shutil
import zipfile
import re
from PIL import Image

def main():
    root_docx = 'Final Manuscript - 3101.docx'
    mirror_docx = os.path.join('paper', 'manuscripts', 'Final Manuscript - 3101.docx')
    new_img_path = os.path.join('paper', 'figures', 'flowjeep_simple_hardware_block_diagram.png')
    
    if not os.path.exists(root_docx):
        raise FileNotFoundError(f"Manuscript not found at {root_docx}")
    if not os.path.exists(new_img_path):
        raise FileNotFoundError(f"New image not found at {new_img_path}")
        
    # Calculate exact aspect ratio and EMUs
    im = Image.open(new_img_path)
    w_px, h_px = im.size
    aspect = h_px / w_px
    
    # Target width in inches: 5.75 inches (fits standard 6.0" text margin)
    target_w_in = 5.75
    target_h_in = target_w_in * aspect
    new_cx = int(target_w_in * 914400)
    new_cy = int(target_h_in * 914400)
    
    print(f"New Image Dimensions: {w_px}x{h_px} (Aspect: {aspect:.4f})")
    print(f"Target Display: {target_w_in:.2f}\" x {target_h_in:.2f}\" -> cx={new_cx}, cy={new_cy}")
    
    with open(new_img_path, 'rb') as f:
        new_img_bytes = f.read()

    # Read existing docx zip
    temp_zip = 'temp_update_fig3.zip'
    with zipfile.ZipFile(root_docx, 'r') as zin, zipfile.ZipFile(temp_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            
            # Replace image4.png
            if item.filename == 'word/media/image4.png':
                print(f"Replacing {item.filename} with new image ({len(new_img_bytes)} bytes)...")
                data = new_img_bytes
            
            # Update extents in document.xml around rId16 and fix Slovin caption typo
            elif item.filename == 'word/document.xml':
                xml_str = data.decode('utf-8')
                
                # Fix double dot in Slovin caption
                if 'Figure 4.. Slovin' in xml_str:
                    xml_str = xml_str.replace('Figure 4.. Slovin', 'Figure 4. Slovin')
                    print("Fixed caption typo: 'Figure 4.. Slovin' -> 'Figure 4. Slovin'")
                
                # Find drawing element with rId16 and update cx/cy
                # Pattern: <wp:extent cx="..." cy="..."/> and <a:ext cx="..." cy="..."/> inside the same drawing
                def update_drawing_extent(match):
                    drawing_xml = match.group(0)
                    if 'r:embed="rId16"' in drawing_xml:
                        print("Found rId16 drawing block! Updating cx and cy...")
                        # Replace wp:extent cx and cy
                        drawing_xml = re.sub(r'<wp:extent\s+cx="\d+"\s+cy="\d+"', f'<wp:extent cx="{new_cx}" cy="{new_cy}"', drawing_xml)
                        # Replace a:ext cx and cy
                        drawing_xml = re.sub(r'<a:ext\s+cx="\d+"\s+cy="\d+"', f'<a:ext cx="{new_cx}" cy="{new_cy}"', drawing_xml)
                    return drawing_xml

                # Match each <w:drawing>...</w:drawing> block
                xml_str = re.sub(r'<w:drawing>.*?</w:drawing>', update_drawing_extent, xml_str, flags=re.DOTALL)
                data = xml_str.encode('utf-8')

            zout.writestr(item, data)

    # Overwrite root docx
    shutil.move(temp_zip, root_docx)
    print(f"Successfully updated root manuscript: {root_docx}")
    
    # Overwrite mirror docx
    shutil.copy2(root_docx, mirror_docx)
    print(f"Successfully synchronized mirror: {mirror_docx}")

if __name__ == '__main__':
    main()
