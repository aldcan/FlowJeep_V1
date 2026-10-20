# -*- coding: utf-8 -*-
"""
reformat_table1_and_sync_grid.py

1. In Table 1 (BOM / Hardware Components):
   Removes the '# / Ref' and 'Category' columns.
   The resulting 5 columns are:
   - Description / Technical Specifications
   - Qty
   - Unit (PHP)
   - Alloc. (PHP)
   - Application in FlowJeep Architecture
2. Follows the exact format of the entire file (Table Grid):
   - Standard single line grid borders (top, left, bottom, right, insideH, insideV all single line, sz=4, color=auto).
   - Plain white background (no dark or colored shading, shd=None).
   - Generous cell margins (padding: 100 dxa top/bottom, 140 dxa left/right) so text never touches or fits tightly against borders.
   - Times New Roman font (bold headers, regular data).
   - Centered table alignment (w:jc w:val="center").
"""

import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
import shutil

DOC_PATH = 'Final Manuscript - 3101.docx'
doc = docx.Document(DOC_PATH)

PAGE_WIDTH_DXA = 8613  # 5.98 inches usable text width

# Step 1: Extract Table 1 data and replace it with a 5-column table
old_t0 = doc.tables[0]
t0_rows_data = []

for r_idx, row in enumerate(old_t0.rows):
    if r_idx == 0:
        # Header row
        t0_rows_data.append(('header', [
            "Description / Technical Specifications",
            "Qty",
            "Unit (PHP)",
            "Alloc. (PHP)",
            "Application in FlowJeep Architecture"
        ]))
    else:
        row_text = ' '.join(c.text.strip() for c in row.cells)
        if any(row_text.startswith(k) for k in ['Section 1:', 'Section 2:', 'Section 3:']):
            # Section header row
            sec_title = row.cells[2].text.strip()
            if not sec_title:
                sec_title = [c.text.strip() for c in row.cells if c.text.strip()][0]
            t0_rows_data.append(('section', sec_title))
        elif any(k in row_text.lower() for k in ['subtotal']):
            # Subtotal row
            sub_title = row.cells[2].text.strip() if 'subtotal' in row.cells[2].text.lower() else "Subtotal:"
            alloc_val = row.cells[5].text.strip()
            pack_val = row.cells[6].text.strip()
            t0_rows_data.append(('subtotal', [sub_title, "", "", alloc_val, pack_val]))
        elif 'total prototype' in row_text.lower() or 'total allocated' in row_text.lower():
            # Total row
            tot_title = "TOTAL PROTOTYPE ALLOCATED HARDWARE COST (PHP):"
            alloc_val = row.cells[5].text.strip()
            budget_val = row.cells[6].text.strip()
            t0_rows_data.append(('total', [tot_title, "", "", alloc_val, budget_val]))
        else:
            # Data row: cells 2, 3, 4, 5, 6
            c_desc = row.cells[2].text.strip()
            c_qty = row.cells[3].text.strip()
            c_unit = row.cells[4].text.strip()
            c_alloc = row.cells[5].text.strip()
            c_app = row.cells[6].text.strip()
            t0_rows_data.append(('data', [c_desc, c_qty, c_unit, c_alloc, c_app]))

print(f"Extracted {len(t0_rows_data)} rows for Table 1 (BOM).")

# Create new 5-column table right after old_t0 in XML
new_t0_elem = parse_xml(f'''
    <w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
        <w:tblPr>
            <w:tblStyle w:val="TableGrid"/>
            <w:tblW w:w="{PAGE_WIDTH_DXA}" w:type="dxa"/>
            <w:jc w:val="center"/>
            <w:tblBorders>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:left w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:insideV w:val="single" w:sz="4" w:space="0" w:color="auto"/>
            </w:tblBorders>
            <w:tblCellMar>
                <w:top w:w="100" w:type="dxa"/>
                <w:bottom w:w="100" w:type="dxa"/>
                <w:left w:w="140" w:type="dxa"/>
                <w:right w:w="140" w:type="dxa"/>
            </w:tblCellMar>
        </w:tblPr>
        <w:tblGrid>
            <w:gridCol w:w="3400"/>
            <w:gridCol w:w="550"/>
            <w:gridCol w:w="850"/>
            <w:gridCol w:w="950"/>
            <w:gridCol w:w="2863"/>
        </w:tblGrid>
    </w:tbl>
''')

