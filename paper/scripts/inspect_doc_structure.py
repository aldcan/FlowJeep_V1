import docx, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('paper/manuscripts/Final Manuscript - 3101.docx')

tbl_idx = 0
for i, child in enumerate(doc._body._element):
    tag = child.tag.split('}')[-1]
    if tag == 'tbl':
        # Find preceding paragraph text
        prev_text = ""
        for prev in reversed(doc._body._element[:i]):
            if prev.tag.split('}')[-1] == 'p' and prev.text:
                prev_text = prev.text.strip()[:70]
                break
        print(f"Table {tbl_idx} (element {i}): Preceded by: '{prev_text}'")
        tbl_idx += 1
