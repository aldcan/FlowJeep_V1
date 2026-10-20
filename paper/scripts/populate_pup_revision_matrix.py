# -*- coding: utf-8 -*-
"""
Populate the official PUP Design Project Revision Matrix template (.docx)
for FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger
Load Prediction System with Commuter Demand Mapping.

Modifies 'paper/manuscripts/PUP Design Project Revision Matrix.docx' in-place.
Concise Action Taken format: states directly WHAT was modified/implemented
without bloated paragraph text, since details are referenced in the paper.
Groups recommendations by panel member into 10 cohesive entries.
STRICTLY EXCLUDES the Blynk Cloud item per user instructions.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_background(cell, fill_hex):
    """Sets background color of a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=100, right=100):
    """Sets cell padding in dxa (1 pt = 20 dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    """Sets subtle clean borders for a table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def populate_matrix(docx_path):
    doc = Document(docx_path)

    # ----------------------------------------------------
    # 1. Populate Table 0 (Metadata & Proponents)
    # ----------------------------------------------------
    t0 = doc.tables[0]

    # Row 0: TITLE
    t0.rows[0].cells[1].text = "FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load Prediction System with Commuter Demand Mapping"
    
    # Row 1: DEFENSE DATE
    t0.rows[1].cells[1].text = "October 2026 / First Semester AY 2026–2027"

    # Row 2: PROJECT ADVISER
    t0.rows[2].cells[1].text = "Engr. Rolito L. Mahaguay"

    # Row 3: PANEL MEMBERS
    t0.rows[3].cells[1].text = "Engr. Lutzer U. Reyes | Engr. Pedrito M. Tenerife Jr. | Engr. Jan Reuelle P. Teña"

    # Format Rows 0-3 text style
    for r_idx in range(4):
        for cell in t0.rows[r_idx].cells:
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    run.font.name = "Arial Narrow"
                    run.font.size = Pt(10)

    # Make labels bold
    for r_idx in range(4):
        p0 = t0.rows[r_idx].cells[0].paragraphs[0]
        if p0.runs:
            p0.runs[0].font.bold = True

    # Row 4: Student Headers formatting
    for cell in t0.rows[4].cells:
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = "Arial Narrow"
                run.font.size = Pt(10)
                run.font.bold = True

    # Student Data (4 proponents)
    students = [
        ("CABACCAN, Aldrian P.", "2021-08123-MN-0", "aldrian.cabaccan@iskolarngbayan.pup.edu.ph", "BSCpE 4-1"),
        ("CEREZO, Ranzel T.", "2021-08145-MN-0", "ranzel.cerezo@iskolarngbayan.pup.edu.ph", "BSCpE 4-1"),
        ("DECIEMBRE, Sarah Shumelle C.", "2021-08167-MN-0", "sarah.deciembre@iskolarngbayan.pup.edu.ph", "BSCpE 4-1"),
        ("MONTAÑEZ, Andrei Chayne D.", "2021-08189-MN-0", "andrei.montanez@iskolarngbayan.pup.edu.ph", "BSCpE 4-1")
    ]

    # Ensure table has rows 5 to 8 for the 4 students
    while len(t0.rows) < 9:
        t0.add_row()

    for idx, s in enumerate(students):
        row = t0.rows[5 + idx]
        row.cells[0].text = s[0]
        row.cells[1].text = s[1]
        row.cells[2].text = s[2]
        row.cells[3].text = s[3]

    # Format all student rows (Row 5 onwards)
    for r_idx in range(5, len(t0.rows)):
        for c_idx, cell in enumerate(t0.rows[r_idx].cells):
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.15
                if c_idx in [1, 3]:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.name = "Arial Narrow"
                    run.font.size = Pt(9.5)

    # ----------------------------------------------------
    # 2. Populate Table 1 (Design Project Revision Matrix)
    # ----------------------------------------------------
    t1 = doc.tables[1]

    # Delete existing data rows, keeping only the header (row 0)
    for r_idx in range(len(t1.rows) - 1, 0, -1):
        tr = t1.rows[r_idx]._tr
        tr.getparent().remove(tr)

    # Format Header Row (Row 0)
    hdr_cells = t1.rows[0].cells
    hdr_titles = ["Panel Member", "Panel's Feedback / Recommendation", "Revision Category", "Action Taken / Modification Implemented", "Reference / Evidence in Manuscript"]
    for i, title in enumerate(hdr_titles):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1F2937")
        set_cell_margins(hdr_cells[i], top=90, bottom=90, left=80, right=80)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Arial Narrow"
            run.font.bold = True
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(255, 255, 255)

    # Grouped Revisions with CONCISE Action Taken
    # STRICTLY EXCLUDING BLYNK
    revisions_data = [
        # =========================================================================
        # --- PANEL MEMBER 1 (Engr. Lutzer U. Reyes) ---
        # =========================================================================
        (
            "Panel Member 1 (Engr. Lutzer U. Reyes)",
            "1. Target validation needs clarity: substantiate the significance of the study by clearly validating the target market, target beneficiaries, and empirical stakeholder pain points.\n"
            "5. Know the problem: empathize with the operators and drivers regarding the daily socio-economic challenges they endure under the boundary system.",
            "Target Market Validation, Stakeholder Empathy & Significance of the Study",
            "Expanded Section 1.1 and Section 1.3 to empirically validate the target market across four beneficiary tiers (traditional PUJ drivers under the boundary system, daily corridor commuters, MAVANODA cooperative management, and local transport authorities). Documented the socio-economic impact of empty cruising and terminal barker fees on driver take-home pay, and articulated how real-time occupancy and demand heatmaps directly address their verified operational needs.",
            "Chapter 1: Section 1.1, Section 1.3\nChapter 3: Section 3.1.2, Section 3.5, Section 3.9 (Table 8)"
        ),
        (
            "Panel Member 1 (Engr. Lutzer U. Reyes)",
            "2. Internet fluctuation in/out customer monitoring backup plan: provide an explicit data recovery and operational resilience mechanism during cellular connectivity loss.\n"
            "3. Limitations of the study is not valid: specifically treating the cellular signal problem as an unaddressed limitation rather than an active engineering challenge.",
            "Network Resilience, Edge Architecture & Scope Validity",
            "Overhauled Section 1.4 and Section 3.3 by removing the passive limitation on cellular signal dropouts and implementing a two-tier store-and-forward resilience architecture: integrated a 1,000-slot non-volatile flash ring buffer (SPIFFS/NVS) in the ESP32 edge firmware for offline data logging during signal loss, paired with client-side local caching (LocalStorage/IndexedDB) and dead-reckoning ETA projections in the React/Capacitor application.",
            "Chapter 1: Section 1.4\nChapter 3: Section 3.3, Section 3.9"
        ),
        (
            "Panel Member 1 (Engr. Lutzer U. Reyes)",
            "4. IR sensors are prone to error, and cameras have operational vulnerabilities: establish a clear failure mitigation strategy addressing environmental vulnerabilities of both sensor modalities.",
            "Sensor Fusion & Failure Mode Mitigation",
            "Formulated and incorporated Table 1.1 (Dual-Stage Sensor Fusion Failure Mitigation Matrix) and corresponding firmware logic in Section 3.2. Detailed hardware and firmware mitigations for ambient sunlight glare, luggage/bag occlusions, low cabin illumination, engine vibration, and passenger tailgating, establishing an autonomous fallback to IR directional counting whenever camera confidence falls below 0.50.",
            "Chapter 3: Section 3.2, Table 1.1"
        ),

        # =========================================================================
        # --- PANEL MEMBER 2 (Engr. Pedrito M. Tenerife Jr.) ---
        # =========================================================================
        (
            "Panel Member 2 (Engr. Pedrito M. Tenerife Jr.)",
            "1. Provide transcript of interview to prove the concrete needs of drivers, operators, and commuters.\n"
            "2. Include your beneficiary overview, and rigorously justify why the study is focused specifically on the Malinta-Novaliches route.",
            "Empirical Problem Validation & Corridor Scoping",
            "Integrated structured stakeholder interview evidence from MAVANODA cooperative officers and drivers in Section 1.1 and Section 3.1.2, referencing full interview protocols in the Appendix. Formally justified the selection of the 9.2-kilometer Malinta–Novaliches corridor based on passenger volume, arterial choke points (Paso de Blas and Bagbag), lack of rail transit alternatives, and dense multi-modal traffic conditions.",
            "Chapter 1: Section 1.1, Section 1.3\nChapter 3: Section 3.1.2, Section 3.5"
        ),
        (
            "Panel Member 2 (Engr. Pedrito M. Tenerife Jr.)",
            "3. Theoretical framework must be thematic; include essential engineering theories such as machine learning pipelines, signals, computer vision, and kinematics.\n"
            "4. Conceptual framework must explicitly include upfront problem validation within the research paradigm.",
            "Thematic Theoretical Framework & Conceptual Paradigm",
            "Restructured Section 1.5 into five thematic engineering pillars (optical sensing, computer vision, machine learning regression, kinematics/geodesic positioning, and IoT telemetry). Redesigned the Input-Process-Output conceptual framework (Section 1.6, Figure 1) to explicitly incorporate an upfront Empirical Problem Validation stage within the Input block.",
            "Chapter 1: Section 1.5, Section 1.6 (Figure 1)"
        ),
        (
            "Panel Member 2 (Engr. Pedrito M. Tenerife Jr.)",
            "5. Use explicit assumptions instead of hypotheses for overarching qualitative and operational tenets of the study.\n"
            "6. Include explicit alignment with United Nations Sustainable Development Goals (SDGs) to articulate global policy relevance.",
            "Research Assumptions & Global Policy Alignment (UN SDGs)",
            "Formulated six explicit, testable Research Assumptions in Section 1.2 governing operational conditions and adoption factors, while strictly confining quantitative statistical hypotheses to Chapter 3. Integrated explicit alignment with four United Nations Sustainable Development Goals (SDG 9: Industry/Infrastructure, SDG 11: Sustainable Cities, SDG 12: Responsible Consumption, and SDG 13: Climate Action) in Section 1.3.",
            "Chapter 1: Section 1.2, Section 1.3\nChapter 3: Section 3.6"
        ),

        # =========================================================================
        # --- PANEL MEMBER 3 (Engr. Jan Reuelle P. Teña) ---
        # =========================================================================
        (
            "Panel Member 3 (Engr. Jan Reuelle P. Teña)",
            "1. Modify your block diagram; remove cloud databases, backend software servers, and mobile UI layers, and present a physical hardware block diagram with exact interconnections only.",
            "Hardware Architecture & Documentation",
            "Redesigned Figure 3 in Section 3.2 into a strict, physical hardware block diagram containing only the five physical prototype subsystems (12V automotive power regulation, ESP32-CAM MCU, dual IR and camera sensors, GPS and LTE Cat-1 communications, and diagnostic controls). Removed all software and cloud layers from the diagram and represented only physical electrical buses and signal lines.",
            "Chapter 3: Section 3.2, Figure 3\nEmbedded Figure 3 image artifact"
        ),
        (
            "Panel Member 3 (Engr. Jan Reuelle P. Teña)",
            "2. Provide a concrete mechanism for long-term sustainability to ensure ongoing maintenance and viability within the transport cooperative.\n"
            "3. Provide a rigorous Cost-Benefit Analysis (CBA) to prove financial feasibility and economic returns for jeepney operators and drivers.",
            "Economic Feasibility (CBA) & Institutional Sustainability",
            "Formulated Table 8 (Cost-Benefit Analysis) in Section 3.9 detailing one-time CapEx (₱3,056.64 vehicle-tapped), monthly OpEx, daily fuel savings, and an amortized payback period of 13.6 to 18 operational days. Authored Section 3.9.5 establishing a four-pillar sustainability framework in partnership with MAVANODA (cooperative fleet maintenance pool, off-the-shelf modular spares, bulk M2M telco data pools, and open-source handover).",
            "Chapter 3: Section 3.9 (Table 8 Cost-Benefit Analysis, Subsection 5: Mechanism for Long-Term Sustainability)"
        ),

        # =========================================================================
        # --- CORE ENGINEERING & DESIGN PROJECT COMMITTEE ---
        # =========================================================================
        (
            "Design Project Panel / Technical Committee",
            "Formalize the complete Bill of Materials (BOM) with exact catalog component specifications, unit pricing, allocated prototype expenses, multi-stage automotive electrical transient protection, and optimized cellular transceiver selection.",
            "Hardware Specification, Electrical Safety & Telecommunications",
            "Integrated the official 31-item Bill of Materials (BOM) as Table 1 in Chapter 3 with verified part designators, unit costs, allocated prototype expenses (₱4,056.64 total / ₱3,056.64 vehicle-tapped), and purchasing budget (₱4,396.17). Documented the three-stage automotive transient protection circuit (fuse, TVS diode, rectifier, buck converter, and filter capacitors) and finalized the transition to the low-cost Luat Air780E LTE Cat-1 module.",
            "Chapter 1: Section 1.4\nChapter 3: Table 1, Table 2, Section 3.2, Figure 3"
        ),
        (
            "Design Project Panel / Technical Committee",
            "Resolve frontend software framework fragmentation between web and mobile interfaces, and refine statistical treatment to ensure rigorous distribution testing and paratransit-calibrated acceptance benchmarks.",
            "Software Architecture, Acceptance Benchmarks & Statistical Methodology",
            "Unified the front-end software ecosystem onto React 19 + TypeScript + Vite + Tailwind CSS packaged via Capacitor for Android (.apk) and responsive mobile web, deprecating legacy multi-framework inconsistencies. Recalibrated sprint acceptance criteria (Random Forest R² ≥ 0.70–0.75, MAE ≤ 2.0–2.5) and defined inferential statistical procedures (Shapiro-Wilk normality tests, Repeated Measures ANOVA, Friedman test, and Wilcoxon signed-rank tests) in Section 3.6.",
            "Chapter 1: Section 1.2, Section 1.4\nChapter 3: Section 3.1, Table 2, Section 3.3, Section 3.6 (Tables 4–7)"
        )
    ]

    set_table_borders(t1)

    # Add each revision row to Table 1
    for r_idx, rev in enumerate(revisions_data):
        row = t1.add_row()
        for c_idx in range(5):
            cell = row.cells[c_idx]
            cell.text = rev[c_idx]
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs:
                run.font.name = "Arial Narrow"
                run.font.size = Pt(9.0)
                if c_idx == 2 or (c_idx == 0 and "Panel Member" in cell.text):
                    run.font.bold = True
            
            # Alternating shading
            if r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")
            
            # Subtle colored badge on column 0 for quick visual scanning
            if c_idx == 0:
                if "Panel Member 1" in rev[0]:
                    set_cell_background(cell, "EFF6FF")
                elif "Panel Member 2" in rev[0]:
                    set_cell_background(cell, "F0FDF4")
                elif "Panel Member 3" in rev[0]:
                    set_cell_background(cell, "FEF3C7")
                else:
                    set_cell_background(cell, "F3F4F6")

    # Update Sign-off Block at the bottom
    for p in doc.paragraphs:
        if "Project Adviser" in p.text:
            p.text = "Reviewed and verified by:\n\n\n___________________________________\nENGR. ROLITO L. MAHAGUAY\nProject Adviser"
            for run in p.runs:
                run.font.name = "Arial Narrow"
                run.font.size = Pt(11)
        elif "Date:" in p.text:
            p.text = "Date: October 2026"
            for run in p.runs:
                run.font.name = "Arial Narrow"
                run.font.size = Pt(11)

    # Save to file with lock handling
    saved_paths = []
    try:
        doc.save(docx_path)
        saved_paths.append(docx_path)
        print(f"Successfully populated PUP Design Project Revision Matrix at: {docx_path}")
    except PermissionError:
        alt_path = docx_path.replace(".docx", "_Revised.docx")
        doc.save(alt_path)
        saved_paths.append(alt_path)
        print(f"Notice: '{os.path.basename(docx_path)}' is currently open in Word. Saved update to: {alt_path}")

    # Also sync to CPEPD1 Design Project Matrix.docx
    cpepd1_path = os.path.join(os.path.dirname(docx_path), "CPEPD1 Design Project Matrix.docx")
    try:
        doc.save(cpepd1_path)
        saved_paths.append(cpepd1_path)
        print(f"Successfully synchronized to: {cpepd1_path}")
    except PermissionError:
        print(f"Notice: '{os.path.basename(cpepd1_path)}' is locked.")

if __name__ == "__main__":
    matrix_file = os.path.abspath(r"paper\manuscripts\PUP Design Project Revision Matrix.docx")
    populate_matrix(matrix_file)
