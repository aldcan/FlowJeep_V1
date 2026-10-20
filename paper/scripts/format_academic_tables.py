# -*- coding: utf-8 -*-
"""
format_academic_tables.py

Reformats all 11 tables in Chapter 3 of Final Manuscript - 3101.docx to adhere
to clean, plain, professional academic thesis standards:
1. Removes dark web UI fills (1F2937), restores clean white/plain academic styling.
2. Removes white font colors, setting clean Times New Roman black text across all cells.
3. Implements generous cell margins (padding: 140 dxa top/bottom, 180 dxa left/right)
   so text is never cramped or "exactly fitted with the border".
4. Sets standard academic borders:
   - 1.0 pt solid black top rule
   - 0.75 pt solid black header underline
   - 1.0 pt solid black bottom rule
   - Subtle 0.25 pt light horizontal row dividers for data tracking
   - Zero vertical cage lines and zero outer side borders.
5. Sets proportional column widths matching the exact 5.98 inch (8613 dxa) page width.
6. Sets row cantSplit and tblHeader for multi-page tables.
"""

import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
import shutil

DOC_PATH = 'Final Manuscript - 3101.docx'
doc = docx.Document(DOC_PATH)

PAGE_WIDTH_DXA = 8613  # 5.98 inches usable text width

# Target column widths per table (totaling 8613 dxa)
TABLE_WIDTHS = {
    0: [650, 900, 2550, 450, 750, 800, 2513],       # Table 1: BOM (7 cols)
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
    0: 8.5,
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

def clean_table(table_idx, table):
    # 1. Table Properties (Alignment and Width)
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        tp = tblPr[0]
        # Set alignment to center
        for jc in tp.xpath('w:jc'):
            tp.remove(jc)
        tp.append(parse_xml(r'<w:jc xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
        
        # Set table width to 8613 dxa
        for tw in tp.xpath('w:tblW'):
            tp.remove(tw)
        tp.append(parse_xml(f'<w:tblW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:w="{PAGE_WIDTH_DXA}" w:type="dxa"/>'))
        
        # Set clean academic borders
        for tb in tp.xpath('w:tblBorders'):
            tp.remove(tb)
        academic_borders = parse_xml(r'''
            <w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
                <w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>
                <w:left w:val="none"/>
                <w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>
                <w:right w:val="none"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E5E7EB"/>
                <w:insideV w:val="none"/>
            </w:tblBorders>
        ''')
        tp.append(academic_borders)
        
        # Set generous cell margins (padding) so text is NEVER fitted against borders
        for tm in tp.xpath('w:tblCellMar'):
            tp.remove(tm)
        academic_margins = parse_xml(r'''
            <w:tblCellMar xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
                <w:top w:w="140" w:type="dxa"/>
                <w:bottom w:w="140" w:type="dxa"/>
                <w:left w:w="180" w:type="dxa"/>
                <w:right w:w="180" w:type="dxa"/>
            </w:tblCellMar>
        ''')
        tp.append(academic_margins)

    col_widths = TABLE_WIDTHS.get(table_idx, None)
    base_fsize = FONT_SIZES.get(table_idx, 9.5)

    # Fix typo in Table 05 Col 1 header if present
    if table_idx == 5:
        if len(table.rows[0].cells) >= 2 and table.rows[0].cells[1].text.strip() == "Parameter":
            table.rows[0].cells[1].text = "Value"

    # Iterate rows
    for r_idx, row in enumerate(table.rows):
        trPr = row._element.xpath('w:trPr')
        if not trPr:
            trPr_elem = OxmlElement('w:trPr')
            row._element.insert(0, trPr_elem)
            trPr = [trPr_elem]
        
        # CantSplit so rows don't break awkwardly across pages
        if not trPr[0].xpath('w:cantSplit'):
            trPr[0].append(parse_xml(r'<w:cantSplit xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
            
        # tblHeader for row 0
        if r_idx == 0:
            if not trPr[0].xpath('w:tblHeader'):
                trPr[0].append(parse_xml(r'<w:tblHeader xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))

        # Detect if this is a section divider row (like in BOM: Section 1..., Subtotal..., TOTAL...)
        row_text = ' '.join(c.text.strip() for c in row.cells)
        is_header = (r_idx == 0)
        is_subtotal = any(k in row_text.lower() for k in ['subtotal', 'total prototype', 'purchasing budget'])
        is_section_header = any(row_text.startswith(k) for k in ['Section 1:', 'Section 2:', 'Section 3:'])
        is_special_row = is_subtotal or is_section_header

        # Iterate cells in row
        for c_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.xpath('w:tcPr')
            if not tcPr:
                tcPr_elem = OxmlElement('w:tcPr')
                cell._tc.insert(0, tcPr_elem)
                tcPr = [tcPr_elem]
            
            # Set explicit cell width
            if col_widths and c_idx < len(col_widths):
                w_val = col_widths[c_idx]
                for tcW in tcPr[0].xpath('w:tcW'):
                    tcPr[0].remove(tcW)
                tcPr[0].append(parse_xml(f'<w:tcW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:w="{w_val}" w:type="dxa"/>'))
                cell.width = w_val

            # Set cell vertical alignment to center for headers, top for body
            for va in tcPr[0].xpath('w:vAlign'):
                tcPr[0].remove(va)
            v_val = "center" if (is_header or is_special_row) else "top"
            tcPr[0].append(parse_xml(f'<w:vAlign xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="{v_val}"/>'))

            # Clear any dark/colored shading
            for shd in tcPr[0].xpath('w:shd'):
                tcPr[0].remove(shd)
            
            # Academic background fill:
            if is_header:
                # Clean white header with clean bottom border
                tcPr[0].append(parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="clear" w:color="auto" w:fill="FAFAFA"/>'))
                # Header cell bottom border: 0.75 pt solid black
                borders = tcPr[0].xpath('w:tcBorders')
                if borders:
                    tcPr[0].remove(borders[0])
                tcPr[0].append(parse_xml(r'''
                    <w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
                        <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>
                    </w:tcBorders>
                '''))
            elif is_section_header:
                # Very subtle light neutral tint for section grouping
                tcPr[0].append(parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="clear" w:color="auto" w:fill="F3F4F6"/>'))
            elif is_subtotal:
                tcPr[0].append(parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="clear" w:color="auto" w:fill="F9FAFB"/>'))
            else:
                tcPr[0].append(parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="clear" w:color="auto" w:fill="FFFFFF"/>'))

            # Format paragraphs and text runs inside cell
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                
                # Align text
                if is_header:
                    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif is_special_row:
                    if c_idx == 0:
                        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    else:
                        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT if any(c.isdigit() for c in cell.text) else WD_ALIGN_PARAGRAPH.LEFT
                else:
                    # Body cell alignment:
                    # Quantity / Cost / Rating / Threshold numbers look best centered or right aligned
                    txt_strip = cell.text.strip()
                    if len(txt_strip) <= 6 and (txt_strip.replace('.', '', 1).isdigit() or txt_strip in ['1', '2', '3', '4', '10', 'U1', 'U2', 'U4', 'C1', 'C2', 'C3', 'D1', 'D2', 'SW1', 'SW2']):
                        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    elif any(curr in txt_strip for curr in ['PHP', '%', 'ms', 'meters', 'minutes']) and len(txt_strip) < 15:
                        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    else:
                        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(base_fsize)
                    r.font.color.rgb = RGBColor(0, 0, 0)
                    if is_header or is_special_row:
                        r.font.bold = True

print(f"Cleaning and formatting all {len(doc.tables)} tables in Chapter 3...")
for idx, t in enumerate(doc.tables):
    clean_table(idx, t)
    print(f"  Table {idx:02d} successfully formatted with academic styling and generous margins.")

temp_save = 'paper/manuscripts/Final Manuscript - 3101_tables_cleaned.docx'
doc.save(temp_save)
print(f"Saved cleaned document to {temp_save}")

# Sync to all manuscript destinations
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
