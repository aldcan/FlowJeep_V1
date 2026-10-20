"""
Generate PUP UREC Form No. 10 (Study Protocol / Research Protocol) for FLOWJEEP.
Follows the official PUP University Research Ethics Committee format, structure,
academic tone, and comprehensive methodology matching the template provided.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_urec_protocol(output_path):
    doc = docx.Document()

    # Set Margins (0.75 in for standard form layout)
    sections = doc.sections
    for s in sections:
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    # ----------------------------------------------------
    # HEADER TABLE (PUP UREC Official Header)
    # ----------------------------------------------------
    hdr_table = doc.add_table(rows=1, cols=3)
    hdr_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_table.autofit = False

    # Widths: Logo ~ 1.2 in, Title ~ 3.8 in, Form Info ~ 1.8 in
    col_widths = [Inches(1.2), Inches(3.8), Inches(1.8)]
    row = hdr_table.rows[0]
    for i, w in enumerate(col_widths):
        row.cells[i].width = w

    # Cell 0: Logo Placeholder / PUP Text
    c0 = row.cells[0]
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r0 = p0.add_run("PUP\n1904")
    r0.font.bold = True
    r0.font.size = Pt(12)
    r0.font.color.rgb = RGBColor(0x88, 0x11, 0x11)
    set_cell_margins(c0, 60, 60, 60, 60)

    # Cell 1: University Research Ethics Committee Title
    c1 = row.cells[1]
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1_a = p1.add_run("PUP-UNIVERSITY RESEARCH ETHICS COMMITTEE\n")
    r1_a.font.bold = True
    r1_a.font.size = Pt(11)
    r1_b = p1.add_run("Study Protocol / Research Protocol")
    r1_b.font.bold = True
    r1_b.font.size = Pt(11)
    set_cell_margins(c1, 60, 60, 60, 60)

    # Cell 2: UREC Form Info Table
    c2 = row.cells[2]
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("UREC Form No. 10\nVersion No. 1")
    r2.font.bold = True
    r2.font.size = Pt(10)
    set_cell_margins(c2, 60, 60, 60, 60)

    set_table_borders(hdr_table, color="000000", sz="6")

    # Spacer
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(4)

    # Helper function for section headings
    def add_section_header(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(title)
        run.font.bold = True
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    def add_subsection_header(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(title)
        run.font.bold = True
        run.font.size = Pt(10)

    def add_body_p(text, bold_prefix="", indent=0):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        if indent > 0:
            p.paragraph_format.left_indent = Inches(0.25 * indent)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.bold = True
        p.add_run(text)
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.bold = True
        p.add_run(text)
        return p

    # ----------------------------------------------------
    # (1) Program / Project Title
    # ----------------------------------------------------
    add_section_header("(1) Program / Project Title")
    add_body_p("Bachelor of Science in Computer Engineering", bold_prefix="Program: ")
    add_body_p("FLOWJEEP: A MACHINE LEARNING-BASED REAL-TIME JEEPNEY TRACKING AND PASSENGER LOAD PREDICTION SYSTEM WITH COMMUTER DEMAND MAPPING", bold_prefix="Project Title: ")

    # ----------------------------------------------------
    # (2) Program/Project Proponent
    # ----------------------------------------------------
    add_section_header("(2) Program/Project Proponent")
    add_body_p("Aldrian P. Cabaccan (Lead Proponent / Project Leader)\nCo-Researchers / Proponents: BS Computer Engineering Thesis Group Proponents", bold_prefix="Project Proponents: ")
    p_cv = doc.add_paragraph()
    p_cv.paragraph_format.space_after = Pt(4)
    r_cv = p_cv.add_run("*Please attach curriculum vitae (Appendix H)")
    r_cv.font.italic = True
    r_cv.font.size = Pt(9)

    # ----------------------------------------------------
    # (3) Program/Project Co-proponent and Research Assistant/s
    # ----------------------------------------------------
    add_section_header("(3) Program/Project Co-proponent and Research Assistant/s")
    add_body_p("None. The study is conducted by the Project Proponents, bona fide Bachelor of Science in Computer Engineering students of the Polytechnic University of the Philippines, under the direct supervision and guidance of the Program Leader / Research Adviser.")

    # ----------------------------------------------------
    # (4) Program/Project Proponent’s Department/College/Office
    # ----------------------------------------------------
    add_section_header("(4) Program/Project Proponent’s Department/College/Office")
    add_body_p("Bachelor of Science in Computer Engineering, Department of Computer Engineering", bold_prefix="Program: ")
    add_body_p("College of Engineering, Polytechnic University of the Philippines, Sta. Mesa, Manila", bold_prefix="College: ")

    # ----------------------------------------------------
    # (5) Background and Significance
    # ----------------------------------------------------
    add_section_header("(5) Background and Significance")
    add_body_p(
        "Public Utility Jeepneys (PUJs) constitute the primary intermediate paratransit mode in urban transit across Metro Manila, "
        "providing affordable point-to-point mobility along secondary arterial corridors connecting residential communities to major multimodal transit interchanges. "
        "Along high-density routes such as the 9.2-kilometer Malinta (Valenzuela City) to Novaliches (Quezon City) corridor via General Luis Street, "
        "paratransit operations suffer from profound information asymmetry between transport operators, drivers, and daily commuters. "
        "Commuters routinely experience unpredictable waiting times, lack visibility into approaching vehicle locations and available seating capacities, "
        "and frequently face overcrowded or completely full vehicles during peak travel windows."
    )
    add_body_p(
        "Currently, operations within the partner transport service entity—the Malinta-Novaliches Transport Service Cooperative (MAVANODA)—rely exclusively on manual, "
        "decentralized, and uncoordinated practices. Dispatchers at terminal stations record departures on physical paper clipboards with no continuous location tracking. "
        "Drivers have no advance visibility into roadside passenger demand along the route, relying solely on visual searches for hand waves while navigating heavy traffic. "
        "Similarly, passenger loads are estimated visually without automated counting or digitized audit records. This unmonitored workflow leads to terminal bunching, "
        "prolonged roadside passenger queues, revenue leakage, and severe travel anxiety for daily commuters."
    )
    add_body_p(
        "To address these operational deficits, this study develops and evaluates FLOWJEEP, an integrated Internet of Things (IoT) and machine learning (ML) system "
        "designed specifically for traditional and modernized paratransit fleets. The system integrates: (1) a ruggedized On-Board Vehicle Unit consisting of a u-blox NEO-6M GPS receiver, "
        "dual E18-D80NK active infrared (IR) directional sensors at the doorway threshold, an OmniVision OV3660 camera snapshot module, an ESP32 microcontroller, and a Luat Air780E LTE Cat-1 "
        "cellular modem transmitting lightweight telemetry over MQTT/TLS (Port 8883); (2) a Cloud Synchronization Relay daemon interfacing atomically with the Firebase Realtime Database; "
        "(3) a Python/Flask AI Backend implementing YOLOv8n object detection to count passengers in doorway snapshot frames (with directionality enforced by the IR beam trip sequence) "
        "and an 11-feature scikit-learn Random Forest regression model to predict passenger load percentage across 6 standardized daily dispatch periods using cyclical time, "
        "weather parameters, and historical corridor ridership moving averages; and (4) dual client viewports, including a high-contrast Commuter Mobile Application (built in React 19/TypeScript, "
        "packaged with Capacitor for Android, and accessible via responsive web on iOS) with real-time map tracking and an 'I'm Waiting' hail pin feed, and a web-based Fleet Operator Portal "
        "for cooperative dispatch management."
    )
    add_body_p(
        "The expected output is a fully functional, field-tested paratransit IoT hardware prototype and client software platform evaluated across both technical engineering benchmarks "
        "and user acceptability standards (ISO/IEC 25010:2023). MAVANODA cooperative officers, dispatchers, drivers, and the commuting public along the Malinta–Novaliches corridor directly "
        "benefit from reduced waiting uncertainty, optimized vehicle headway, and transparent real-time seating availability. The study involves no invasive physical procedures, "
        "administers no clinical or medical interventions, and poses minimal ethical risk. All passenger counting is conducted anonymously at the vehicle doorway without facial recognition "
        "or biometric identity storage, upholding the highest standards of commuter privacy under the Data Privacy Act of 2012 (Republic Act No. 10173)."
    )

    # ----------------------------------------------------
    # (6) Objectives and Research Questions
    # ----------------------------------------------------
    add_section_header("(6) Objectives and Research Questions")
    add_body_p("General Objective", bold_prefix="")
    add_body_p("To design, develop, and evaluate FlowJeep, an IoT-enabled and machine learning-based real-time jeepney tracking, automated passenger counting, and load prediction system with commuter demand mapping along the Malinta–Novaliches route for the MAVANODA transport cooperative.")

    add_body_p("Research Questions", bold_prefix="")
    add_body_p("1. What is the status of paratransit fleet monitoring and passenger demand management at MAVANODA along the Malinta–Novaliches route with respect to current operational procedures, specifically:", indent=0)
    add_body_p("1.1. existing vehicle dispatch and trip recording procedures;", indent=1)
    add_body_p("1.2. technologies, communication channels, and tools currently utilized; and", indent=1)
    add_body_p("1.3. operational constraints, headway irregularity, and information asymmetry experienced by drivers, dispatchers, and commuters?", indent=1)

    add_body_p("2. What are the developmental stages and architecture of the FlowJeep system for the MAVANODA paratransit fleet, following the Agile engineering methodology?", indent=0)
    add_body_p("2.1. On-board vehicle hardware sensing, edge processing, and directional IR-camera triggering;", indent=1)
    add_body_p("2.2. Secure cellular telemetry ingestion and cloud database synchronization via MQTT and Firebase RTDB;", indent=1)
    add_body_p("2.3. Backend AI microservices implementing YOLOv8n doorway count fusion and 11-feature Random Forest passenger load prediction; and", indent=1)
    add_body_p("2.4. Cross-platform commuter mobile application (Capacitor/Android & iOS web) and web-based fleet operator portal?", indent=1)

    add_body_p("3. What is the level of acceptability of the developed FlowJeep system based on the ISO/IEC 25010:2023 software product quality model in terms of:", indent=0)
    add_body_p("3.1. Functional Suitability;", indent=1)
    add_body_p("3.2. Performance Efficiency;", indent=1)
    add_body_p("3.3. Usability;", indent=1)
    add_body_p("3.4. Reliability; and", indent=1)
    add_body_p("3.5. Security?", indent=1)

    add_body_p("4. How do the integrated hardware and machine learning components of FlowJeep perform under operational field conditions along the Malinta–Novaliches corridor in terms of:", indent=0)
    add_body_p("4.1. GPS spatial localization accuracy and coordinate error distance against surveyed geodetic ground truth (Haversine metric);", indent=1)
    add_body_p("4.2. Automated passenger counting accuracy (comparing standalone IR, IR-directed YOLOv8n vision fusion, and ground-truth human observer counts);", indent=1)
    add_body_p("4.3. Machine learning passenger load prediction accuracy (RMSE, MAE, and R² of the 11-feature Random Forest model across standardized dispatch windows); and", indent=1)
    add_body_p("4.4. Cellular telemetry uplink latency and packet delivery success rate over the Luat Air780E LTE Cat-1 connection?", indent=1)

    # ----------------------------------------------------
    # (7) Materials and Methods
    # ----------------------------------------------------
    add_section_header("(7) Materials and Methods")
    add_subsection_header("A. Study Design")
    add_body_p("Definitions / Study Design", bold_prefix="")
    add_body_p(
        "The study utilizes a developmental (applied) engineering research design coupled with descriptive and inferential quantitative evaluation. "
        "The FlowJeep hardware and software components are built through iterative Agile sprints, deployed aboard operational PUJ units of MAVANODA, "
        "and evaluated through empirical field measurement alongside user acceptability assessment. Key terms: Paratransit (informal, flexible intermediate public transit); "
        "Directional IR Triggering (sequential photoelectric beam break determining entry vs. exit transit); Vision Fusion (YOLOv8n doorway snapshot passenger counting "
        "quantified by IR direction); Passenger Load (instantaneous running occupancy percentage of the 16-passenger jeepney capacity); Commuter Demand Mapping "
        "(geographic visualization of real-time passenger hail markers and historical corridor boarding hot spots); MAVANODA (Malinta-Novaliches Transport Service Cooperative)."
    )

    add_body_p("Prospective / Retrospective", bold_prefix="")
    add_body_p(
        "Both. Field trials, GPS geodetic logging, automated passenger counting measurements, cellular telemetry latency benchmarks, user interviews, "
        "and the ISO/IEC 25010:2023 evaluation survey are prospective. The review of MAVANODA's historical dispatch sheets, terminal departure records, "
        "corridor passenger turnover estimates, and historical meteorological data for model training is retrospective."
    )

    add_body_p("Number of Centers, Randomization, Blinding", bold_prefix="")
    add_body_p(
        "One center: the operational route and terminal facilities of the MAVANODA transport cooperative spanning the 9.2-km Malinta–Novaliches corridor "
        "(Valenzuela City Terminal to Novaliches Bayan Terminal, Quezon City). There is no randomization, no blinding, no placebo, and no control group, "
        "as the research evaluates an applied technological prototype across technical accuracy standards and human-centered software acceptability."
    )

    add_body_p("Period of Enrollment and Informed Consent", bold_prefix="")
    add_body_p(
        "Participants are enrolled following formal PUP UREC approval and written administrative authorization from MAVANODA cooperative management. "
        "Pre-development stakeholder interviews are conducted during the initial requirements phase. Operational field trials aboard instrumented PUJ units "
        "run for four (4) weeks along the corridor, immediately followed by the administration of the ISO/IEC 25010:2023 software evaluation questionnaire. "
        "Written informed consent is obtained from all drivers, dispatchers, and commuter evaluators prior to interview and system testing."
    )

    add_body_p("Study Device / Intervention", bold_prefix="")
    add_body_p(
        "The technological intervention consists of the FlowJeep system: (1) On-Board Hardware Unit securely mounted in a custom 3D-printed flame-retardant PETG enclosure "
        "above the passenger entrance, wired to the vehicle 12V electrical system through a 3A blade fuse, TVS diode, and XL4015 5A buck converter; (2) Dual E18-D80NK photoelectric "
        "sensors and an OmniVision OV3660 camera capturing doorway crossing events; (3) Luat Air780E LTE Cat-1 cellular module transmitting telemetry via MQTT/TLS; "
        "(4) Cloud Relay Bridge and Firebase RTDB; (5) Python/Flask AI Backend running YOLOv8n count fusion and 11-feature Random Forest occupancy forecasting; "
        "(6) Cross-platform Commuter Mobile Application (Capacitor/Android & iOS web); and (7) Web-Based Fleet Operator Portal. No invasive physical procedure, "
        "medical apparatus, or pharmaceutical substance is involved; vehicle mechanical systems remain completely unaltered."
    )

    add_body_p("Sampling", bold_prefix="")
    add_body_p(
        "Purposive sampling and total enumeration are applied for cooperative personnel: all active MAVANODA terminal dispatchers (n=4), administrative officers (n=2), "
        "and designated PUJ test drivers (n=6) operating along the corridor who provide informed consent are included. For commuter evaluation, purposive sampling "
        "is utilized to recruit daily commuters (n=30 to n=50) who travel the Malinta–Novaliches route regularly and actively test the mobile application during the operational trial."
    )

    add_body_p("Instruments", bold_prefix="")
    add_bullet(" Appendix A: Open-ended questions assessing current dispatch recording, headway management, communication tools, and operational pain points.", bold_prefix="Structured Stakeholder Interview Guide -")
    add_bullet(" Appendix B: Standardized log sheet for enumerating vehicle arrival/departure times, terminal queuing durations, and baseline manual passenger counts.", bold_prefix="Documentary Review & Dispatch Observation Checklist -")
    add_bullet(" Appendix C: 25 statements rated on a 5-point Likert scale (5 = Highly Acceptable to 1 = Not Acceptable) evaluating Functional Suitability, Performance Efficiency, Usability, Reliability, and Security, supplemented by open-ended feedback.", bold_prefix="ISO/IEC 25010:2023 Software Quality Evaluation Questionnaire -")
    add_bullet(" Appendix D: Structured logging protocols for recording synchronized timestamped GPS fixes, ground-truth physical surveyor passenger tallies, dual-IR trigger logs, vision inference counts, ML load predictions, and cellular packet latency.", bold_prefix="Hardware & Sensor Field Performance Log Sheet -")
    add_bullet(" Appendix E: Validation matrix completed by an independent panel of three (3) experts in Computer Engineering, Embedded Systems/IoT, and Research Statistics.", bold_prefix="Instrument Validation Form -")

    add_body_p("Endpoints", bold_prefix="")
    add_bullet("Comprehensive empirical characterization of existing MAVANODA paratransit dispatching practices and operational bottlenecks;")
    add_bullet("ISO/IEC 25010:2023 weighted mean acceptability scores per software quality characteristic and overall composite rating;")
    add_bullet("Mean GPS localization geodetic error distance (< 13.0 m acceptance threshold under Haversine metric);")
    add_bullet("Automated passenger counting accuracy percentage (> 90.0% directional transit accuracy for IR-vision fusion vs. ground truth);")
    add_bullet("Machine learning load prediction error metrics (RMSE, MAE, and R² ≥ 0.50 under corridor field conditions); and")
    add_bullet("Cellular telemetry round-trip latency (< 2,500 ms) and packet transmission reliability (≥ 90.0% packet delivery).")

    add_subsection_header("B. Study Population")
    add_body_p("Participants", bold_prefix="")
    add_body_p(
        "The study population comprises: (1) MAVANODA cooperative personnel directly involved in corridor paratransit operations, including 6 PUJ drivers, "
        "4 terminal dispatchers, and 2 administrative managers; and (2) regular daily commuters (estimated n = 40) who commute along General Luis Street between Malinta "
        "and Novaliches Bayan. Demographic variables such as age and sex are recorded solely for descriptive profiling; no health status, medical history, or clinical attributes are collected."
    )
    add_body_p("Inclusion Criteria", bold_prefix="")
    add_bullet("Aged 18 years or older at the time of enrollment;")
    add_bullet("For transport personnel: officially licensed PUJ driver, terminal dispatcher, or cooperative officer of MAVANODA operating along the Malinta–Novaliches route;")
    add_bullet("For commuters: regular passenger commuting along the Malinta–Novaliches corridor at least 3 days per week who owns or operates an Android or iOS smartphone;")
    add_bullet("Used the FlowJeep mobile application or interacted with the on-board unit during the operational trial period; and")
    add_bullet("Willing to participate voluntarily and capable of providing signed written informed consent.")

    add_body_p("Exclusion Criteria", bold_prefix="")
    add_bullet("Individuals below 18 years of age;")
    add_bullet("Individuals who decline or withdraw informed consent at any stage of the study;")
    add_bullet("For the software questionnaire: individuals who did not interact with or evaluate the system during the operational trial; and")
    add_bullet("Commuters who do not travel along the specified Malinta–Novaliches operational route.")

    add_body_p("Experimental Group vs. Control Group", bold_prefix="")
    add_body_p("Not applicable. All participants evaluate the single implemented FlowJeep prototype platform in an authentic operational environment; no human control group or clinical placebo is involved.")

    add_subsection_header("C. Assessment of Resources")
    add_body_p("The project investigators ensure that the study:", bold_prefix="")
    add_bullet(" MAVANODA cooperative leadership has granted formal administrative permission to instrument designated PUJs and engage drivers and dispatchers. Operational trials and interviews are scheduled during off-peak windows to prevent disruption of commercial operations.", bold_prefix="Has sufficient access to the study population:")
    add_bullet(" The development, hardware bench calibration, field trials, and evaluation follow the approved PUP BSCpE academic thesis timeline across scheduled Agile sprints.", bold_prefix="Has sufficient time:")
    add_bullet(" The student researchers are trained in computer engineering, embedded C/C++ firmware, Python backend development, mobile programming, and statistical analysis. The Research Adviser provides methodological oversight and reviews all data protocols.", bold_prefix="Has adequately qualified staff:")
    add_bullet(" Research laboratories at the PUP Department of Computer Engineering provide soldering, oscilloscopes, and testing benches; field testing utilizes MAVANODA commercial PUJ units; cloud hosting utilizes Google Firebase and secure cloud server infrastructure.", bold_prefix="Has adequate facilities:")
    add_bullet(" The research team will undergo complete ethics briefing with the Research Adviser prior to field deployment, strictly complying with the Data Privacy Act of 2012 (RA 10173), non-distraction safety protocols, and informed consent standards.", bold_prefix="Staff are adequately trained:")

    add_subsection_header("D. Study Procedures")
    add_body_p("Recruitment", bold_prefix="")
    add_body_p(
        "MAVANODA management provides a roster of eligible drivers and terminal dispatchers. The student researchers conduct direct, non-coercive orientations "
        "in private terminal areas. Management is not informed of individual participation decisions. Commuters are recruited through voluntary informational flyers "
        "and QR-code invitations posted at the Malinta and Novaliches terminals, leading to a digital informed consent portal."
    )

    # Study Activities Table
    act_table = doc.add_table(rows=1, cols=4)
    act_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    act_table.autofit = False
    act_widths = [Inches(1.5), Inches(1.4), Inches(2.7), Inches(1.0)]

    hdr_cells = act_table.rows[0].cells
    hdr_titles = ["Activity", "Participants", "What happens", "Duration"]
    for i, title in enumerate(hdr_titles):
        hdr_cells[i].width = act_widths[i]
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.font.bold = True
        run.font.size = Pt(9.5)
        set_cell_shading(hdr_cells[i], "F1F5F9")
        set_cell_margins(hdr_cells[i], 60, 60, 60, 60)

    activities = [
        ("1. Briefing & Informed Consent", "Drivers, dispatchers, commuters", "Presentation of study objectives, rights, privacy safeguards; signing of written consent form.", "15–20 min"),
        ("2. Stakeholder Interviews", "Cooperative officers, dispatchers, drivers", "Structured interview regarding current dispatching methods, communication tools, and headway delays.", "30–45 min"),
        ("3. Hardware Installation & Bench Test", "None (researchers & mechanics)", "Secure, fused installation of on-board units aboard 2 designated PUJs; bench testing of sensors.", "1–2 days"),
        ("4. System Orientation", "Trial drivers, dispatchers, commuters", "Demonstration of the FlowJeep mobile application, driver glanceable view, and operator dashboard.", "30 min"),
        ("5. Operational Field Trial", "Participating PUJ drivers & commuters", "Live vehicle tracking, IR-vision passenger counting, ML load forecasting, and 'I'm Waiting' hail testing.", "4 weeks"),
        ("6. Software Evaluation Survey", "All trial participants (drivers, staff, commuters)", "Administration of the 25-item ISO/IEC 25010:2023 evaluation questionnaire in printed or digital form.", "10–15 min")
    ]

    for act, part, desc, dur in activities:
        r_cells = act_table.add_row().cells
        for i, text in enumerate([act, part, desc, dur]):
            r_cells[i].width = act_widths[i]
            p = r_cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            if i in [0, 1, 3]:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(text)
            run.font.size = Pt(9)
            set_cell_margins(r_cells[i], 50, 50, 50, 50)

    set_table_borders(act_table, color="D3D3D3", sz="4")

    # Spacer
    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(4)

    add_body_p("Survey Administration", bold_prefix="")
    add_body_p(
        "The ISO/IEC 25010:2023 software evaluation instrument is researcher-developed and grounded in the international standard product quality model. "
        "Questionnaires are administered individually in printed form (enclosed in sealed return envelopes) or via secure university-hosted digital forms. "
        "Questionnaires utilize anonymized respondent codes (e.g., 'Driver-01', 'Commuter-05'); no names appear on completed survey forms. "
        "Supervisors and cooperative managers are excluded from survey collection areas to guarantee confidentiality."
    )

    add_body_p("Use of Existing Records", bold_prefix="")
    add_body_p(
        "Historical paper logbooks, dispatch sheets, and terminal manifests of MAVANODA are accessed under written cooperative authorization. "
        "Only aggregate trip timings, dispatch headway, and approximate passenger turnover figures are extracted. No personal driver identifying details, "
        "driver license numbers, or financial earnings records are transcribed. Historical OpenWeatherMap meteorological logs are retrieved via public APIs."
    )

    add_subsection_header("E. Data Collection")
    add_bullet(" Role, experience in transport operations, dispatch workflows, headway bottlenecks, and communication practices. Audio recorded only with explicit consent.", bold_prefix="Stakeholder Interview Data:")
    add_bullet(" Daily terminal departures, headway intervals, vehicle plate numbers, and baseline manual passenger counts.", bold_prefix="Operational Dispatch Records:")
    add_bullet(" NMEA 0183 GPS coordinate strings, timestamped dual-IR beam interruption events, JPEG doorway snapshots, and MQTT transmission timestamps.", bold_prefix="Vehicle IoT Telemetry & Edge Data:")
    add_bullet(" Synchronized ground-truth passenger boarding/alighting counts recorded by trained student observers aboard trial PUJs.", bold_prefix="Ground-Truth Field Verification Data:")
    add_bullet(" Numerical 5-point Likert ratings across the five ISO/IEC 25010:2023 quality characteristics, device types, usage frequencies, and open-ended feedback.", bold_prefix="Software Quality Questionnaire Data:")
    add_bullet(" Root Mean Square Error (RMSE), Mean Absolute Error (MAE), coefficient of determination (R²), and latency log files.", bold_prefix="Model Performance & Empirical Evaluation Data:")

    add_body_p("Reliability and Validity of the Instruments", bold_prefix="")
    add_body_p(
        "Content validity of the interview guides and ISO/IEC 25010:2023 survey questionnaire is established through evaluation by a panel of three (3) subject matter experts "
        "(in computer engineering, embedded systems/IoT, and research statistics) using the standardized PUP Instrument Validation Form (Appendix E). "
        "The questionnaire is pilot-tested with five (5) non-participant commuters to verify clarity, language comprehensibility, and completion duration. "
        "Internal consistency reliability is measured using Cronbach's alpha across all five quality dimensions (Functional Suitability, Performance Efficiency, "
        "Usability, Reliability, Security), with an established benchmark of α ≥ 0.70 indicating robust psychometric reliability. Sensor and model evaluation relies on deterministic, "
        "objective mathematical metrics (Haversine formula, confusion matrices, RMSE/MAE/R²) independent of subjective observer bias."
    )

    add_subsection_header("F. Data Analysis")
    add_body_p("Sample Size Considerations", bold_prefix="")
    add_body_p(
        "Total enumeration is conducted for cooperative operations personnel (n = 12 total: 6 drivers, 4 dispatchers, 2 officers), providing complete organizational representation. "
        "For commuter acceptability evaluation, a target sample of n = 40 regular passengers along the corridor provides adequate statistical power for descriptive software quality "
        "characterization without inflating respondent burden. For technical performance benchmarks, continuous sensor logging over 4 weeks across 2 instrumented PUJs yields "
        "thousands of timestamped GPS coordinate fixes, over 500 discrete passenger doorway transition events, and over 1,200 telemetry packet transmissions."
    )

    add_body_p("Justification of the Sampling Procedure", bold_prefix="")
    add_body_p(
        "Total enumeration of terminal staff captures all operational roles across both terminal nodes (Malinta and Novaliches). Purposive sampling of regular daily commuters "
        "ensures that respondents possess direct, authentic familiarity with General Luis corridor traffic patterns and can meaningfully evaluate the utility of live vehicle tracking and hail pins."
    )

    add_body_p("Statistical Methodology", bold_prefix="")
    add_bullet(" Interview transcripts are analyzed using qualitative thematic analysis; dispatch record indicators are summarized via frequency counts, percentages, and mean headway intervals.", bold_prefix="Research Question 1 (Operational Status):")
    add_bullet(" System architecture and hardware integration are documented through engineering block diagrams, operational flowcharts, circuit schematics, and component inventories.", bold_prefix="Research Question 2 (Agile Development Stages):")
    add_bullet(" Frequency and percentage distributions describe the respondent profile. Weighted mean ratings are calculated for each ISO/IEC 25010:2023 criterion and interpreted using the standardized PUP 5-point verbal scale: 4.21–5.00 (Highly Acceptable), 3.41–4.20 (Acceptable), 2.61–3.40 (Moderately Acceptable), 1.81–2.60 (Slightly Acceptable), and 1.00–1.80 (Not Acceptable). Cronbach's alpha verifies internal consistency.", bold_prefix="Research Question 3 (Software Acceptability):")
    add_bullet(" Technical empirical data are evaluated using rigorous statistical tests: (a) Haversine geodetic error distances are assessed against the 13.0 m urban threshold using a one-sample t-test (or Wilcoxon signed-rank test following Shapiro-Wilk normality testing); (b) Automated passenger counting accuracy is compared across standalone IR, IR-directed YOLOv8n vision fusion, and ground-truth observer counts using Repeated Measures ANOVA (or Friedman test if non-normal); (c) Random Forest load prediction accuracy is evaluated via RMSE, MAE, and coefficient of determination (R²); and (d) Telemetry latency is summarized via mean, median, 95th percentile latency, and packet success percentage.", bold_prefix="Research Question 4 (Technical Component Performance):")

    # ----------------------------------------------------
    # (8) Safety and Monitoring Plan
    # ----------------------------------------------------
    add_section_header("(8) Safety and Monitoring Plan")
    add_body_p(
        "The study involves minimal risk. Primary safety considerations involve the physical integrity of vehicle electrical systems during hardware installation "
        "and the strict confidentiality of stakeholder responses and passenger spatial data."
    )
    add_bullet(" Hardware installations are inspected prior to road trials by an automotive technician. The unit is powered exclusively through a dedicated 3A inline blade fuse, reverse polarity protection diode (1N5408), and 1.5KE27CA TVS transient suppression diode, drawing less than 0.8A from the vehicle's 12V alternator. Enclosures are secured with vibration-damping silicone mounts outside the passenger ingress pathway, ensuring zero physical hazard or vehicular operational disruption.", bold_prefix="Physical & Electrical Safety Monitoring:")
    add_bullet(" The student researchers inspect all collected datasets immediately following recording to ensure no personally identifiable information (PII) is captured. The Research Adviser conducts bi-weekly audits of data repositories.", bold_prefix="Protocol Monitoring:")
    add_bullet(" All digital interview transcripts, sensor logs, and survey encodings are stored in an AES-256 encrypted, password-protected directory on the lead researcher's primary machine, with encrypted offsite backups maintained in an enterprise university Google Workspace drive. Signed informed consent forms and physical survey sheets are archived in a locked filing cabinet in the PUP Department of Computer Engineering.", bold_prefix="Data Storage:")
    add_bullet(" Access to raw survey responses and interview transcripts is restricted strictly to the student proponents and the Research Adviser. MAVANODA management receives only anonymized, aggregated operational summaries.", bold_prefix="Access Control:")
    add_bullet(" Study records, sensor logs, and survey forms will be retained for three (3) years following thesis defense, in strict accordance with PUP UREC policy. Audio recordings are permanently deleted immediately upon transcript verification.", bold_prefix="Retention:")
    add_bullet(" Upon expiration of the three-year retention mandate, digital data volumes will be securely wiped using Department of Defense (DoD 5220.22-M) sanitization standards, and physical paper forms will be shredded.", bold_prefix="Secure Destruction:")

    # ----------------------------------------------------
    # (9) Limitations
    # ----------------------------------------------------
    add_section_header("(9) Limitations")
    add_bullet("Geographic & Route Confinement: The study is conducted exclusively along the 9.2-kilometer Malinta–Novaliches route operated by MAVANODA. Findings may not generalize directly to provincial routes or non-arterial paratransit corridors.")
    add_bullet("Fleet Sample Size: Prototype hardware is deployed aboard two (2) instrumented PUJ units due to budget constraints, serving as an operational proof-of-concept rather than an all-fleet deployment.")
    add_bullet("Cellular Coverage Dependency: Telemetry relies on commercial 4G LTE coverage via the Luat Air780E Cat-1 module. Signal degradation in dense urban canyons or severe weather may introduce packet transmission delays.")
    add_bullet("Electrical Power Interruption: The prototype draws power directly from the PUJ battery/alternator without an internal backup battery; when the driver switches off the ignition at terminal layovers, live telemetry halts.")
    add_bullet("Environmental & Optical Constraints: Rapid ambient lighting shifts (e.g., direct sunset glare, nighttime dimming) and extreme crowd surges at terminal nodes may affect camera exposure and optical counting precision.")

    # ----------------------------------------------------
    # (10) Ethical Considerations
    # ----------------------------------------------------
    add_section_header("(10) Ethical Considerations")
    add_subsection_header("A. Informed Consent")
    add_body_p("1. Informed consent process", bold_prefix="")
    add_body_p("a) Circumstances: Consent is obtained in person in private terminal areas or campus offices, outside the presence of cooperative supervisors and managers, prior to interviews, field trials, or survey administration.")
    add_body_p("b) Documentation: Participants sign a written Informed Consent Form (Appendices A and C). A distinct checkbox explicitly authorizes optional audio recording during interviews. Each participant retains an identical signed copy.")
    add_body_p("c) Vulnerable populations: No vulnerable populations (minors, prisoners, pregnant women, or mentally incapacitated persons) are recruited. Transport drivers and dispatchers are recognized as being in an employment dependency relationship; protective measures against coercion are strictly enforced.")
    add_body_p("d) Minimizing coercion: Researchers (not MAVANODA managers) personally invite participants. Management is completely blinded to who agrees, declines, or withdraws. Participants are explicitly informed in Filipino and English that participation has zero impact on route assignments, employment status, or cooperative membership, and that they may withdraw at any time without penalty.")
    add_body_p("e) Who obtains consent: The student researchers under the supervision of the Research Adviser.")
    add_body_p("f) When approached: During scheduled rest layovers and pre-arranged campus visits, ensuring zero disruption to commercial driving shifts.")
    add_body_p("g) Ensuring understanding: Study procedures and participant rights are communicated in plain Filipino or English based on individual preference. Participants restate the key voluntary terms prior to signing.")
    add_body_p("2. No waiver or alteration of informed consent is requested.")

    add_subsection_header("B. Risks and Side Effects")
    add_body_p("1. Potential risks", bold_prefix="")
    add_body_p("There are no medical, pharmacological, or physical safety risks. Physical driving procedures remain unchanged. The primary potential risks are social and psychological: transport workers may fear that sharing honest feedback regarding dispatching or headway could invite administrative criticism. In addition, driver distraction while operating vehicles must be completely avoided.")
    add_body_p("a) Severity and likelihood: Low severity and low likelihood.")
    add_body_p("b) Protection: Driver feedback is strictly anonymized and reported only in aggregate. Mobile interfaces for drivers utilize high-contrast glanceable cards with zero mandatory touch interactions while in motion. Hardware installation is physically isolated from the driver's forward field of view and vehicle controls. If prototype hardware experiences any technical fault, drivers continue standard manual operations with zero operational disruption.")
    add_body_p("c) Unforeseen risks: If any participant experiences discomfort, anxiety, or distraction, the activity is immediately halted and reported to the Research Adviser.")
    add_body_p("d) Time: 15 minutes for consent, 30–45 minutes for interviews, 30 minutes for application orientation, and 10–15 minutes for the evaluation survey. Commuter application testing is integrated into routine daily travel.")
    add_body_p("2. Adverse events", bold_prefix="")
    add_body_p("An adverse event is defined as any breach of confidentiality, unauthorized disclosure of passenger location logs, road safety incident, or workplace dispute resulting from study participation. No adverse events are anticipated. Any untoward occurrence will be reported immediately to the Research Adviser and the PUP UREC within 48 hours, with prompt remedial action taken.")
    add_body_p("3. Compensation for injuries", bold_prefix="")
    add_body_p("Not applicable. The study involves no physical or biomedical procedures beyond normal vehicular transit.")

    add_subsection_header("C. Benefits to Subjects")
    add_body_p(
        "Participating drivers and dispatchers directly benefit from enhanced visibility into real-time passenger demand, reducing unprofitable cruising and headway clustering. "
        "Commuter participants benefit from accurate arrival estimates and seat availability visibility, significantly reducing roadside waiting anxiety. "
        "More broadly, the research contributes an open-source, affordable paratransit IoT modernization model tailored to Philippine public transportation."
    )

    add_subsection_header("D. Costs to Subjects")
    add_body_p("Participants incur zero financial expense. For commuters evaluating the mobile application over cellular data, the research team provides mobile data load reimbursement.")

    add_subsection_header("E. Compensation to Subjects")
    add_body_p("Participation is strictly voluntary. No cash compensation or coercive financial remuneration is provided. Light refreshments are provided during stakeholder interview sessions.")

    add_subsection_header("F. Provisions for Vulnerable Subjects")
    add_body_p("No vulnerable populations are targeted. Because transport workers are employees/members of MAVANODA, workplace coercion protections detailed in Sections A and B are fully enforced.")

    add_subsection_header("G. Subject Privacy and Data Confidentiality")
    add_body_p("1. Privacy of participants: Interviews and questionnaire administrations are conducted privately. Only relevant operational and software feedback is collected; no home addresses, national ID numbers, or financial metrics are recorded.")
    add_body_p("2. Confidentiality of data: All study results will be presented in aggregate or coded format in the thesis defense and scholarly publications. Individual names will never be published.")
    add_body_p("i. Will data be identified? No. Participants receive alphanumeric identification codes (e.g., 'Driver-01', 'Dispatcher-02', 'Commuter-15'). Master decoding keys are stored separately in an encrypted container and destroyed upon study completion.")
    add_body_p("ii. How will data be kept secure? Digital data are stored in AES-256 encrypted drives with multi-factor authentication. Physical records are kept in locked departmental cabinets under RA 10173 regulations.")
    add_body_p("iii. Commuter Camera Privacy & Image Handling: The OV3660 camera is oriented strictly downwards across the doorway threshold to capture passenger transit footprints and torso silhouettes. No facial recognition algorithms are deployed. JPEG snapshots are processed in volatile memory by YOLOv8n to extract numerical passenger counts (+ΔP or -ΔP), after which raw images are permanently purged from edge and cloud buffers.")
    add_body_p("iv. Who will have access? Only the student research proponents and the Research Adviser.")
    add_body_p("3. Plan for record retention and disposal: Maintained for three (3) years post-defense per PUP UREC rules, followed by cryptographic wiping and document shredding.")
    add_body_p("4. Limits to confidentiality: Confidentiality is guaranteed to the maximum extent permitted by Philippine law and university policy.")

    # ----------------------------------------------------
    # (11) Plan for Dissemination of Findings
    # ----------------------------------------------------
    add_section_header("(11) Plan for Dissemination of Findings")
    add_body_p(
        "The findings will be presented during the final thesis oral defense and submitted as a bound manuscript to the Department of Computer Engineering, "
        "College of Engineering, Polytechnic University of the Philippines. A formal technical report and system demonstration will be presented to the board of directors "
        "and membership of the MAVANODA transport service cooperative. The researchers also intend to submit the empirical methodology and performance findings "
        "to a CHED-accredited national research conference or peer-reviewed transportation engineering journal. In all public dissemination, individual participant identities "
        "and vehicle plate numbers remain completely confidential."
    )

    # ----------------------------------------------------
    # (12) References
    # ----------------------------------------------------
    add_section_header("(12) References")
    references = [
        "Department of Transportation [DOTr]. (2017). Department Order No. 2017-011: Omnibus guidelines on the planning and identification of public road transportation services and franchise issuance. Republic of the Philippines.",
        "International Organization for Standardization / International Electrotechnical Commission. (2023). ISO/IEC 25010:2023 Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model. ISO.",
        "Japan International Cooperation Agency [JICA]. (2017). Follow-up survey on roadmap for transport infrastructure development for Greater Capital Region. JICA & National Economic and Development Authority.",
        "Rashvand, S., Gholami, A., & Keyvan-Ekbatani, M. (2025). Short-term passenger demand forecasting in urban bus transit networks using spatio-temporal machine learning models. Transportation Research Part C: Emerging Technologies, 162, 104598.",
        "Republic Act No. 10173. (2012). Data Privacy Act of 2012. Congress of the Philippines.",
        "TomTom International. (2025). TomTom Traffic Index 2024: Measuring congestion in 387 cities worldwide. TomTom BV.",
        "World Health Organization. (2020). Standards and operational guidance for ethics review of health-related research with human participants. WHO Guidelines Approved by the Guidelines Review Committee."
    ]
    for ref in references:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        p_ref.paragraph_format.space_after = Pt(3)
        p_ref.add_run(ref)

    # ----------------------------------------------------
    # (13) Appendices
    # ----------------------------------------------------
    add_section_header("(13) Appendices")
    appendices = [
        "Appendix A – Structured Stakeholder Interview Guide, with Interview Informed Consent Form",
        "Appendix B – Documentary Review and Dispatch Observation Checklist",
        "Appendix C – ISO/IEC 25010:2023 Software Quality Evaluation Questionnaire, with Letter to Respondent and Informed Consent",
        "Appendix D – Hardware, Sensor, and Machine Learning Performance Evaluation Log Sheet",
        "Appendix E – Instrument Validation Form (Expert Panel)",
        "Appendix F – Letter of Permission and Partnership Endorsement from MAVANODA Transport Service Cooperative",
        "Appendix G – Curriculum Vitae of the Proponents"
    ]
    for app in appendices:
        add_bullet(app)

    # Spacer
    doc.add_paragraph().paragraph_format.space_before = Pt(6)

    # ----------------------------------------------------
    # (14) & (15) Signatures Table
    # ----------------------------------------------------
    sig_table = doc.add_table(rows=4, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False

    sig_widths = [Inches(3.3), Inches(3.3)]
    for r in sig_table.rows:
        r.cells[0].width = sig_widths[0]
        r.cells[1].width = sig_widths[1]

    # Row 0: Headers
    r0 = sig_table.rows[0]
    r0.cells[0].paragraphs[0].add_run("(14) Prepared by :").font.bold = True
    r0.cells[1].paragraphs[0].add_run("(15) Endorsed by:").font.bold = True
    set_cell_shading(r0.cells[0], "F8FAFC")
    set_cell_shading(r0.cells[1], "F8FAFC")

    # Row 1: Signature Placeholder
    r1 = sig_table.rows[1]
    p_s1 = r1.cells[0].paragraphs[0]
    p_s1.add_run("Signature:\n\n\n_________________________________")
    p_s2 = r1.cells[1].paragraphs[0]
    p_s2.add_run("Signature:\n\n\n_________________________________")

    # Row 2: Name & Role
    r2 = sig_table.rows[2]
    p_n1 = r2.cells[0].paragraphs[0]
    run_n1 = p_n1.add_run("ALDRIAN P. CABACCAN\n(Lead Researcher / Project Proponent)")
    run_n1.font.bold = True
    p_n2 = r2.cells[1].paragraphs[0]
    run_n2 = p_n2.add_run("DR. ARVIN R. DE LA CRUZ\n(Research Adviser / Program Leader)")
    run_n2.font.bold = True

    # Row 3: Designation & Date
    r3 = sig_table.rows[3]
    r3.cells[0].paragraphs[0].add_run("Designation: BS Computer Engineering Researcher\nDate: October 2026")
    r3.cells[1].paragraphs[0].add_run("Designation: Thesis Research Adviser, Dept. of Computer Engineering\nDate: October 2026")

    for row in sig_table.rows:
        for c in row.cells:
            set_cell_margins(c, 60, 60, 60, 60)

    set_table_borders(sig_table, color="000000", sz="6")

    doc.save(output_path)
    print(f"Successfully generated UREC Form No. 10 at: {output_path}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    manuscripts_dir = os.path.abspath(os.path.join(script_dir, "..", "manuscripts"))
    os.makedirs(manuscripts_dir, exist_ok=True)
    out_path = os.path.join(manuscripts_dir, "FLOWJEEP_UREC_Form_10_Research_Protocol.docx")
    build_urec_protocol(out_path)
