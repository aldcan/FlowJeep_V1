import cv2
import numpy as np

# Load schematic image
img = cv2.imread(r'C:/Users/Ranzel Cerezo/.gemini/antigravity/brain/92c6035b-375b-4e10-ba56-20af73ee6192/.user_uploaded/media_1792475170341_769de157.png')
h, w, _ = img.shape
print(f"Image shape: {w}x{h}")

# Check pytesseract
try:
    import pytesseract
    ocr_res = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    print("OCR Results:")
    for i in range(len(ocr_res['text'])):
        txt = ocr_res['text'][i].strip()
        if txt:
            print(f"  '{txt}': left={ocr_res['left'][i]}, top={ocr_res['top'][i]}, w={ocr_res['width'][i]}, h={ocr_res['height'][i]}")
except Exception as e:
    print("pytesseract error:", e)
