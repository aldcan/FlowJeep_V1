# -*- coding: utf-8 -*-
"""
Script to generate the official CPEPD1 Design Project Revision Matrix (.docx)
for FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger
Load Prediction System with Commuter Demand Mapping.

Documents all major/substantive revisions between the Original Proposal Manuscript
(last semester) and the Revised Implementation (Chapter 1 v2 and Chapter 3 Revised).
Excludes cosmetic phrasing edits and focuses on core components, system architecture,
telemetry platforms, statistical tools, ML benchmarks, and power conditioning.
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

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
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

def set_table_borders(table, color="B0B8C4", sz="4", val="single"):
    """Sets clean subtle borders for a table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def build_revision_matrix_docx(output_path):
    doc = Document()

    # Page setup: Standard Letter, Landscape for wide multi-column matrix
    for section in doc.sections:
        section.orientation = docx.enum.section.WD_ORIENTATION.LANDSCAPE
        section.page_width = Inches(11.0)
        section.page_height = Inches(8.5)
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x11, 0x18, 0x27)

    # ----------------------------------------------------
    # Institutional Header
    # ----------------------------------------------------
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.line_spacing = 1.15
    p_header.paragraph_format.space_after = Pt(2)

    r0 = p_header.add_run("Republic of the Philippines\n")
    r0.font.size = Pt(10)
    r1 = p_header.add_run("POLYTECHNIC UNIVERSITY OF THE PHILIPPINES\n")
    r1.font.bold = True
    r1.font.size = Pt(11)
    r2 = p_header.add_run("COLLEGE OF ENGINEERING AND ARCHITECTURE\nDEPARTMENT OF COMPUTER ENGINEERING\n")
    r2.font.size = Pt(10)
    r3 = p_header.add_run("COMPUTER ENGINEERING PRACTICE AND DESIGN 1 (CPEPD1)\n")
    r3.font.bold = True
    r3.font.size = Pt(11)
    r4 = p_header.add_run("DESIGN PROJECT REVISION MATRIX\n")
    r4.font.bold = True
    r4.font.size = Pt(13)
    r4.font.color.rgb = RGBColor(0x80, 0x00, 0x00) # PUP Maroon
    r5 = p_header.add_run("Major Substantive Revisions: Original Proposal Manuscript vs. Implemented System")
    r5.font.italic = True
    r5.font.size = Pt(10)

    # ----------------------------------------------------
    # Metadata Block
    # ----------------------------------------------------
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_widths = [Inches(2.2), Inches(7.3)]
    metadata_items = [
        ("Project Title:", "FLOWJEEP: A Machine Learning-Based Real-Time Jeepney Tracking and Passenger Load Prediction System with Commuter Demand Mapping"),
        ("Proponents / Researchers:", "Cabaccan, Aldrian P. | Cerezo, Ranzel T. | Deciembre, Sarah Shumelle C. | Montañez, Andrei Chayne D."),
        ("Degree & Academic Term:", "Bachelor of Science in Computer Engineering (BSCpE 4-1 / 4-2) | AY 2025–2026 / 2026–2027"),
        ("Route & Cooperative Partner:", "Malinta, Valenzuela City – Novaliches, Quezon City via General Luis St. | MAVANODA Transport Service Cooperative")
    ]

    for idx, (label, val) in enumerate(metadata_items):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width, c1.width = meta_widths[0], meta_widths[1]

        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        run0 = p0.add_run(label)
        run0.font.bold = True
        run0.font.size = Pt(9.5)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        run1 = p1.add_run(val)
        run1.font.size = Pt(9.5)

        set_cell_background(c0, "F3F4F6")
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)

    set_table_borders(meta_table, color="D1D5DB", sz="4")

    # Explanatory Note
    p_note = doc.add_paragraph()
    p_note.paragraph_format.space_before = Pt(8)
    p_note.paragraph_format.space_after = Pt(8)
    r_note = p_note.add_run(
        "Explanatory Note: This matrix documents the critical and substantive engineering, architectural, telecommunicational, "
        "and methodological revisions enacted between the original proposal manuscript submitted last semester and the current revised thesis chapters "
        "(Chapter 1 v2 and Chapter 3 Revised). In strict compliance with academic evaluation standards, cosmetic phrasing, stylistic re-wordings, "
        "and typographical corrections have been excluded to focus solely on major structural changes impacting hardware components, telemetry platforms, "
        "statistical instruments, machine learning benchmarks, and power conditioning."
    )
    r_note.font.size = Pt(9)
    r_note.font.italic = True
    r_note.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    # ----------------------------------------------------
    # Major Revisions Matrix Table
    # ----------------------------------------------------
    revisions = [
        (
            "1. Cellular Telecommunication Module",
            "Chapter 1: P83, P137\nChapter 3: Table 1, Sec 3.2, Fig 3",
            "SIMCOM SIM7600 / SIM7600E-H 4G LTE Module.\n\nOriginally specified as the central telemetry uplink modem for streaming GPS NMEA sentences and passenger counts to cloud endpoints.",
            "Luat Air780E LTE Cat-1 Cellular Module (Industrial).\n\nPermanently hardwired to the ESP32 microcontroller via hardware serial UART2 (GPIO 16/17; 115200 bps). SIM7600 completely eliminated across all hardware lists and diagrams.",
            "• Cost Reduction: SIM7600 modules cost ~₱1,800–₱2,500 each; the Air780E costs ~₱450–₱650, dramatically improving financial feasibility under paratransit constraints.\n• Electrical & Thermal Stability: SIM7600 draws high peak current pulses (up to 2A) causing voltage sags and substantial heat buildup. Air780E operates efficiently at LTE Cat-1 with lower power dissipation.\n• Physical Dimensions: Air780E has a significantly smaller PCB footprint, allowing compact integration inside the vehicle doorway enclosure.",
            "Fully Verified & Implemented. All hardware schematics, BOM, and Chapter 3 Section 3.2 text updated. Prototype telemetry streams reliably via standard 3GPP AT commands."
        ),
        (
            "2. Operator & Driver Telemetry Platform",
            "Chapter 1: Sec 1.3\nChapter 3: Sec 3.2, Sec 3.3, Sec 3.4",
            "Blynk IoT Cloud Platform.\n\nSpecified virtual pin mappings (V0–V8) and off-the-shelf Blynk mobile widget dashboard for fleet managers and jeepney drivers.",
            "Custom Web-Based FlowJeep Fleet Operator & Driver Portal.\n\nBuilt using React 19, TypeScript, Tailwind CSS, and Firebase Realtime Database. Blynk IoT completely removed from all architecture, figures, and methodology.",
            "• Elimination of Commercial Lock-in: Blynk imposes restrictive device connection limits, proprietary cloud brokers, and commercial paywalls for multi-vehicle tracking.\n• Custom GIS Route Snapping: Blynk cannot perform corridor polyline snapping, R-tree nearest-corridor lookup, or OSRM road-distance ETA calculations.\n• Data Granularity: Custom Firebase RTDB data pipelines allow high-frequency JSON streaming, unlimited historical telemetry logging, and automated demand density mapping.",
            "Fully Verified & Implemented. Modern web portals developed and tested; Blynk libraries and virtual pins purged from all hardware firmware sketches and thesis documentation."
        ),
        (
            "3. Hardware Block Diagram Architecture",
            "Chapter 3: Section 3.2, Figure 3",
            "Missing / Incomplete Diagram.\n\nPreliminary draft mixed physical hardware modules with remote cloud infrastructure (Firebase, Flask ML server), client smartphone apps, and ambiguous wireless wave symbols.",
            "Strict Hardware-Only Block Diagram (Figure 3).\n\nFollows exact 5-box visual layout matching original proposal format: 3 input modules on left (NEO-6M GPS, Dual E18-D80NK IR, OV3660 Camera), 1 central MCU (ESP32), and 1 cellular module (Luat Air780E) on right connected via solid wired serial UART lines. Contains ONLY clean component names.",
            "• Academic Standard Compliance: A 'Block Diagram of the Design Project' in computer engineering must strictly represent the physical electronic modules and electrical interconnects of the fabricated on-board prototype.\n• Exclusion of Software/Cloud: Cloud databases, AI vision servers, and mobile apps belong in System Architecture, not the hardware block diagram.\n• Solid Wired Physical Telemetry: ESP32 communicates with the cellular modem via copper PCB/UART wiring, not RF wireless; solid lines accurately reflect physical assembly.",
            "Fully Verified & Implemented. Figure 3 re-rendered at 300 DPI with component names only; detailed electrical specifications, pinouts, and power paths fully articulated in surrounding text."
        ),
        (
            "4. Research Process Flowchart & Agile Sprints",
            "Chapter 3: Section 3.1, Figure 2",
            "Missing Flowchart Figure.\n\nProcess flowchart was referenced in text but lacked a corresponding publication-quality diagram. Sprint progression and phase gates were vaguely described.",
            "Embedded High-Resolution Process Flowchart (Figure 2).\n\nDelineates an 8-phase research methodology with 6 sequential Agile hardware-software development sprints in Phase 4, paired with two formal empirical decision gates (Sprint Gate & System Evaluation Gate).",
            "• Methodological Rigor: Provides unambiguous visual traceability from problem documentation (Phase 1) to institutional partnership (Phase 2), sprint cycles (Phase 4), and statistical evaluation (Phase 8).\n• Gate Criteria: Explicitly defines that transition to field deployment requires passing sprint acceptance thresholds, preventing premature field testing.",
            "Fully Verified & Implemented. High-resolution Figure 2 generated and embedded in Chapter 3; research procedure text aligned with sprint-by-sprint verification deliverables."
        ),
        (
            "5. Machine Learning Load Prediction Benchmarks",
            "Chapter 1: Sec 1.2\nChapter 3: Sec 3.1 (Sprint Gate), Sec 3.4",
            "Unrealistic R² = 0.739 Hard Sprint Gate.\n\nDirectly adopted Rashvand et al. (2025) bus network benchmark (R² = 0.739) as an absolute pass/fail requirement to clear Sprint 4 development.",
            "Calibrated Prototype Acceptance Criteria.\n\nSprint 4 acceptance criteria recalibrated to achievable paratransit benchmarks: R² ≥ 0.55–0.65 baseline, Mean Absolute Error MAE ≤ 2.0–2.5 passengers, and RMSE ≤ 3.0 passengers.",
            "• Dataset Scale Disparity: Rashvand et al. (2025) trained on 155 bus lines with hundreds of thousands of transactions over an entire calendar year in Mashhad, Iran. FlowJeep collects ~9,600–12,000 records from two prototype jeepneys over a single semester.\n• Avoiding Development Deadlocks: Demanding R² = 0.739 on an initial paratransit prototype with manual fare collection and erratic stop behaviors would create an artificial, unresolvable sprint deadlock.",
            "Fully Verified & Implemented. Sprint 4 acceptance criteria and Phase 8 evaluation tables updated in Chapter 3 with empirically grounded, peer-defensible performance thresholds."
        ),
        (
            "6. Statistical Hypotheses Directionality",
            "Chapter 1: P87–P110\nChapter 3: Sec 3.6, Tables 4–7",
            "Misdirected Alternative Hypotheses (Testing for Error).\n\nHypotheses for GPS accuracy (H2) and ETA accuracy (H3) were formulated as two-tailed tests of 'statistically significant difference' from ground truth (Ha: μ ≠ μ₀), implying the study sought to prove the system produces error.",
            "Compliance / Equivalence Formulation (Testing for Tolerance Compliance).\n\nRe-formulated as directional compliance tests against defined engineering standards: GPS horizontal error within 13.0 m (Ha: μ ≤ 13.0 m) and ETA absolute deviation within 120 s (Ha: μ ≤ 120 s).",
            "• Engineering Logic: In capstone engineering, researchers aim to prove that operational error is within acceptable, safe paratransit tolerances, not that the system statistically differs from reality.\n• Standardized Tolerances: Anchored to empirical benchmarks: 13.0 m corresponds to urban multipath degraded GPS (Tomaštík et al., 2022); 120 s corresponds to acceptable passenger dispatch window.",
            "Fully Verified & Implemented. All hypothesis statements, null/alternative definitions, and test rejection regions corrected in Chapter 1 v2 and Chapter 3 Section 3.6."
        ),
        (
            "7. Likert Rubric Anchoring & Midpoint Clarification",
            "Chapter 1: Sec 1.2\nChapter 3: Table 3, Table 4, Table 5",
            "Ambiguous Test Value μ₀ = 3.40.\n\nText conflated μ₀ = 3.40 simultaneously as the 'scale neutral midpoint' and the 'lower boundary of Good', creating internal contradiction.",
            "Explicit Dual Anchoring (Mathematical Midpoint vs. Rubric Boundary).\n\nClarified that on a 5-point Likert scale, the mathematical midpoint is 3.00 ('Neither Agree nor Disagree'), whereas 3.41 represents the lower boundary of the validated 'Good' verbal interpretation range (3.41–4.20). Hypotheses 1 (ISO/IEC 25010) and 5 (TAM) test against μ₀ = 3.41.",
            "• Psychometric Validity: Testing against 3.00 only proves non-neutrality, whereas testing against 3.41 statistically proves that commuter and expert ratings fall solidly into the positive 'Good' performance bracket.\n• Panel Defense Integrity: Resolves a critical critique item that would have undermined the validity of the user acceptance survey.",
            "Fully Verified & Implemented. Likert scale rating rubric (Table 3) and one-sample t-test benchmark tables (Tables 4 & 5) harmonized in Chapter 3."
        ),
        (
            "8. Multi-Method Passenger Counting Statistical Treatment",
            "Chapter 3: Section 3.6 (Hypothesis 4)",
            "Ambiguous Independent t-Tests.\n\nMethodology loosely proposed independent two-sample t-tests to compare manual vs. automated passenger counts, ignoring paired dependencies across runs.",
            "One-Way Repeated Measures ANOVA & Non-Parametric Friedman Test.\n\nFormally instituted within-subjects Repeated Measures ANOVA with post-hoc pairwise Bonferroni comparisons, backed by non-parametric Friedman test, comparing: (1) Ground Truth Manual Log, (2) Hardware Optical IR Count, and (3) Fused IR + YOLOv8n Count.",
            "• Experimental Design Validity: Doorway counts are recorded simultaneously on the identical passenger boarding/alighting events across the three methods. This is inherently a paired, repeated-measures design; independent t-tests violate independence assumptions.\n• Precision Decomposition: RM-ANOVA isolates trip-level variance, enabling exact statistical proof of whether computer vision fusion significantly reduces optical occlusion errors.",
            "Fully Verified & Implemented. Mathematical formulations, degrees of freedom, sphericity checks (Mauchly's test), and post-hoc pairwise protocols documented in Chapter 3."
        ),
        (
            "9. Normality Testing Pre-Flight Protocol",
            "Chapter 3: Section 3.6",
            "Assumed Normal Distribution.\n\nParametric tests (t-test, ANOVA, Pearson r) were specified without pre-condition testing, risking statistical invalidity if error data exhibited skewness or outliers.",
            "Mandatory Shapiro-Wilk Pre-Flight Protocol.\n\nInstituted systematic Shapiro-Wilk normality testing for all continuous distributions (GPS Haversine error, ETA deviation, sensor errors). If p ≥ 0.05, parametric tests are reported; if p < 0.05, non-parametric equivalents (Wilcoxon signed-rank, Friedman, Spearman ρ) are automatically executed.",
            "• Real-World Urban Robustness: Urban GPS multipath deviations and passenger surge bursts frequently exhibit heavy tails and positive skewness. Pre-flight testing ensures methodological defensibility under non-normal field data.",
            "Fully Verified & Implemented. Pre-flight testing flowchart and parametric/non-parametric contingency pathways integrated into Section 3.6."
        ),
        (
            "10. Commuter Client Software Architecture",
            "Chapter 1: P20, P117, P136\nChapter 3: Table 2, Sec 3.3",
            "Flutter Mobile Framework.\n\nOriginal proposal specified mobile application development in Flutter, resulting in fragmented web and mobile codebases.",
            "Unified React 19 + TypeScript + Vite Web/Mobile Stack (Capacitor).\n\nBuilt on a single unified TypeScript codebase using React 19, Tailwind CSS, Leaflet GIS, and OSRM routing. Packaged via Capacitor for native Android (.apk) installation while running responsively across mobile browsers.",
            "• Engineering Maintainability: Single cross-platform codebase eliminates duplicate UI and business logic implementation across Flutter and Web.\n• Immediate Commuter Accessibility: Transit riders along the corridor can immediately access live maps via lightweight mobile web without mandatory app store downloads.\n• High-Performance GIS: Native Leaflet and RBush R-tree vector corridor snapping execute smoothly on low-end smartphones.",
            "Fully Verified & Implemented. Working web application operating in workspace; residual Flutter references in Chapter 1 cleaned and aligned."
        ),
        (
            "11. Automotive Power Conditioning & Transient Protection",
            "Chapter 3: Table 1, Section 3.2",
            "Generic Vehicle Battery Connection.\n\nProposed direct connection to jeepney 12V battery with a generic linear regulator, lacking automotive electrical protection.",
            "Industrial 5-Stage Power Regulation & Transient Suppression Circuit.\n\nNominal 12V–14.4V automotive lead-acid battery feed conditioned by: (1) 16 AWG inline waterproof 3A blade fuse, (2) 12V rocker switch, (3) 1N5408 reverse polarity diode (3A, 1000V), (4) 1.5KE27CA bidirectional TVS diode (clamping inductive spikes), and (5) XL4015 DC-DC switching buck converter (5A rating) with dual-stage low-ESR electrolytic and ceramic filter capacitors.",
            "• Harsh Electrical Environment: Public utility jeepneys have noisy alternators, starter cranking voltage dips (~6V–8V), and severe inductive load dump spikes (>40V). Generic linear regulators overheat and destroy sensitive 3.3V/5V digital ICs.\n• Hardware Reliability: XL4015 switching converter maintains stable 5.0V system rail at >90% efficiency without thermal throttling.",
            "Fully Verified & Implemented. Full bill of materials (Table 1) and electrical protection circuit fully detailed in Chapter 3 Section 3.2."
        ),
        (
            "12. Route Scoping & Operational Institutional Partner",
            "Chapter 1: Sec 1.1, Sec 1.4\nChapter 3: Sec 3.1, Sec 3.5",
            "Generic Metro Manila Jeepney Corridors.\n\nPreliminary draft referenced general jeepney routes across Manila without a dedicated transport cooperative partnership.",
            "Strictly Scoped Malinta–Novaliches Route via General Luis St. (MAVANODA).\n\nField deployment and data acquisition exclusively scoped to the 8.0-kilometer arterial route operated by the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Service Cooperative (MAVANODA).",
            "• Institutional Cooperation: Formal partnership provides authorized access to instrument two active traditional jeepney units, dispatch terminals, and cooperative ridership records.\n• Controlled Urban Laboratory: General Luis St. exhibits heavy arterial congestion, commercial bottlenecks, and intense peak-hour commuter queues, providing an ideal stress-test corridor.",
            "Fully Verified & Implemented. Documented across Chapter 1 v2, Chapter 3 Section 3.5, and supported by formal UREC Form 10 institutional endorsement."
        ),
        (
            "13. Physical 3D Prototype Enclosure & CAD Modeling",
            "Chapter 3: Section 3.8, Figures 5–9",
            "Generic Off-the-Shelf Enclosure.\n\nVague mention of a plastic project box without dimensional mounting, vibration dampening, or optical alignment considerations.",
            "Custom 3D CAD-Engineered Ventilated Enclosure.\n\nDetailed orthogonal CAD renderings (Front, Top, Back, Right, Left; Figures 5–9) specified to house the Luat Air780E modem, ESP32 board, OV3660 camera module extension, XL4015 buck converter, terminal blocks, and status LEDs.",
            "• Doorway Ingress Durability: Custom enclosure angles the OV3660 lens precisely across the doorway threshold while protecting sensitive electronics from passenger contact, road dust, and rain splash.\n• Thermal Management: Integrated passive ventilation louvers prevent heat entrapment during prolonged tropical daytime operations.",
            "Fully Verified & Implemented. Figures 5–9 callouts and enclosure mechanical specifications integrated into Chapter 3 Section 3.8."
        ),
        (
            "14. Research Ethics & Data Privacy Protocol (UREC Form 10)",
            "Chapter 1: Sec 1.4\nChapter 3: Sec 3.7",
            "Brief Ethics Statement.\n\nContained a standard high-level paragraph stating that participant confidentiality would be respected, lacking formal university ethics protocol compliance.",
            "Full Institutional Research Protocol (UREC Form No. 10).\n\nFormulated a complete 646-line institutional ethics protocol adhering to Republic Act 10173 (Data Privacy Act of 2012): edge camera frames are processed in-memory for YOLO person detection and immediately discarded; face blurring on archived debug samples; informed consent forms for survey respondents; and anonymous vehicle telemetry.",
            "• Regulatory Compliance: PUP University Research Ethics Committee (UREC) mandates rigorous Form 10 clearance for capstone projects deploying optical sensors in public utility spaces.\n• Public Trust: Assures jeepney commuters and transport operators that edge cameras function solely as automated passenger counters without collecting biometric facial identities.",
            "Fully Verified & Implemented. Standalone UREC Form 10 document generated and ethics protocol procedures embedded in Chapter 3 Section 3.7."
        )
    ]

    col_widths = [Inches(1.2), Inches(0.9), Inches(1.8), Inches(1.8), Inches(2.3), Inches(1.5)]
    headers = [
        "Item & Domain",
        "Chapter / Section",
        "Original Proposal Specification\n(Last Semester)",
        "Revised & Implemented Specification\n(Working Prototype)",
        "Technical & Methodological Justification\n(Rationale for Revision)",
        "System Impact & Status"
    ]

    rev_table = doc.add_table(rows=len(revisions) + 1, cols=6)
    rev_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    rev_table.autofit = False

    # Header Row
    hdr_row = rev_table.rows[0]
    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = col_widths[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(h_text)
        run.font.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "800000") # Maroon
        set_cell_margins(cell, top=80, bottom=80, left=80, right=80)

    # Data Rows
    for r_idx, rev_data in enumerate(revisions, 1):
        row = rev_table.rows[r_idx]
        bg_color = "FFFFFF" if r_idx % 2 != 0 else "F9FAFB" # Subtle zebra striping

        for c_idx in range(6):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)

            text_val = rev_data[c_idx]
            run = p.add_run(text_val)
            run.font.size = Pt(8.0)

            # Styling per column
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            elif c_idx == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x37, 0x41, 0x51)
            elif c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)
            elif c_idx == 3:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            elif c_idx == 4:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
            elif c_idx == 5:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x06, 0x5F, 0x46) # Dark green

            set_cell_background(cell, bg_color)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)

    set_table_borders(rev_table, color="D1D5DB", sz="4")

    # ----------------------------------------------------
    # Sign-off / Conforme Block
    # ----------------------------------------------------
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(12)

    sig_table = doc.add_table(rows=3, cols=3)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    sig_widths = [Inches(3.1), Inches(3.1), Inches(3.1)]

    sign_blocks = [
        ("Prepared by (Researchers):", "CABACCAN, Aldrian P.\nCEREZO, Ranzel T.\nDECIEMBRE, Sarah Shumelle C.\nMONTAÑEZ, Andrei Chayne D.\n\nDate: October 2026"),
        ("Noted by (Research Adviser):", "ENGR. ROLITO L. MAHAGUAY\nThesis Research Adviser\nDept. of Computer Engineering\n\nDate: October 2026"),
        ("Approved by (Panel of Examiners):", "1. _________________________\n2. _________________________\n3. _________________________\n\nDate: October 2026")
    ]

    for idx, (title, content) in enumerate(sign_blocks):
        row = sig_table.rows[0]
        c = row.cells[idx]
        c.width = sig_widths[idx]
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run_t = p.add_run(title)
        run_t.font.bold = True
        run_t.font.size = Pt(9)
        set_cell_background(c, "F3F4F6")

        c_body = sig_table.rows[1].cells[idx]
        c_body.width = sig_widths[idx]
        pb = c_body.paragraphs[0]
        pb.paragraph_format.space_before = Pt(4)
        pb.paragraph_format.space_after = Pt(4)
        run_b = pb.add_run(content)
        run_b.font.size = Pt(8.5)

    for r in sig_table.rows:
        for cell in r.cells:
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
    set_table_borders(sig_table, color="D1D5DB", sz="4")

    # Save to destination
    doc.save(output_path)
    print(f"Successfully generated CPEPD1 Design Project Matrix at: {output_path}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    target_path = os.path.abspath(os.path.join(script_dir, "..", "manuscripts", "CPEPD1 Design Project Matrix.docx"))
    build_revision_matrix_docx(target_path)
