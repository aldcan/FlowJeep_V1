import docx

doc = docx.Document('paper/manuscripts/Chapter 3_Revised.docx')
for i, p in enumerate(doc.paragraphs):
    if 'Figure 2' in p.text:
        print(f"Figure 2 caption at P{i}: {p.text}")
        for offset in [-2, -1, 1, 2]:
            idx = i + offset
            if 0 <= idx < len(doc.paragraphs):
                bs = doc.paragraphs[idx]._p.xpath('.//*[local-name()="blip"]')
                if bs:
                    for b in bs:
                        rId = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        rel = doc.part.rels[rId]
                        print(f"P{idx} image rel: {rId}, target: {rel.target_ref}, size: {len(rel.target_part.blob)} bytes")

doc_final = docx.Document('paper/manuscripts/Final Manuscript - 3101_updated.docx')
for i, p in enumerate(doc_final.paragraphs):
    if 'Figure 2' in p.text:
        print(f"Final MS Figure 2 caption at P{i}: {p.text}")
        for offset in [-2, -1, 1, 2]:
            idx = i + offset
            if 0 <= idx < len(doc_final.paragraphs):
                bs = doc_final.paragraphs[idx]._p.xpath('.//*[local-name()="blip"]')
                if bs:
                    for b in bs:
                        rId = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        rel = doc_final.part.rels[rId]
                        print(f"Final MS P{idx} image rel: {rId}, target: {rel.target_ref}, size: {len(rel.target_part.blob)} bytes")
