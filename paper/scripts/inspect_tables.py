import docx
from docx.oxml.ns import qn

doc = docx.Document('Final Manuscript - 3101.docx')

for idx, t in enumerate(doc.tables):
    tblBorders = t._element.xpath('.//w:tblBorders')
    b_info = 'None'
    if tblBorders:
        b_info = ' '.join([f"{c.tag.split('}')[-1]}:{c.get(qn('w:val'))}" for c in tblBorders[0]])
        
    tblCellMar = t._element.xpath('.//w:tblCellMar')
    m_info = 'Default'
    if tblCellMar:
        m_info = ' '.join([f"{c.tag.split('}')[-1]}:{c.get(qn('w:w'))}" for c in tblCellMar[0]])
        
    first_cell_shd = t.rows[0].cells[0]._tc.xpath('.//w:shd')
    shd_val = first_cell_shd[0].get(qn('w:fill')) if first_cell_shd else 'None'
    
    p = t.rows[0].cells[0].paragraphs[0]
    font_name = p.runs[0].font.name if p.runs and p.runs[0].font else 'Default'
    font_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font and p.runs[0].font.size else 'Default'
    
    # Check alignment and width
    tblPr = t._element.xpath('w:tblPr')
    alignment = tblPr[0].xpath('w:jc')[0].get(qn('w:val')) if tblPr and tblPr[0].xpath('w:jc') else 'None'
    tblW = tblPr[0].xpath('w:tblW')[0].get(qn('w:w')) if tblPr and tblPr[0].xpath('w:tblW') else 'None'
    
    print(f"Table {idx:02d}: {len(t.rows)}r x {len(t.columns)}c | jc={alignment} | w={tblW} | borders=[{b_info}] | margins=[{m_info}] | shd={shd_val} | font={font_name} {font_size}pt")
