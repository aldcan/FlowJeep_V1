# -*- coding: utf-8 -*-
"""
Standardize and sequentialize table captions and in-text references in Chapter 3
of Final Manuscript - 3101.docx:
- Table 1: Bill of Materials (BOM) for the FlowJeep On-Board Vehicle Unit
- Table 2: Dual-Stage Sensor Fusion Failure Mitigation Matrix
- Table 3: Software, Cloud, Machine Learning, and Analytics Components
- Table 4: Five-Point Likert Scale and Verbal Interpretation Rubric
- Table 5: Master Summary of Hypothesis Thresholds and Statistical Benchmarks
- Table 6: One-Sample t-Test Parameters for Hypothesis 1 (ISO/IEC 25010 Quality)
- Table 7: One-Sample t-Test Parameters for Hypothesis 5 (TAM Perceived Usefulness and Ease of Use)
- Table 8: Normality Testing and Non-Parametric Fallback Procedures for Hypotheses 2 and 3
- Table 9: Statistical Procedures and Benchmarks for Passenger Counting Accuracy (Hypothesis 4)
- Table 10: Performance Thresholds for the Commuter Demand Marker Feature (RQ 4.5)
- Table 11: Cost-Benefit Analysis (CBA) for FlowJeep On-Board Deployment (Per Vehicle)
"""

import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import re, shutil, os

