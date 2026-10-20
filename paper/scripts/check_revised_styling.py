import docx

doc = docx.Document('paper/manuscripts/Chapter 3_Revised.docx')
for i, t in enumerate(doc.tables):
    first_shd = t.rows[0].cells[0]._tc.xpath('.//w:shd')
    shd_info = first_shd[0].attrib if first_shd else 'None'
    p = t.rows[0].cells[0].paragraphs[0]
    p_style = p.style.name if p.style else 'None'
    p_font = p.runs[0].font.name if p.runs and p.runs[0].font else 'None'
    p_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font and p.runs[0].font.size else 'None'
    print(f"Table {i} style={t.style.name if t.style else 'None'}, shd={shd_info}, font={p_style}/{p_font}/{p_size}")
