import docx, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101.docx')

for i in range(370, 591):
    p = doc.paragraphs[i]
    has_drawing = 'w:drawing' in p._p.xml
    if has_drawing or p.text.startswith('Figure'):
        print(f'p[{i}]: drawing={has_drawing} | text="{p.text[:60]}"')
