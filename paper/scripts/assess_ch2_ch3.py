# -*- coding: utf-8 -*-
import docx, re, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('Final Manuscript - 3101.docx')

ch2_start, ch3_start, end_idx = -1, -1, -1
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip().upper()
    if txt in ['CHAPTER 2', 'CHAPTER II']:
        ch2_start = i
    elif txt in ['CHAPTER 3', 'CHAPTER III'] and i > 300:
        ch3_start = i
    elif txt in ['REFERENCES'] and i > 400:
        end_idx = i
        break

print(f"Chapter 2 range: P{ch2_start} to P{ch3_start}")
print(f"Chapter 3 range: P{ch3_start} to P{end_idx}")

ch2_paras = doc.paragraphs[ch2_start:ch3_start]
ch3_paras = doc.paragraphs[ch3_start:end_idx]

ch2_words = sum(len(p.text.split()) for p in ch2_paras)
ch3_words = sum(len(p.text.split()) for p in ch3_paras)

print(f"Chapter 2: {len(ch2_paras)} paragraphs, ~{ch2_words} words")
print(f"Chapter 3: {len(ch3_paras)} paragraphs, ~{ch3_words} words")

# Check legacy keywords
banned = ['blynk', 'flutter', 'sim7600', 'arducam', 'esp32-s3']
for w in banned:
    c2 = sum(1 for p in ch2_paras if w in p.text.lower())
    c3 = sum(1 for p in ch3_paras if w in p.text.lower())
    print(f"Check '{w}': Ch2={c2}, Ch3={c3}")

# Check key architecture components
components = [
    'Air780E', 'LTE Cat-1', 'OV3660', 'OV2640', 'YOLOv8n', 'Random Forest',
    'OpenWeatherMap', 'E18-D80NK', 'NEO-6M', 'XL4015', '1.5KE27CA', '1N5408',
    'Capacitor', 'React 19', 'Tailwind', 'RBush', 'R-Tree', 'MQTT', 'Firebase',
    'MAVANODA', 'Malinta', 'Novaliches', 'Shapiro-Wilk', 'ANOVA', 'Friedman',
    'Wilcoxon', 'Cost-Benefit Analysis', 'payback'
]

print("\n=== ARCHITECTURAL & METHODOLOGICAL KEYWORD AUDIT ===")
for c in components:
    c2 = sum(1 for p in ch2_paras if c.lower() in p.text.lower())
    c3 = sum(1 for p in ch3_paras if c.lower() in p.text.lower())
    print(f"'{c}': Ch2={c2}, Ch3={c3}")
