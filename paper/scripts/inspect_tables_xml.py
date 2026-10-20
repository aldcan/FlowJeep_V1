import docx, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('Final Manuscript - 3101.docx')

for idx, t in enumerate(doc.tables):
    parent = t._tbl.getparent()
    t_idx = parent.index(t._tbl)
    
    elem_before = parent[t_idx-1] if t_idx > 0 else None
    txt_before = docx.text.paragraph.Paragraph(elem_before, doc).text.strip() if (elem_before is not None and elem_before.tag.endswith('p')) else '<NOT_PARAGRAPH>'
    
    elem_after = parent[t_idx+1] if t_idx < len(parent)-1 else None
    txt_after = docx.text.paragraph.Paragraph(elem_after, doc).text.strip() if (elem_after is not None and elem_after.tag.endswith('p')) else '<NOT_PARAGRAPH>'
    
    print(f"=== Table {idx+1} (XML index {t_idx}) ===")
    print(f"   BEFORE: {repr(txt_before[:80])}")
    print(f"   AFTER:  {repr(txt_after[:80])}")
