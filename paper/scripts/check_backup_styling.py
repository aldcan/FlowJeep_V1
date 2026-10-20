import docx

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101_backup.docx')
for i, t in enumerate(doc.tables):
    tblBorders = t._element.xpath('.//w:tblBorders')
    b_info = 'None'
    if tblBorders:
        b_info = ' '.join([f"{c.tag.split('}')[-1]}:{c.get(docx.oxml.ns.qn('w:val'))}" for c in tblBorders[0]])
    first_shd = t.rows[0].cells[0]._tc.xpath('.//w:shd')
    shd_info = first_shd[0].get(docx.oxml.ns.qn('w:fill')) if first_shd else 'None'
    p = t.rows[0].cells[0].paragraphs[0]
    p_style = p.style.name if p.style else 'None'
    p_font = p.runs[0].font.name if p.runs and p.runs[0].font else 'None'
    p_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font and p.runs[0].font.size else 'None'
    print(f"Backup Table {i}: style={t.style.name if t.style else 'None'} | borders=[{b_info}] | shd={shd_info} | font={p_style}/{p_font}/{p_size}")