# Insert new table element before old table element, then remove old table element
old_t0._element.addprevious(new_t0_elem)
old_t0._element.getparent().remove(old_t0._element)

# Now wrap new_t0_elem in python-docx Table
new_table = docx.table.Table(new_t0_elem, doc)
col_widths_t0 = [3400, 550, 850, 950, 2863]

for r_type, r_data in t0_rows_data:
    row = new_table.add_row()
    # cantSplit
    trPr = row._element.xpath('w:trPr')
    if not trPr:
        trPr = [OxmlElement('w:trPr')]
        row._element.insert(0, trPr[0])
    trPr[0].append(parse_xml(r'<w:cantSplit xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))

    if r_type == 'header':
        trPr[0].append(parse_xml(r'<w:tblHeader xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
        for i, val in enumerate(r_data):
            cell = row.cells[i]
            cell.text = val
            p = cell.paragraphs[0]
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 0, 0)
    elif r_type == 'section':
        # Section header spans all 5 cells
        # Merge cell 0 to cell 4
        a = row.cells[0]
        b = row.cells[4]
        a.merge(b)
        a.text = r_data
        p = a.paragraphs[0]
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(8.5)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)
    elif r_type in ['subtotal', 'total']:
        for i, val in enumerate(r_data):
            cell = row.cells[i]
            cell.text = val
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            if i in [1, 2, 3]:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 0, 0)
    else:
        # Data row
        for i, val in enumerate(r_data):
            cell = row.cells[i]
            cell.text = val
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            if i == 1:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif i in [2, 3]:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.5)
                run.font.color.rgb = RGBColor(0, 0, 0)

# Apply column widths to new Table 1
for row in new_table.rows:
    for i, cell in enumerate(row.cells):
        if i < len(col_widths_t0):
            tcPr = cell._tc.xpath('w:tcPr')
            if not tcPr:
                tcPr = [OxmlElement('w:tcPr')]
                cell._tc.insert(0, tcPr[0])
            for tcW in tcPr[0].xpath('w:tcW'):
                tcPr[0].remove(tcW)
            tcPr[0].append(parse_xml(f'<w:tcW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:w="{col_widths_t0[i]}" w:type="dxa"/>'))
            cell.width = col_widths_t0[i]

print("Successfully replaced Table 1 with clean 5-column Table Grid BOM.")

# Step 2: Ensure ALL other tables in Chapter 3 follow the exact Table Grid format of the entire file
TABLE_WIDTHS = {
    1: [1300, 1600, 1900, 2100, 1713],              # Table 1.1: Failure Matrix (5 cols)
    2: [2000, 1800, 4813],                          # Table 2: Software Components (3 cols)
    3: [1800, 1600, 5213],                          # Table 3: Likert Scale (3 cols)
    4: [1600, 2000, 2000, 3013],                    # Table 4: Hypothesis Summary (4 cols)
    5: [2200, 1800, 4613],                          # Table 5: H1 t-test params (3 cols)
    6: [2200, 1800, 4613],                          # Table 6: H5 t-test params (3 cols)
    7: [1600, 1700, 1700, 1600, 2013],              # Table 7: H2 & H3 Test Selection (5 cols)
    8: [2200, 2200, 4213],                          # Table 7.1: H4 Benchmarks (3 cols)
    9: [2000, 2000, 2000, 2613],                    # Table 8: Demand Marker Thresholds (4 cols)
    10: [1300, 1600, 1000, 900, 1100, 2713]         # Table 9: CBA (6 cols)
}

