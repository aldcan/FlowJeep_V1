import docx
from docx.oxml.ns import qn

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101_backup.docx')
print('Tables in backup:', len(doc.tables))

for i, t in enumerate(doc.tables):
    tblBorders = t._element.xpath('.//w:tblBorders')
    b_info = 'None'
    if tblBorders:
        b_info = ' '.join([f"{c.tag.split('}')[-1]}:{c.attrib}" for c in tblBorders[0]])
    tblCellMar = t._element.xpath('.//w:tblCellMar')
    m_info = 'Default'
    if tblCellMar:
        m_info = ' '.join([f"{c.tag.split('}')[-1]}:{c.attrib}" for c in tblCellMar[0]])
    first_shd = t.rows[0].cells[0]._tc.xpath('.//w:shd')
    shd_info = first_shd[0].attrib if first_shd else 'None'
    p = t.rows[0].cells[0].paragraphs[0]
    p_style = p.style.name if p.style else 'None'
    p_font = p.runs[0].font.name if p.runs and p.runs[0].font else 'None'
    p_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font and p.runs[0].font.size else 'None'
    headers = [c.text.strip().replace('\n', ' ') for c in t.rows[0].cells]
    print(f'=== Backup Table {i} ({len(t.rows)}r x {len(t.columns)}c) ===')
    print('  Headers:', ' | '.join(headers[:5]))
    print('  Borders:', b_info)
    print('  Margins:', m_info)
    print('  Shading:', shd_info)
    print('  Font:', p_style, p_font, p_size)
    print('  Table style:', t.style.name if t.style else 'None')