def run():
    doc_path = 'Final Manuscript - 3101.docx'
    doc = docx.Document(doc_path)
    
    # 1. Capture Chapter 1 text for verification
    ch1_paras = []
    ch2_start = -1
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if txt.upper() == 'CHAPTER 2' or txt.upper() == 'CHAPTER II':
            ch2_start = i
            break
        ch1_paras.append(txt)
    
    # Locate Chapter 3
    ch3_start = -1
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if txt.upper() == 'CHAPTER 3' or txt.upper() == 'CHAPTER III':
            if i > 300:
                ch3_start = i
                break
                
    print(f"Chapter 3 starts at paragraph {ch3_start}")

    # 11 Standardized Table Captions
    table_captions = [
        "Table 1. Bill of Materials (BOM) for the FlowJeep On-Board Vehicle Unit",
        "Table 2. Dual-Stage Sensor Fusion Failure Mitigation Matrix",
        "Table 3. Software, Cloud, Machine Learning, and Analytics Components of the FlowJeep System",
        "Table 4. Five-Point Likert Scale and Verbal Interpretation Rubric",
        "Table 5. Master Summary of Hypothesis Thresholds and Statistical Benchmarks",
        "Table 6. One-Sample t-Test Parameters for Hypothesis 1 (ISO/IEC 25010 Quality)",
        "Table 7. One-Sample t-Test Parameters for Hypothesis 5 (TAM Perceived Usefulness and Ease of Use)",
        "Table 8. Normality Testing and Non-Parametric Fallback Procedures for Hypotheses 2 and 3",
        "Table 9. Statistical Procedures and Benchmarks for Passenger Counting Accuracy (Hypothesis 4)",
        "Table 10. Performance Thresholds for the Commuter Demand Marker Feature (RQ 4.5)",
        "Table 11. Cost-Benefit Analysis (CBA) for FlowJeep On-Board Deployment (Per Vehicle)"
    ]

    # Process all 11 tables in Chapter 3
    for idx, t in enumerate(doc.tables):
        parent = t._tbl.getparent()
        t_idx = parent.index(t._tbl)
        
        # Check element immediately after table; if it's a misplaced caption, remove it
        if t_idx < len(parent) - 1:
            elem_after = parent[t_idx + 1]
            if elem_after.tag.endswith('p'):
                p_after = docx.text.paragraph.Paragraph(elem_after, doc)
                txt_a = p_after.text.strip()
                if any(txt_a.startswith(prefix) for prefix in [
                    "Table 1:", "Table 1.", "Table 1.1", "Table 2:", "Table 2.",
                    "Table 3.", "Table 3:", "Table 4.", "Table 4:", "Table 5.", "Table 5:",
                    "Table 6.", "Table 6:", "Table 7.", "Table 7:", "Table 7.1", "Table 8.", "Table 8:",
                    "Table 9:", "Table 9.", "Table 10.", "Table 11."
                ]):
                    print(f"Removing misplaced post-table caption for Table {idx+1}: {txt_a[:60]}")
                    parent.remove(elem_after)

        # Check element immediately before table; if it's an existing caption or empty paragraph, update it
        # Otherwise, insert a new paragraph before the table
        t_idx = parent.index(t._tbl)  # re-compute index after removal
        elem_before = parent[t_idx - 1] if t_idx > 0 else None
        
        caption_text = table_captions[idx]
        
        if elem_before is not None and elem_before.tag.endswith('p'):
            p_before = docx.text.paragraph.Paragraph(elem_before, doc)
            txt_b = p_before.text.strip()
            # If it's an existing caption or blank line, replace its text
            if not txt_b or any(txt_b.startswith(prefix) for prefix in [
                "Table 1:", "Table 1.", "Table 1.1", "Table 2:", "Table 2.",
                "Table 3.", "Table 3:", "Table 4.", "Table 4:", "Table 5.", "Table 5:",
                "Table 6.", "Table 6:", "Table 7.", "Table 7:", "Table 7.1", "Table 8.", "Table 8:",
                "Table 9:", "Table 9.", "Table 10.", "Table 11.",
                "Summary of All Hypothesis Thresholds and Benchmarks"
            ]):
                p_before.text = caption_text
                p_before.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_before.paragraph_format.line_spacing = 1.15
                p_before.paragraph_format.space_before = Pt(12)
                p_before.paragraph_format.space_after = Pt(6)
                for run in p_before.runs:
                    run.font.bold = True
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10.5)
                print(f"Updated pre-table caption for Table {idx+1}: {caption_text}")
                continue
                
        # If elem_before was regular text, insert a new caption paragraph before the table
        new_p = doc.add_paragraph()
        t._tbl.addprevious(new_p._p)
        new_p.text = caption_text
        new_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        new_p.paragraph_format.line_spacing = 1.15
        new_p.paragraph_format.space_before = Pt(12)
        new_p.paragraph_format.space_after = Pt(6)
        for run in new_p.runs:
            run.font.bold = True
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10.5)
        print(f"Inserted new pre-table caption for Table {idx+1}: {caption_text}")

    # Now update in-text references across Chapter 3
    # Mappings:
    # "Table 1.1" -> "Table 2"
    # "Table 2" (software) -> "Table 3"
    # "Table 3" (Likert) -> "Table 4"
    # "Table 4" (Master summary) -> "Table 5"
    # "Table 5" (Hypothesis 1) -> "Table 6"
    # "Table 6" (Hypothesis 5) -> "Table 7"
    # "Table 7" (Hypothesis 2 and 3) -> "Table 8"
    # "Table 7.1" (Hypothesis 4) -> "Table 9"
    # "Table 8" (RQ 4.5 demand marker) -> "Table 10"
    # "Table 9" (Cost-Benefit Analysis) -> "Table 11"
    
    # We do careful regex replacements in Chapter 3 paragraphs
    for i in range(ch3_start, len(doc.paragraphs)):
        p = doc.paragraphs[i]
        txt = p.text
        if not txt.strip() or any(txt.strip().startswith(c[:15]) for c in table_captions):
            continue
            
        old_txt = txt
        # Specific replacements to avoid colliding
        # 1. Table 1.1 -> Table 2
        txt = re.sub(r'Table\s+1\.1', 'Table 2', txt)
        # 2. Table 7.1 -> Table 9
        txt = re.sub(r'Table\s+7\.1', 'Table 9', txt)
        # 3. Table 9 -> Table 11 (CBA references)
        txt = re.sub(r'Table\s+9(?=[\s,\.\)]|:)', 'Table 11', txt)
        # 4. Table 8 -> Table 10 (Demand marker references)
        txt = re.sub(r'Table\s+8(?=[\s,\.\)]|:)', 'Table 10', txt)
        # 5. Table 7 (H2 & H3) -> Table 8
        txt = re.sub(r'Table\s+7(?=[\s,\.\)]|:)', 'Table 8', txt)
        # 6. Table 6 (H5) -> Table 7
        txt = re.sub(r'Table\s+6(?=[\s,\.\)]|:)', 'Table 7', txt)
        # 7. Table 5 (H1) -> Table 6
        txt = re.sub(r'Table\s+5(?=[\s,\.\)]|:)', 'Table 6', txt)
        # 8. Table 4 (Master summary) -> Table 5
        txt = re.sub(r'Table\s+4(?=[\s,\.\)]|:)', 'Table 5', txt)
        # 9. Table 3 (Likert) -> Table 4
        txt = re.sub(r'Table\s+3(?=[\s,\.\)]|:)', 'Table 4', txt)
        # 10. Table 2 (Software) -> Table 3
        # Be careful: only replace Table 2 where it refers to software, cloud, or components
        if "software" in old_txt.lower() or "runtime" in old_txt.lower() or "cloud" in old_txt.lower():
            txt = re.sub(r'Table\s+2(?=[\s,\.\)]|:)', 'Table 3', txt)
            
        if txt != old_txt:
            p.text = txt
            print(f"Updated in-text reference at P{i}")

    # Save modified document
    doc.save('Final Manuscript - 3101.docx')
    print("Saved to Final Manuscript - 3101.docx")
    
    # Synchronize to mirrors
    mirrors = [
        os.path.join('paper', 'manuscripts', 'Final Manuscript - 3101.docx'),
        os.path.join('paper', 'manuscripts', 'Final Manuscript - 3101_updated.docx'),
        os.path.join('paper', 'manuscripts', 'Final Manuscript - 3101_5col_grid.docx')
    ]
    for m in mirrors:
        if os.path.exists(os.path.dirname(m)):
            shutil.copy2('Final Manuscript - 3101.docx', m)
            print(f"Synchronized to {m}")

    # Verify Chapter 1 was untouched
    doc_new = docx.Document('Final Manuscript - 3101.docx')
    ch1_paras_new = []
    for i, p in enumerate(doc_new.paragraphs):
        t_str = p.text.strip()
        if t_str.upper() == 'CHAPTER 2' or t_str.upper() == 'CHAPTER II':
            break
        ch1_paras_new.append(t_str)
        
    print(f"Verification: Chapter 1 identical before and after: {ch1_paras == ch1_paras_new}")

if __name__ == '__main__':
    run()