FONT_SIZES = {
    1: 9.0,
    2: 9.5,
    3: 9.5,
    4: 9.5,
    5: 9.5,
    6: 9.5,
    7: 9.0,
    8: 9.5,
    9: 9.5,
    10: 8.5
}

for t_idx in range(1, len(doc.tables)):
    table = doc.tables[t_idx]
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        tp = tblPr[0]
        # Set alignment to center
        for jc in tp.xpath('w:jc'):
            tp.remove(jc)
        tp.append(parse_xml(r'<w:jc xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
        
        # Set table width
        for tw in tp.xpath('w:tblW'):
            tp.remove(tw)
        tp.append(parse_xml(f'<w:tblW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:w="{PAGE_WIDTH_DXA}" w:type="dxa"/>'))
        
        # Follow the format of the entire file: standard Table Grid borders
        for tb in tp.xpath('w:tblBorders'):
            tp.remove(tb)
        file_grid_borders = parse_xml(r'''
            <w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
                <w:top w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:left w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="auto"/>
                <w:insideV w:val="single" w:sz="4" w:space="0" w:color="auto"/>
            </w:tblBorders>
        ''')
        tp.append(file_grid_borders)
        
        # Set generous cell margins so text is not fitted against borders
        for tm in tp.xpath('w:tblCellMar'):
            tp.remove(tm)
        academic_margins = parse_xml(r'''
            <w:tblCellMar xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
                <w:top w:w="100" w:type="dxa"/>
                <w:bottom w:w="100" w:type="dxa"/>
                <w:left w:w="140" w:type="dxa"/>
                <w:right w:w="140" w:type="dxa"/>
            </w:tblCellMar>
        ''')
        tp.append(academic_margins)

    col_widths = TABLE_WIDTHS.get(t_idx, None)
    base_fsize = FONT_SIZES.get(t_idx, 9.5)

    for r_idx, row in enumerate(table.rows):
        trPr = row._element.xpath('w:trPr')
        if not trPr:
            trPr = [OxmlElement('w:trPr')]
            row._element.insert(0, trPr[0])
        if not trPr[0].xpath('w:cantSplit'):
            trPr[0].append(parse_xml(r'<w:cantSplit xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
        if r_idx == 0:
            if not trPr[0].xpath('w:tblHeader'):
                trPr[0].append(parse_xml(r'<w:tblHeader xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))

        is_header = (r_idx == 0)

        for c_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.xpath('w:tcPr')
            if not tcPr:
                tcPr = [OxmlElement('w:tcPr')]
                cell._tc.insert(0, tcPr[0])
            
            if col_widths and c_idx < len(col_widths):
                w_val = col_widths[c_idx]
                for tcW in tcPr[0].xpath('w:tcW'):
                    tcPr[0].remove(tcW)
                tcPr[0].append(parse_xml(f'<w:tcW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:w="{w_val}" w:type="dxa"/>'))
                cell.width = w_val

            # Remove any background shading - follow file format (plain white)
            for shd in tcPr[0].xpath('w:shd'):
                tcPr[0].remove(shd)

            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                if is_header:
                    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(base_fsize)
                    run.font.color.rgb = RGBColor(0, 0, 0)
                    if is_header:
                        run.font.bold = True

print(f"Applied document Table Grid format across all {len(doc.tables)} tables.")

temp_save = 'paper/manuscripts/Final Manuscript - 3101_5col_grid.docx'
doc.save(temp_save)
print(f"Saved document to {temp_save}")

# Sync to main destinations
targets = [
    DOC_PATH,
    'paper/manuscripts/Final Manuscript - 3101.docx',
    'paper/manuscripts/Final Manuscript - 3101_updated.docx'
]

for tgt in targets:
    try:
        shutil.copy2(temp_save, tgt)
        print(f"Successfully synchronized -> {tgt}")
    except Exception as e:
        print(f"Note: Could not copy to {tgt}: {e}")
