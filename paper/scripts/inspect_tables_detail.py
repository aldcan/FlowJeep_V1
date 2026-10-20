import docx
from docx.oxml.ns import qn

doc = docx.Document('Final Manuscript - 3101.docx')

for idx, t in enumerate(doc.tables):
    col_widths = []
    for c in t.rows[0].cells:
        tcPr = c._tc.xpath('w:tcPr')
        w_elem = tcPr[0].xpath('w:tcW') if tcPr else []
        w_val = w_elem[0].get(qn('w:w')) if w_elem else str(c.width)
        col_widths.append(w_val)
    print(f"Table {idx:02d} ({len(t.rows)}r x {len(t.columns)}c): widths = {col_widths}")
