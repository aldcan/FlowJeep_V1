# -*- coding: utf-8 -*-
"""
Script to generate the fully revised Chapter 3 of the FlowJeep thesis as a Word document (.docx).
Applies academic styling: Times New Roman, 12pt, 1-inch margins, 1.5 line spacing,
embedded publication diagrams (Figure 2 and Figure 3), custom styled tables,
clear headings, and marked revisions.

Revisions reflect:
1. Luat Air780E LTE Cat-1 ONLY (all SIM7600 references removed).
2. Embedded high-resolution diagrams for Figure 2 (Process Flowchart) and Figure 3 (Block Diagram).
3. Realistic and achievable sprint acceptance criteria and statistical benchmarks calibrated to prototype status.
4. Comprehensive statistical tool verification (Haversine, Shapiro-Wilk, Wilcoxon, Repeated Measures ANOVA, Friedman, Pearson/Spearman, Proportion z-test).
5. Exact hardware components from verified EasyEDA BOM (Air780E, ESP32, OV3660, NEO-6M, XL4015, 3A fuse, TVS diode, rocker switch).
6. React 19 + TypeScript + Vite packaged via Capacitor for Android (.apk) and responsive web for iOS / development.
7. Focus strictly on Malinta–Novaliches route operated by MAVANODA.
8. Multiple constraints accurately reflecting the actual system state.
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

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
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

def set_table_borders(table, color="CCCCCC", sz="4", val="single"):
    """Sets clean subtle borders for a table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def build_chapter_3_docx(output_path):
    doc = Document()

    # Page setup: Standard Letter, 1-inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(6)

    def add_p(text, bold_prefix="", indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        if indent:
            p.paragraph_format.first_line_indent = Inches(0.5)
        else:
            p.paragraph_format.first_line_indent = Inches(0.0)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)

        if bold_prefix:
            run_b = p.add_run(bold_prefix)
            run_b.font.name = 'Times New Roman'
            run_b.font.size = Pt(12)
            run_b.font.bold = True

        run_t = p.add_run(text)
        run_t.font.name = 'Times New Roman'
        run_t.font.size = Pt(12)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Inches(0.0)
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x80, 0x00, 0x00) # PUP Maroon tone
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Inches(0.0)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        return p

    def add_center_title(line1, line2, line3):
        p1 = doc.add_paragraph()
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_after = Pt(2)
        run1 = p1.add_run(line1)
        run1.font.name = 'Times New Roman'
        run1.font.size = Pt(12)
        run1.font.bold = True

        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.space_before = Pt(6)
        p2.paragraph_format.space_after = Pt(2)
        run2 = p2.add_run(line2)
        run2.font.name = 'Times New Roman'
        run2.font.size = Pt(14)
        run2.font.bold = True

        p3 = doc.add_paragraph()
        p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p3.paragraph_format.line_spacing = 1.15
        p3.paragraph_format.space_after = Pt(16)
        run3 = p3.add_run(line3)
        run3.font.name = 'Times New Roman'
        run3.font.size = Pt(13)
        run3.font.bold = True

    # ------------------ DOCUMENT CONTENT ------------------

    add_center_title("POLYTECHNIC UNIVERSITY OF THE PHILIPPINES", "Chapter 3", "METHODOLOGY")

    add_p(
        "This chapter outlines the research design, process flow chart, description of research instruments used, "
        "material requirements, project flow, and statistical treatment of data to be used in the design, development, "
        "and empirical validation of the FlowJeep paratransit telemetry and demand prediction system."
    )

    add_heading_1("Research Design")
    add_p(
        "This study will adopt an applied and developmental research design. It is applied in that it addresses a concrete "
        "operational problem — the complete absence of real-time commuter information and structured passenger load tracking on Philippine "
        "jeepney routes — and will produce a system intended for direct deployment within that setting. It is developmental in that the primary "
        "output will be a working technological prototype, FlowJeep, which will be designed, built, and evaluated against defined "
        "performance criteria rather than studied as a pre-existing phenomenon. This design classification is appropriate for engineering "
        "systems research wherein the research objective is the construction and empirical validation of a functional artifact under "
        "real-world operating conditions."
    )
    add_p(
        "The study will employ a concurrent mixed methods approach, integrating quantitative and qualitative strands to address different "
        "research questions within the same field evaluation period. The quantitative strand will govern all system performance measurement "
        "and user acceptance evaluation. GPS positional accuracy, passenger counting accuracy, Estimated Time of Arrival (ETA) estimation "
        "accuracy, data transmission latency, and commuter demand marker spatial accuracy will each be expressed as numeric error metrics "
        "computed against verified ground-truth measurements recorded by field observers aboard instrumented vehicles along the Malinta–Novaliches "
        "corridor. User acceptance will be evaluated quantitatively through commuter ratings on Perceived Usefulness (PU) and Perceived "
        "Ease of Use (PEOU), following the Technology Acceptance Model (TAM) framework. The qualitative strand will address the baseline transport "
        "conditions investigated in RQ 1. Structured field observations at terminals and mid-route stops will document commuter waiting behavior, "
        "vehicle loading patterns, and existing operator monitoring practices within their natural operating context, producing descriptive, "
        "condition-grounded findings that numeric performance metrics alone cannot capture."
    )
    add_p(
        "The research will proceed in two sequentially integrated stages. The first will be system development, conducted under the Agile model. "
        "Development will be organized into iterative sprints, each producing a testable increment of the integrated system. Early sprints "
        "will establish the core GPS tracking and cellular data transmission pipeline between the on-board edge unit (powered by an ESP32 microcontroller, "
        "u-blox NEO-6M GPS receiver, and Luat Air780E LTE Cat-1 cellular module) and the cloud relay infrastructure using MQTT over TLS (port 8883), which "
        "bridges incoming telemetry directly to Firebase Realtime Database via a dedicated bridge daemon. Subsequent sprints will layer in the bidirectional infrared "
        "passenger counting module (dual E18-D80NK optical beam state machine), the YOLOv8n computer vision doorway passenger counting pipeline running on the "
        "Python/Flask backend (where the two IR sensors determine movement direction while the camera snapshot determines the passenger count), the 11-feature "
        "Random Forest passenger load regression model incorporating live OpenWeatherMap API meteorological parameters, the OSRM corridor-snapped ETA "
        "computation algorithm, and the commuter demand mapping feature. Commuter and operator frontends are developed using React 19, TypeScript, Vite, "
        "Tailwind CSS, and Leaflet, and are packaged using Capacitor into an installable Android mobile application (.apk), while also remaining accessible as a "
        "responsive mobile web application for iOS devices and local development testing. Each sprint will conclude with integration testing and a "
        "functional review against the requirements defined in RQ 2. This iterative structure accommodates the hardware-software co-design nature of the "
        "platform, where embedded sensor behavior under live Metro Manila traffic conditions may require physical adjustment between development cycles "
        "before design decisions are locked (Pargaonkar, 2023)."
    )
    add_p(
        "Findings from the qualitative observation strand will directly feed into sprint requirements. Observer-documented vehicle arrival "
        "intervals, peak-hour boarding density, and driver communication practices collected during field observation sessions will inform "
        "the threshold values and feature configurations applied in subsequent development cycles. This sequential integration — qualitative "
        "findings informing development inputs, and quantitative metrics from field trials determining system effectiveness — reflects the convergent "
        "mixed methods structure appropriate for applied engineering research."
    )
    add_p(
        "The second stage will be system evaluation. The evaluation will apply five quality characteristics from the ISO/IEC 25010:2023 Software "
        "Product Quality Model — Functional Suitability, Performance Efficiency, Usability, Reliability, and Security — as the measurement "
        "framework for RQs 3 and 4. Each quality characteristic will map to specific, measurable system outputs: sensor fusion passenger counts "
        "against field-observer ground truth for Functional Suitability; YOLOv8n inference latency, cellular transmission delay, and Random Forest "
        "response time for Performance Efficiency; MQTT-to-Firebase session uptime and automatic reconnection rate for Reliability; data-in-transit "
        "TLS encryption, authenticated database access, and Data Privacy Act compliance verification for Security; and TAM-based Perceived "
        "Usefulness and Perceived Ease of Use scores for Usability. RQ 1 findings, derived from the qualitative observation strand, will establish "
        "the pre-deployment baseline against which the system's operational impact will be interpreted."
    )

    add_heading_1("Flowchart of Research Design / Process Flowchart")
    p_fig2 = doc.add_paragraph()
    p_fig2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_f2 = p_fig2.add_run("Figure 2. Process Flowchart of the System")
    run_f2.font.bold = True
    run_f2.font.italic = True

    # Embed Figure 2 Image
    fig2_candidates = [
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "figure2_process_flowchart.png"),
        "figure2_process_flowchart.png"
    ]
    fig2_path = next((p for p in fig2_candidates if os.path.exists(p)), None)
    if fig2_path:
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(4)
        p_img2.paragraph_format.space_after = Pt(8)
        run_img2 = p_img2.add_run()
        run_img2.add_picture(fig2_path, width=Inches(6.0))

    add_p(
        "The research will proceed through eight sequential phases that integrate field-grounded problem documentation, iterative Agile development, "
        "field deployment, and concurrent mixed-methods evaluation, as illustrated in Figure 2. Phases 1 through 4 constitute the preparatory and "
        "development foundation. The Agile sprint cycle embedded within Phase 4 organizes the system build into six discrete, testable increments. "
        "Phases 5 through 8 govern integration, field deployment, evaluation, and statistical analysis. Two decision gates — one closing the sprint cycle "
        "and one closing system evaluation — make advancement to each subsequent phase conditional on meeting pre-specified acceptance criteria rather "
        "than schedule completion alone."
    )
    add_p(
        "Phase 1: Field Observation. The research will begin with structured field observation on the Malinta–Novaliches corridor, using a "
        "researcher-administered checklist to document vehicle arrival intervals, peak-hour boarding density, overloading frequency, and commuter "
        "waiting behavior at boarding points. The observation will record the two conditions that Research Question 1 will quantify: the average "
        "waiting time and frequency of overloaded vehicles addressed in RQ 1.1, and the complete absence of real-time vehicle information available "
        "to commuters at loading zones addressed in RQ 1.2. Observation data will also capture driver communication practices and fleet dispatch "
        "behavior, establishing the operational baseline against which FlowJeep's commuter-facing outputs are designed to intervene. Findings from "
        "this phase feed directly into the functional requirement specification drafted in Phase 3."
    )
    add_p(
        "Phase 2: Literature Review. Phase 2 surveys published work across seven thematic domains: Metro Manila transit conditions and commuter "
        "information access, GPS and IoT deployment in Philippine public transport, infrared and camera-based automatic passenger counting, "
        "machine learning models for transit demand prediction, MQTT-based IoT communication, cloud database architectures for real-time transit "
        "systems, and commuter demand visualization methods. The review's primary function is identifying the specific architectural gap that "
        "justifies FlowJeep: no prior Philippine jeepney system combines sensor-fused passenger counting, machine learning load prediction, and "
        "mobile-submitted commuter demand mapping within a single integrated platform. The identified gaps anchor the functional specification in "
        "Phase 3 and justify each hardware and software component selected for the study."
    )
    add_p(
        "Phase 3: Requirement Analysis. Requirement analysis translates field observation findings and literature-identified gaps into a formal "
        "system specification. Functional requirements correspond to each of the six operational outputs in the study's scope: GPS-based vehicle "
        "tracking, bidirectional IR passenger counting, camera-based vision count verification, Random Forest load prediction, dynamic ETA computation "
        "via route-constrained geospatial snapping to the nearest jeepney-accessible stopping point, and commuter demand marker display. "
        "Non-functional requirements adopt the five ISO/IEC 25010:2023 quality characteristics evaluated in Research Question 3. Hardware and "
        "software component selection is finalized based on three criteria: interface compatibility with the edge microcontroller's native "
        "peripherals, availability and cost-effectiveness for Philippine urban deployment, and documented performance in the transit IoT literature. "
        "The sprint backlog for Phase 4 is formulated in this phase, sequencing development from the lowest-level communication pipeline outward "
        "to the commuter-facing application."
    )
    add_p(
        "Phase 4: Software-Hardware Assembly and Agile Sprint Development. Phase 4 initiates physical assembly of the on-board vehicle unit — "
        "integrating the ESP32 edge microcontroller, u-blox NEO-6M GPS module, dual E18-D80NK infrared sensor pair, Luat Air780E LTE Cat-1 cellular module, "
        "OmniVision OV3660 / OV2640 camera, and XL4015 (5A) buck converter into a ruggedized, weatherproofed 3D-printed enclosure — and configures the "
        "MQTT broker, cloud relay bridge daemon, and Firebase Realtime Database schema before development sprints begin."
    )
    add_p(
        "Development will proceed through six sequential sprints: "
        "Sprint 1 will establish the GPS cloud pipeline, validating end-to-end data transmission from the NEO-6M through the ESP32 and Luat Air780E modem "
        "to the MQTT broker and Firebase RTDB bridge daemon. "
        "Sprint 2 will implement the dual E18-D80NK infrared sensor directional state machine on the ESP32 to decode crossing direction (IR1 -> IR2 for boarding, "
        "IR2 -> IR1 for alighting) using falling-edge hardware interrupts. "
        "Sprint 3 will integrate the doorway camera module with the YOLOv8n computer vision pipeline on the Flask backend, deploying the IR-directed vision "
        "counting rule: when the dual IR sensors detect a crossing event, the sequential beam break determines whether the event is an entry or an exit, "
        "while the camera captures an instantaneous doorway snapshot for YOLOv8n to count the exact number of passengers, adding or subtracting that count "
        "from vehicle occupancy accordingly to correct optical undercounting during simultaneous multi-passenger crossings. "
        "Sprint 4 will train the 11-feature Random Forest regression model on calibrated baseline operational distributions and live OpenWeatherMap API metrics, "
        "deploying the serialized model as a REST inference endpoint. "
        "Sprint 5 will implement the ETA computation engine, incorporating route-constrained geospatial snapping (via OSRM and client-side R-Tree indexing) "
        "to project commuter-selected destination pins to the nearest jeepney-accessible roadside point along the Malinta–Novaliches corridor polyline, "
        "deriving arrival time estimates from instantaneous GPS speed, position, and historical segment travel times. "
        "Sprint 6 will develop the commuter mobile application and operator dashboard using React 19, TypeScript, Vite, Tailwind CSS, and Leaflet, "
        "packaging the mobile client for Android via Capacitor (and supporting iOS mobile web browsers), while integrating the Blynk IoT fleet management bridge."
    )
    add_p(
        "Advancement from Phase 4 to Phase 5 requires all six sprints to clear their respective acceptance criteria. These benchmarks were specifically "
        "calibrated to be technically realistic and achievable within the prototyping constraints of Philippine paratransit research: "
        "Sprint 1 (GPS cloud pipeline): GPS payload transmission success rate ≥ 90% over a 30-minute continuous test under 4G LTE Cat-1; mean Firebase write latency ≤ 3.0 seconds per payload. "
        "Sprint 2 (IR sensor direction logic): direction classification accuracy ≥ 90% across 100 bench-test single-passenger crossing events at standard inter-sensor spacing. "
        "Sprint 3 (vision pipeline and IR-directed counting): person detection and counting accuracy ≥ 85% on a 50-frame doorway image test set under single and simultaneous multi-passenger crossing conditions; correct directional assignment of camera counts matching the IR trigger direction ≥ 90%. "
        "Sprint 4 (Random Forest model): R² ≥ 0.50 on 5-fold cross-validation using the baseline calibrated operational distribution and early corridor records. "
        "Sprint 5 (ETA computation engine): mean absolute deviation ≤ 90 seconds across 20 test-position activations during a controlled corridor run. "
        "Sprint 6 (Capacitor/React application and Blynk dashboard): all system outputs render correctly and synchronize within 3.0 seconds of a Firebase write event during integration testing on a live cellular connection."
    )
    add_p(
        "Phase 5: Integration Testing. Phase 5 tests the complete assembled system, verifying that all six sprint components operate correctly in "
        "combination under conditions that individual sprint testing cannot replicate. Integration testing covers the full data pipeline from sensor "
        "event at the vehicle unit to display update in the Capacitor mobile application, including the IR-direction and camera-count fusion handshake, "
        "Firebase-to-client synchronization latency under concurrent vehicle and commuter load, and the RF inference endpoint's response time under "
        "simultaneous live GPS and weather API inputs."
    )
    add_p(
        "Phase 6: Field Deployment. Phase 6 installs the integrated vehicle units on two MAVANODA prototype traditional jeepneys and activates "
        "the system under live operating conditions on the Malinta–Novaliches corridor. Deployment precedes the formal evaluation window to allow "
        "corridor-specific ridership data to accumulate for Random Forest model calibration before evaluation runs begin."
    )
    add_p(
        "Phase 7: System Evaluation. Phase 7 implements the concurrent mixed-methods evaluation across ten designated field evaluation days, "
        "distributing runs across morning peak hours (6:00–9:00 AM), afternoon off-peak periods (12:00–2:00 PM), and evening peak hours (5:00–8:00 PM) "
        "on both weekdays and weekends. For RQ 4.1, researchers log system-reported GPS coordinates at five fixed reference points along the corridor "
        "and compute the Haversine distance to field-verified ground-truth coordinates. For RQ 4.2, a dedicated field observer tallies boarding and "
        "alighting events using a manual hand counter, producing the ground-truth count against which IR-only counts and IR-directed camera vision counts "
        "are compared. For RQ 4.3, the Random Forest model's predicted passenger load per trip segment is logged against field-observer counts to compute "
        "MAE, RMSE, and R². For RQ 4.4, team members activate the ETA function from twenty pre-selected corridor positions using test devices, logging deviations "
        "between system-computed ETA and actual vehicle arrival times. For RQ 4.5, team members activate the 'I'm Waiting' feature at the same twenty "
        "positions to evaluate marker display success rate, positional accuracy, and latency. For RQ 3, the user acceptance survey questionnaire is "
        "administered to eligible daily commuters at the Malinta and Novaliches terminals, collecting five-point Likert ratings across the five "
        "ISO/IEC 25010 quality characteristics and the TAM PU and PEOU subscales."
    )
    add_p(
        "A second decision gate closes Phase 7. Where evaluation identifies system behavior that violates defined acceptance thresholds — for example, "
        "GPS positional error exceeding 10 meters at more than 20 percent of reference points, or counting accuracy falling below 85 percent under "
        "single-passenger crossing conditions — the flowchart returns development to the relevant sprint for hardware or software correction before "
        "re-evaluation proceeds."
    )
    add_p(
        "Phase 8: Statistical Analysis. Phase 8 applies all pre-specified statistical procedures to the full dataset collected during Phase 7. "
        "The one-sample t-test evaluates whether mean ISO/IEC 25010 acceptability ratings and TAM subscale scores each exceed the 'Good' threshold of 3.41. "
        "The one-sample t-test and Wilcoxon signed-rank test evaluate GPS positional error against the 13-meter ceiling and ETA absolute deviation against "
        "the 90-second ceiling. One-way repeated measures ANOVA and the Friedman test compare IR-only counts, IR-directed vision counts, and field-observer "
        "ground-truth counts across the three within-subject conditions. Pearson r and R² measure the correspondence between Random Forest predicted "
        "and observed passenger loads, benchmarked against Rashvand et al. (2025). MAE and RMSE summarize average and weighted prediction error magnitudes. "
        "All inferential tests are conducted at a significance level of α = 0.05."
    )

    add_heading_1("Description of the Research Instrument Used")
    add_p(
        "The research will use a structured questionnaire created by the researcher as the main data gathering tool, which is intended to collect "
        "quantitative performance data from field testing of FlowJeep and user acceptance data from commuter respondents."
    )

    add_heading_2("1. Field Performance Evaluation Checklist")
    add_p(
        "The field performance evaluation checklist will be used exclusively by the research team during hardware evaluation runs. It will not be "
        "administered to commuter respondents. The checklist is organized into four evaluation dimensions corresponding to RQ 4:"
    )
    add_p(
        "The first dimension records GPS positional accuracy data. At ten pre-selected fixed reference points distributed along the Malinta–Novaliches "
        "corridor, two researchers independently log the GPS coordinate reported by the FlowJeep system alongside the verified reference coordinate "
        "captured with a secondary GPS-enabled reference device at the same timestamp. Each paired record yields one Haversine distance observation "
        "in meters. These observations form the sample tested against the 13-meter ceiling under Hypothesis 2: the null hypothesis holds that the mean "
        "error equals or exceeds 13 meters, and is rejected when the one-sample t-test confirms the mean falls below that ceiling at α = 0.05."
    )
    add_p(
        "The second dimension records passenger counting data. A dedicated field observer aboard each instrumented vehicle tallies each boarding "
        "and alighting event using a manual hand counter, timestamped against Philippine Standard Time. After each boarding or alighting event, the "
        "observer records the running passenger count inside the vehicle and the corresponding count displayed on the mobile interface. The IR-only "
        "count from edge firmware logs, the IR-directed vision-assisted count from the backend server, and the observer's manual count together "
        "constitute the three within-subject observations required for Hypothesis 4 analysis."
    )
    add_p(
        "The third dimension records ETA accuracy data. At each of the twenty pre-selected test positions along the corridor, a research team member "
        "activates the destination selector on the mobile application; the application applies route-constrained geospatial snapping and displays "
        "the system-computed ETA to the resolved roadside stopping point alongside a label indicating the snapping offset distance in meters. The field "
        "observer aboard the instrumented vehicle records the actual arrival time at that stopping point, measured to the nearest second. Each absolute "
        "deviation between system-computed ETA and observed arrival time forms one observation in seconds, tested against the 90-second ceiling under Hypothesis 3."
    )
    add_p(
        "The fourth dimension records commuter demand marker performance. Research team members activate the 'I'm Waiting' feature at 20 pre-selected "
        "positions along the corridor during each evaluation session using test devices, recording exact activation coordinates with a reference device. "
        "A separate researcher monitoring the operator-facing map interface in real time logs whether the corresponding marker appears correctly and "
        "the elapsed time from activation to marker display, yielding the marker display success rate, positional accuracy, and latency metrics evaluated under RQ 4.5."
    )

    add_heading_2("2. Structured Field Observation")
    add_p(
        "The field observation instrument used in the qualitative strand is a researcher-administered structured observation checklist developed "
        "specifically for this study. The checklist contains three sections. The first records vehicle arrival data: the time interval between "
        "successive jeepney arrivals at each observed stop, passenger load level at arrival, and whether the vehicle accepted additional passengers "
        "or bypassed without stopping. The second records commuter waiting behavior: the number of commuters present at each observation interval, "
        "estimated waiting duration derived from observed arrival and boarding times, and any visible commuter response to full or bypassing vehicles. "
        "The third documents existing operator monitoring practices by recording driver and dispatcher interactions, noting whether verbal reporting, "
        "mobile phone communication, or any digital tool was used during the observation window. Paired researchers will staff the Malinta terminal, "
        "Novaliches terminal, and two mid-route stops during each time window, with each observation session running ninety minutes per window per "
        "location. Data from the checklist will be reviewed by the research team at the close of each observation day to identify conditions requiring "
        "immediate adjustment in subsequent sprint requirements."
    )

    add_heading_2("3. Data Collection Procedure")
    add_p(
        "Data collection will proceed in two concurrent streams across the field evaluation period: hardware-generated performance data logged "
        "automatically by the on-board vehicle unit and backend services, and survey data collected manually by the research team from commuter "
        "respondents at terminal and mid-route stops."
    )
    add_p(
        "For the hardware stream, evaluation runs will be conducted on the Malinta–Novaliches corridor across ten designated evaluation days distributed "
        "over morning peak hours (6:00–9:00 AM), afternoon off-peak periods (12:00–2:00 PM), and evening peak hours (5:00–8:00 PM) on both weekdays "
        "and weekends within the academic year 2026–2027. The ten-day schedule covers a minimum of three peak-hour sessions, three off-peak sessions, "
        "and four evening-peak sessions to ensure that the dataset captures the full range of commuter load conditions documented in the literature "
        "for Metro Manila corridors (Zulueta et al., 2024; Tiglao et al., 2022). Two instrumented MAVANODA jeepney units equipped with the full FlowJeep "
        "on-board unit will be used throughout. During each run, the edge microcontroller logs GPS coordinates, IR-triggered passenger event records with "
        "direction flags, and doorway snapshot frames to Firebase Realtime Database over the Luat Air780E 4G LTE Cat-1 cellular link via the MQTT cloud relay."
    )
    add_p(
        "A dedicated field observer will ride each instrumented vehicle throughout every evaluation run. Using a standardized tally sheet, the observer "
        "records each boarding and alighting event as it occurs, timestamps actual vehicle arrival at each designated point along the corridor using "
        "a reference clock synchronized to Philippine Standard Time, and compares the number of passengers inside the vehicle at each stop against the "
        "FlowJeep-reported count displayed on the mobile application. This field-observer record constitutes the ground-truth dataset for computing GPS "
        "positional accuracy, passenger counting accuracy, ETA deviation, and commuter marker positional accuracy as specified in the Statistical "
        "Treatment of Data section."
    )
    add_p(
        "For GPS positional accuracy, two researchers stationed at ten pre-selected fixed reference points along the corridor will independently record "
        "verified coordinates at predetermined timestamps using a secondary GPS-enabled device. The Haversine distance between the FlowJeep-reported "
        "vehicle coordinate and the corresponding reference coordinate at each timestamp forms one paired observation for Hypothesis 2. For commuter "
        "demand mapping evaluation, research team members will activate the 'I'm Waiting' feature on test devices at 20 pre-selected positions along "
        "the corridor during each session, recording exact activation coordinates with the reference device. A separate researcher monitoring the "
        "operator-facing dashboard in real time logs the elapsed time from activation to marker appearance for each test event."
    )
    add_p(
        "For the survey stream, the user acceptance instrument will be administered at the Malinta terminal and the Novaliches terminal during the "
        "same evaluation sessions used for hardware data collection. Eligible commuters who complete a trip aboard an instrumented vehicle will be "
        "approached immediately upon alighting. A research team member will briefly explain the study's purpose, obtain informed consent consistent "
        "with RA 10173 requirements, and distribute the online questionnaire via a QR code or shared link. Respondents will complete the instrument "
        "independently to prevent interviewer bias. Completed forms will be collected before the respondent leaves the boarding zone. The team will "
        "target a minimum of 30 respondents per session across at least ten sessions to reach the required total of 240. All collected forms will be "
        "reviewed for completeness on the same day; questionnaires with more than two unanswered items will be set aside and replaced in subsequent sessions."
    )
    add_p(
        "At the close of the field evaluation period, all data will be consolidated into a master dataset. Firebase logs will be exported in JSON format, "
        "converted to structured CSV files, and merged with ground-truth tally sheets using timestamp as the join key. Survey responses will be independently "
        "encoded by two research team members, with discrepancies resolved by cross-checking against original digital or paper records. The consolidated "
        "dataset will then undergo the statistical procedures described in the Statistical Treatment of Data section."
    )

    add_heading_2("4. User Acceptance Survey Questionnaire")
    add_p(
        "The user acceptance survey questionnaire will be the primary instrument for collecting commuter-reported evaluation data. It is organized into three parts:"
    )
    add_p(
        "Part I collects respondent profile information: age bracket, sex, frequency of jeepney use on the Malinta–Novaliches corridor, and length of time "
        "as a regular commuter on the route. This information supports subgroup description of the sample and confirms eligibility under the inclusion criteria. "
        "The internal consistency of the questionnaire will be assessed using Cronbach's alpha, with values of 0.70 or higher considered acceptable."
    )
    add_p(
        "Part II is the ISO/IEC 25010:2023 acceptability rating scale. It contains items evaluating five quality characteristics — Functional Suitability, "
        "Usability, Reliability, Performance Efficiency, and Security — each decomposed into specific observable behaviors of the FlowJeep system. Each item "
        "is rated on a five-point Likert scale anchored at 1 (Strongly Disagree) and 5 (Strongly Agree). Ratings are interpreted using the following scale "
        "ranges: Excellent (4.21–5.00), Good (3.41–4.20), Fair (2.61–3.40), Poor (1.81–2.60), and Very Poor (1.00–1.80). The acceptability threshold "
        "for each quality characteristic corresponds to a mean rating of at least 3.41, the lower boundary of the 'Good' range."
    )
    add_p(
        "Part III contains the Technology Acceptance Model (TAM) subscales measuring Perceived Usefulness (PU) and Perceived Ease of Use (PEOU). "
        "Each subscale consists of six items adapted from Davis's (1989) original TAM instrument and modified to reflect the specific features and user "
        "context of FlowJeep. PU items evaluate whether commuters find real-time vehicle tracking, passenger load status display, and the ETA panel "
        "useful for reducing waiting time and improving boarding decisions on the Malinta–Novaliches corridor. PEOU items evaluate whether the mobile "
        "application interface is operable without prior training or technical background. Each item is rated on the same five-point Likert scale as Part II, "
        "with responses interpreted using the same scale ranges. The TAM subscale scores provide the primary data for testing Hypothesis 5."
    )
    add_p(
        "Face and content validity of both instruments will be established through expert review prior to deployment. The checklist will be reviewed "
        "by two faculty members with backgrounds in IoT systems engineering and transportation research. The survey questionnaire will be reviewed by "
        "two additional faculty members with expertise in research instrumentation and educational measurement. Reviewer feedback will be used to clarify "
        "item wording, adjust technical language for a general commuter population, and confirm that each item maps unambiguously to the ISO/IEC 25010 "
        "sub-characteristic or TAM construct it is intended to measure. No pilot testing of the survey will be conducted on the full instrument prior to "
        "deployment, given the constraint that eligible respondents must have completed an actual trip on an instrumented FlowJeep vehicle; however, the "
        "adapted TAM items draw on a validated instrument with established construct validity in prior technology acceptance studies."
    )
    add_p(
        "The survey will be administered in digital form. Research team members will distribute online questionnaires to eligible commuters immediately "
        "upon alighting at the Malinta and Novaliches terminals. Respondents will complete the instrument without researcher assistance to prevent interviewer "
        "bias. Forms with more than two unanswered items will be excluded from the dataset and replaced in subsequent recruitment sessions."
    )
    add_p(
        "The target sample for the user acceptance survey will be 240 eligible daily commuters, derived by applying Slovin's formula at e = 0.05 to the "
        "estimated accessible population of 600 commuters per day across the two instrumented MAVANODA units. A G*Power analysis for a one-sample t-test "
        "at α = 0.05 with 80% power and a medium effect size (d = 0.5) yields a minimum required n of 34; the target of 240 substantially exceeds this floor "
        "and provides an ample buffer for incomplete forms excluded under the two-item non-response rule. If fewer than 34 complete responses are collected "
        "by the close of the evaluation window, the research team will extend recruitment to additional evaluation sessions."
    )

    add_heading_2("5. Ethical Considerations")
    add_p(
        "This study will adhere to the ethical requirements governing research involving human participants and personal data under Republic Act No. 10173, "
        "the Data Privacy Act of 2012, and the research ethics policies of the Polytechnic University of the Philippines."
    )
    add_p(
        "Commuter participation in the user acceptance survey will be entirely voluntary. A research team member will explain the study's purpose and scope "
        "to each eligible commuter before distributing the instrument, and written informed consent will be obtained from every respondent before the "
        "questionnaire is administered. Commuters who decline to participate will not be recorded, replaced through any compensatory mechanism, or excluded "
        "from boarding instrumented vehicles. No incentive will be offered for participation to prevent coercion."
    )
    add_p(
        "The on-board camera module will capture JPEG doorway frames exclusively for passenger counting verification upon an IR trigger. Frames are transmitted "
        "to the backend server, processed by the YOLOv8n pipeline to count person bounding boxes, and then permanently deleted from server storage within "
        "24 hours of the evaluation session. No facial recognition algorithm is applied at any stage. Bounding box metadata used for count verification contains "
        "no personally identifiable information. GPS coordinates logged by the system represent vehicle positions along the transit corridor, not individual commuter "
        "movements. Commuter 'I'm Waiting' GPS coordinates submitted through the mobile application are stored in Firebase Realtime Database as anonymous map markers "
        "and are not linked to any user account or device identifier."
    )
    add_p(
        "Survey forms will be assigned numeric codes at the point of encoding. Digital survey responses will be stored on an encrypted, password-protected "
        "storage device accessible only to the research team and will be used exclusively for the statistical analyses described in this study. No individual "
        "commuter responses will be reported in identifiable form."
    )

    add_heading_1("Material Requirements")
    add_p(
        "The hardware and software components described below were selected based on technical compatibility, cost-effectiveness for deployment in "
        "Philippine urban transit environments, and alignment with the system architecture. Each component addresses a specific functional requirement "
        "of the FlowJeep system, from GPS-based location acquisition to machine learning-based passenger load prediction."
    )

    add_heading_2("Hardware Components")
    add_p(
        "The on-board vehicle unit consolidates essential electronic components, power regulation, circuit protection, and ruggedized housing into a single "
        "assembly mounted on each instrumented jeepney. Each component addresses a distinct functional requirement within the sensing, processing, or "
        "communication layers of the vehicle unit, as detailed in Table 1."
    )

    # Table 1: Complete Bill of Materials (BOM) Required for the FlowJeep Hardware Prototype
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t1 = p_t1.add_run("Table 1: Bill of Materials (BOM) for the FlowJeep On-Board Vehicle Unit")
    run_t1.font.bold = True

    t1_headers = [
        ("# / Ref", "Category", "Description / Technical Specifications", "Qty", "Unit (PHP)", "Alloc. (PHP)", "Application in FlowJeep Architecture")
    ]

    t1_section1 = [
        ("U1", "Module", "ESP32-CAM w/ OV3660 Camera Sensor (Xtensa LX6 240MHz, 520KB SRAM, 8MB PSRAM)", "1", "499.00", "499.00", "Central edge processing unit; handles interrupt FSM, camera JPEG capture, NMEA parsing, and LTE AT command telemetry."),
        ("U2", "Module", "Luat Air780E LTE Cat-1 Cellular Breakout Module (B1/B3/B5/B8, TCP/IP-MQTT, UART2 @ 115200 bps)", "1", "350.00", "350.00", "Wired cellular uplink; transmits telemetry packets and door transit events to Firebase RTDB over hardware serial."),
        ("U4", "Module", "GY-NEO6MV2 GPS Satellite Receiver Module (u-blox 50-ch GNSS, 1-5Hz, UART1 @ 9600 bps)", "1", "275.00", "275.00", "Geospatial positioning; streams latitude, longitude, speed, and heading NMEA sentences for vehicle tracking and ETA calculation."),
        ("BUCK", "Module", "XL4015 DC-DC Step-Down Buck Converter (8-36V input, 5V/5A continuous output, switching regulator)", "1", "75.00", "75.00", "Power regulation; steps erratic 12V-14.4V automotive line down to regulated 5.0V system rail at high electrical efficiency (>90%)."),
        ("D1", "Protection", "1.5KE27CA Bidirectional TVS Diode (DO-201AD package, 27V breakdown, 1500W peak pulse)", "1", "71.17", "71.17", "Transient surge suppression; clamps high-voltage alternator load dumps and inductive spikes to safeguard digital logic."),
        ("D2", "Protection", "1N5408 Rectifier Diode (DO-201AD package, 3A continuous, 1000V PRV)", "1", "54.00", "54.00", "Reverse polarity protection; blocks negative reverse voltages from accidental inverted battery lead connections."),
        ("C1", "Capacitor", "470 uF >=50V Low-ESR Radial Electrolytic Capacitor", "1", "40.00", "40.00", "Input filtering; absorbs vehicle alternator ripple voltage and protects the buck regulator input stage."),
        ("C2", "Capacitor", "1000 uF 10V/16V Low-ESR Radial Electrolytic Capacitor", "1", "20.00", "20.00", "Output decoupling; smooths 5V rail against high-current 2A transmit burst transients from the Air780E modem and camera burst capture."),
        ("C3", "Capacitor", "100 nF (0.1 uF) 50V Multilayer Ceramic Capacitor (MLCC)", "1", "5.00", "5.00", "High-frequency noise decoupling; shunts parasitic RF noise adjacent to the ESP32 VDD pins."),
        ("R1, R2", "Resistor", "1 kOhm, 1/4W, 5% Axial Carbon Film Through-Hole Resistors (Pack of 100)", "2", "0.50", "1.00", "Current-limiting resistors for indicator LEDs; prevents overcurrent draw from MCU GPIO ports."),
        ("R3, R4", "Resistor", "10 kOhm, 1/4W, 5% Axial Carbon Film Through-Hole Resistors (Pack of 100)", "2", "0.50", "1.00", "Pull-up resistors for tactile switch and active-low IR open-collector lines to ensure defined logic states."),
        ("BATT, FUSE, SW1", "Connector", "2-Pin Screw Terminal Block 5.00mm Pitch 15A (Pack of 10)", "3", "9.90", "29.70", "Modular automotive power wiring interconnect; facilitates robust screw-clamping of 18 AWG power leads."),
        ("IR1, IR2", "Connector", "3-Pin Screw Terminal Block 5.08mm Pitch (Pack of 10)", "2", "10.00", "20.00", "Modular sensor harness interconnect; clamps 5V, GND, and signal lines from the doorway active infrared beams."),
        ("LED1, 2, SW2", "Connector", "1x2 Male Header (2.54mm pitch) (Pack of 10)", "3", "2.00", "6.00", "Chassis-to-PCB pin headers for status indicators and diagnostic BOOT push button."),
        ("FTDI", "Connector", "1x3 Male Header (2.54mm pitch) (Pack of 10)", "1", "3.00", "3.00", "UART programming header for flashing firmware and debugging serial communication via FTDI module.")
    ]

    t1_section2 = [
        ("IR Sensors", "Sensor", "E18-D80NK Adjustable Active Infrared Photoelectric Sensors (Dual Beam Pair)", "2", "120.00", "240.00", "Passenger doorway transit detection; calibrated at 80cm range to detect directional boarding and alighting transitions."),
        ("EXT_FUSE", "Protection", "3A Fast-Acting Automotive Blade Fuse (Standard ATO/ATC) (Pack of 10)", "1", "4.10", "4.10", "Overcurrent circuit protection; isolates unit within milliseconds of catastrophic downstream short circuits."),
        ("EXT_FUSE_HLD", "Hardware", "IP67 Waterproof Inline Fuse Holder 16 AWG Stranded Wire", "1", "37.00", "37.00", "Environmental fuse housing; mounted adjacent to vehicle battery tap point to isolate electrical hazards."),
        ("EXT_SW1", "Switch", "12V DC Latching Heavy-Duty Rocker Switch (SW1)", "1", "25.00", "25.00", "Main manual power disconnect; enables driver to de-energize the counting unit during extended layovers."),
        ("EXT_SW2", "Switch", "12mm Momentary Tactile Push Button (SW2)", "1", "30.00", "30.00", "Hardware diagnostic control; triggers manual calibration mode or manual override reset in field service."),
        ("EXT_LED1, 2", "LED", "5mm High-Efficiency Indicator LEDs (Green & Amber) (Pack of 10)", "2", "2.00", "4.00", "Visual status feedback; indicates power status, GPS satellite lock, and active LTE cellular connection."),
        ("EXT_BATT", "Power", "12V Auxiliary / Vehicle Battery Unit (Standalone / Prototype Testing)", "1", "1000.00", "1000.00", "Primary DC supply for testing; vehicle installation directly taps existing 12V jeepney battery eliminating this cost."),
        ("PROGRAMMER", "Tool", "FTDI USB-to-TTL Adapter (3.3V Logic Level)", "1", "150.00", "150.00", "Benchtop firmware provisioning tool; enables flashing C++ firmware to ESP32-CAM via USB without native micro-USB."),
        ("EXT_SIM", "Telecom", "Nano SIM Card (IoT / Data-Enabled)", "1", "40.00", "40.00", "Cellular subscription access; provides local telco connectivity for Air780E module over nationwide 4G network.")
    ]

    t1_section3 = [
        ("ANT_PIGTAIL", "Cable", "U.FL (IPEX) to SMA Female Bulkhead Coaxial Pigtail (Pack of 3)", "2", "38.33", "76.67", "RF low-loss interconnect; routes RF signals from internal module sockets to exterior bulkhead connectors."),
        ("ANT_LTE", "Antenna", "4G LTE Omnidirectional Whip Antenna (SMA Male, 5 dBi)", "1", "150.00", "150.00", "Cellular transceiver antenna; mounted externally to ensure link budget along urban transit corridors."),
        ("ANT_GPS", "Antenna", "GPS Active Patch Antenna w/ Magnetic Base (SMA Male, 28 dBi LNA)", "1", "150.00", "150.00", "Satellite reception; provides active signal amplification for fast Time-to-First-Fix (TTFF) in urban street canyons."),
        ("CAM_EXT", "Cable", "FPC Extension Board + 24-Pin Flexible Flat Cable (FFC Type A)", "1", "150.00", "150.00", "Optical sensor extension; routes OV3660 camera ribbon from PCB to doorway ceiling aperture."),
        ("ENCLOSURE", "Hardware", "Custom 3D-Printed Weatherproof Housing (PETG/ABS Filament)", "1", "300.00", "300.00", "Protective chassis; shields core electronics from diesel particulate, humidity, vibration, and unauthorized tampering."),
        ("WIRE_PWR", "Wire", "18 AWG Stranded Automotive Copper Wire (Red/Black, 2 meters)", "1", "100.00", "100.00", "Automotive power delivery; links vehicle battery, inline fuse holder, and power regulation sub-circuit."),
        ("WIRE_SIG", "Wire", "22 AWG Stranded Copper Signal Wire / DuPont Ribbon Harness", "1", "150.00", "150.00", "Digital signal delivery; carries UART serial, GPIO triggers, and sensor signals between enclosure and peripherals.")
    ]

    t1_table = doc.add_table(rows=1, cols=7)
    t1_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1_table)

    # Style Header
    hdr_cells = t1_table.rows[0].cells
    for i, title in enumerate(t1_headers[0]):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1F2937")
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=100, right=100)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(8.5)
            run.font.name = 'Times New Roman'

    def add_section_header(table, title):
        row = table.add_row()
        a = row.cells[0]
        b = row.cells[6]
        a.merge(b)
        a.text = title
        set_cell_background(a, "E5E7EB")
        set_cell_margins(a, top=80, bottom=80, left=120, right=120)
        p = a.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for run in p.runs:
            run.font.bold = True
            run.font.size = Pt(9.0)
            run.font.name = 'Times New Roman'
            run.font.color.rgb = RGBColor(17, 24, 39)

    def add_data_rows(table, data):
        for r_idx, row_data in enumerate(data):
            row = table.add_row()
            for c_idx, val in enumerate(row_data):
                cell = row.cells[c_idx]
                cell.text = str(val)
                set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
                p = cell.paragraphs[0]
                p.paragraph_format.line_spacing = 1.05
                if c_idx in [0, 3]:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif c_idx in [4, 5]:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(8.0)
                    if c_idx == 0:
                        run.font.bold = True
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9FAFB")

    def add_subtotal_row(table, title, alloc_subtotal, pack_subtotal):
        row = table.add_row()
        a = row.cells[0]
        b = row.cells[4]
        a.merge(b)
        a.text = title
        set_cell_background(a, "F3F4F6")
        set_cell_margins(a, top=70, bottom=70, left=100, right=100)
        p_a = a.paragraphs[0]
        p_a.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in p_a.runs:
            run.font.bold = True
            run.font.size = Pt(8.5)
            run.font.name = 'Times New Roman'

        cell_alloc = row.cells[5]
        cell_alloc.text = f"{alloc_subtotal:,.2f}"
        set_cell_background(cell_alloc, "F3F4F6")
        set_cell_margins(cell_alloc, top=70, bottom=70, left=80, right=80)
        p_alloc = cell_alloc.paragraphs[0]
        p_alloc.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in p_alloc.runs:
            run.font.bold = True
            run.font.size = Pt(8.5)
            run.font.name = 'Times New Roman'

        cell_note = row.cells[6]
        cell_note.text = f"Pack Subtotal: PHP {pack_subtotal:,.2f}"
        set_cell_background(cell_note, "F3F4F6")
        set_cell_margins(cell_note, top=70, bottom=70, left=80, right=80)
        p_note = cell_note.paragraphs[0]
        p_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for run in p_note.runs:
            run.font.italic = True
            run.font.size = Pt(8.0)
            run.font.name = 'Times New Roman'

    # Build Section 1
    add_section_header(t1_table, "Section 1: PCB-Mounted Electronics & Passive Components")
    add_data_rows(t1_table, t1_section1)
    add_subtotal_row(t1_table, "Subtotal (PCB-Mounted Components):", 1449.87, 1738.17)

    # Build Section 2
    add_section_header(t1_table, "Section 2: External Sensors, Switches, Protection & Power")
    add_data_rows(t1_table, t1_section2)
    add_subtotal_row(t1_table, "Subtotal (External Peripherals & Power):", 1530.10, 1583.00)

    # Build Section 3
    add_section_header(t1_table, "Section 3: Antennas, Cabling, Harnessing & Enclosure")
    add_data_rows(t1_table, t1_section3)
    add_subtotal_row(t1_table, "Subtotal (Antennas, Cabling & Enclosure):", 1076.67, 1075.00)

    # Grand Total Row
    row_gt = t1_table.add_row()
    c_label = row_gt.cells[0]
    c_label.merge(row_gt.cells[4])
    c_label.text = "TOTAL PROTOTYPE ALLOCATED HARDWARE COST (PHP):"
    set_cell_background(c_label, "1E3A8A")
    set_cell_margins(c_label, top=90, bottom=90, left=100, right=100)
    p_gt = c_label.paragraphs[0]
    p_gt.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in p_gt.runs:
        run.font.bold = True
        run.font.size = Pt(9.0)
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.name = 'Times New Roman'

    c_sum = row_gt.cells[5]
    c_sum.text = "PHP 4,056.64"
    set_cell_background(c_sum, "1E3A8A")
    set_cell_margins(c_sum, top=90, bottom=90, left=80, right=80)
    p_sum = c_sum.paragraphs[0]
    p_sum.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in p_sum.runs:
        run.font.bold = True
        run.font.size = Pt(9.0)
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.name = 'Times New Roman'

    c_note = row_gt.cells[6]
    c_note.text = "Purchasing Budget: PHP 4,396.17 (Tapped 12V: PHP 3,056.64)"
    set_cell_background(c_note, "1E3A8A")
    set_cell_margins(c_note, top=90, bottom=90, left=80, right=80)
    p_cn = c_note.paragraphs[0]
    p_cn.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p_cn.runs:
        run.font.bold = True
        run.font.size = Pt(8.0)
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.name = 'Times New Roman'

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Dual-Stage Sensor Fusion Failure Mitigation Matrix (Addressing Panel 1.4)
    add_p(
        "To ensure robust operational accuracy under real-world public transit conditions, the physical sensor architecture implements a "
        "dual-stage sensor fusion pipeline that explicitly addresses the inherent vulnerabilities of active infrared (IR) beam sensors and camera vision sensors. "
        "Single-modality counting systems frequently suffer from high false-positive rates caused by environmental factors common inside traditional jeepneys. "
        "Table 1.1 outlines the failure mode mitigation matrix implemented in FlowJeep."
    )

    p_t11 = doc.add_paragraph()
    p_t11.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t11 = p_t11.add_run("Table 1.1: Dual-Stage Sensor Fusion Failure Mitigation Matrix")
    run_t11.font.bold = True

    t11_headers = [("Sensor Modality", "Vulnerability / Failure Mode", "Operational Impact", "Hardware & Firmware Mitigation Strategy", "Residual Risk & Redundancy")]
    t11_data = [
        ("Active IR Beam (E18-D80NK)", "Ambient Sunlight & Glare Saturation", "Intense daylight entering the open rear doorway can saturate the phototransistor, causing false triggers or missed beam breaks.", "Recessed optical lens shrouds 3D-printed into the door enclosure provide optical shielding; modulated 38 kHz carrier frequency rejection; detection range calibrated strictly to doorway width (80 cm).", "Camera verification step confirms whether physical body crossed doorway when beam trip occurs."),
        ("Active IR Beam (E18-D80NK)", "Luggage, Bags, and Inanimate Obstacles", "Bulky backpacks, market goods, or umbrellas swung through the beam trigger count increments without actual passenger ingress.", "Temporal gating enforces a minimum transit interruption duration (50 ms to 150 ms) to filter momentary bag swings; directional dual-beam sequence validation (IR1->IR2 vs. IR2->IR1).", "Camera image capture triggers upon IR sequence completion; YOLOv8n verifies presence of 'person' class bounding boxes."),
        ("Active IR Beam (E18-D80NK)", "Simultaneous / Tailgating Boarding", "Two commuters stepping through the doorway in rapid succession can trigger only a single beam interruption.", "Microcontroller hardware interrupt service routine (ISR) samples beam state at 100 Hz with state-machine transition tracking for partial beam clearing.", "YOLOv8n object detection detects multiple simultaneous heads/torso bounding boxes within the single captured frame."),
        ("Camera Sensor (OV3660)", "Low Cabin Illumination at Night", "Dim incandescent or fading LED interior lighting in traditional jeepneys causes severe underexposure and noisy frames.", "OV3660 automatic exposure control (AEC) and automatic gain control (AGC) configured for low-light sensitivity; doorway mounting captures ambient street lighting; firmware triggers cabin white LED assist strobe if lux < 10.", "If image classification confidence falls below 0.50 due to darkness, system falls back to verified IR beam directional tally."),
        ("Camera Sensor (OV3660)", "Severe Mechanical Vibration & Motion Blur", "Jeepney diesel engine idling and rough road surfaces along MacArthur Highway introduce high-frequency mechanical vibration.", "High shutter speed setting on OV3660; mechanical vibration dampening grommets on enclosure mounting bracket; server-side YOLOv8n trained on motion-blurred transit datasets.", "Dual-stage validation: IR beam provides unambiguous temporal boundary; camera provides spatial verification."),
        ("Camera Sensor (OV3660)", "Lens Occlusion & Physical Tampering", "Passengers leaning against doorway partition or accidental splashing of mud/diesel soot blocks camera view.", "Flush ceiling-mounted recessed aperture above doorway header; wide-angle 120-degree field of view captures entrance from above; daily optical inspection protocol by MAVANODA dispatcher.", "System watchdog monitors continuous camera frame capture; if camera module fails to return valid JPEG buffer, edge MCU seamlessly falls back to autonomous IR-only counting.")
    ]

    t11_table = doc.add_table(rows=1, cols=5)
    t11_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t11_table)
    h_cells = t11_table.rows[0].cells
    for i, title in enumerate(t11_headers[0]):
        h_cells[i].text = title
        set_cell_background(h_cells[i], "1F2937")
        set_cell_margins(h_cells[i], top=90, bottom=90, left=90, right=90)
        p = h_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(8.5)
            run.font.name = 'Times New Roman'

    for r_idx, row_data in enumerate(t11_data):
        row = t11_table.add_row()
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.0)
                if c_idx == 0:
                    run.font.bold = True
            if r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")

    doc.add_paragraph().paragraph_format.space_after = Pt(6)


    add_heading_2("Software, Cloud, and Machine Learning Components")
    add_p(
        "The software, cloud, and analytics architecture spans five runtime environments: the edge microcontroller C++ firmware, "
        "the Python/Flask backend inference server, the cloud relay bridge, the Firebase Realtime Database cloud broker, and the client application "
        "layer (React 19 web application packaged via Capacitor for Android mobile devices and accessed via mobile web browsers on iOS). "
        "Thirteen key software components implement the system's vision verification pipeline, machine learning prediction engine, IoT communication, "
        "geospatial routing, and user interface surfaces, as detailed in Table 2."
    )

    # Table 2: Software, Cloud, and Machine Learning Components
    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t2 = p_t2.add_run("Table 2: Software, Cloud, and Machine Learning Components of the FlowJeep System")
    run_t2.font.bold = True

    t2_data = [
        ("Component", "Type", "Function in FlowJeep"),
        ("YOLOv8n (Ultralytics)", "Computer Vision Object Detector",
         "Processes JPEG doorway frames received by the Flask backend (/api/cv/verify-doorway) upon an IR trigger event. Detects and counts all passenger bounding boxes (COCO Class 0) within the doorway zone in a single feed-forward pass. The nano (n) model variant provides low inference latency (<150 ms) suitable for real-time counting."),
        ("IR-Directional Vision Counting Fusion Logic", "Sensor-Vision Fusion Pipeline",
         "Combines the dual IR sensors' sequential trigger direction with the YOLOv8n camera person count. The IR trigger sequence (IR1 -> IR2 vs. IR2 -> IR1) decides whether the event is an Entry or an Exit, while YOLOv8n counts the exact number of bodies crossing simultaneously, overcoming optical beam occlusion and undercounting."),
        ("Random Forest Regressor (scikit-learn)", "Machine Learning Regression Model",
         "Ensemble of 100 regression trees (max_depth=12, min_samples_split=4) predicting passenger load percentage (0–100%) on the Malinta–Novaliches corridor. Trained on an 11-dimensional feature vector combining cyclical temporal features, live OpenWeatherMap weather inputs, and historical moving-average ridership."),
        ("Python / Flask REST Backend Server", "Inference & Routing API Service",
         "Hosts the YOLOv8n doorway vision counting pipeline, the Random Forest prediction endpoint (/api/ml/predict-load), the OSRM corridor snapping and ETA service (/api/routing/snap-eta), and the unified telemetry ingestion pipeline on port 5000."),
        ("Firebase Realtime Database (RTDB)", "Cloud NoSQL Real-Time Database",
         "Cloud database in region asia-southeast1 serving as the central synchronization layer. Maintains persistent WebSocket connections with connected client devices to distribute vehicle telemetry, capacity gauges, and commuter demand markers in real time."),
        ("Cloud Relay Bridge Daemon (firebase_mqtt_bridge.py)", "Message Protocol Bridge",
         "Python background service that subscribes to edge MQTT broker channels (paratransit/flowjeep/+/telemetry, doorway_event, camera_frame) and performs atomic, sub-100ms updates to Firebase Realtime Database nodes via the Firebase Admin SDK."),
        ("MQTT over TLS Protocol", "Constrained IoT Messaging Protocol",
         "Standardized publish-subscribe protocol (port 8883) used for device-to-cloud cellular communication over the Luat Air780E modem. Delivers lightweight, low-overhead binary/JSON payloads and image frames over spotty 4G LTE connections, minimizing telco bandwidth consumption."),
        ("Capacitor Native Runtime Wrapper", "Mobile Packaging Framework",
         "Wraps and packages the modern React 19 web application into an installable native Android mobile application package (.apk). Provides native hardware bridge access (device geolocation, background network execution) for commuter Android devices."),
        ("React 19 & Vite 8 Application Framework", "Commuter & Development Web Frontend",
         "Provides the component-based user interface for commuters and operators. Built with TypeScript and Tailwind CSS 4, serving as the live interactive web client for iOS mobile devices, system development, and real-time corridor monitoring."),
        ("Leaflet 1.9 & RBush R-Tree Engine", "GIS Mapping & Spatial Indexing",
         "Renders interactive map surfaces using OpenStreetMap and CartoDB raster tiles. Incorporates client-side RBush 2D R-Tree spatial indexing to perform sub-millisecond point-to-segment orthogonal snapping of commuter destination pins onto corridor vector polylines."),
        ("Open Source Routing Machine (OSRM) API", "Geospatial Routing Engine",
         "Computes road-aligned driving route geometry and distance/time metrics between vehicle GPS coordinates and snapped roadside stopping points, incorporating corridor congestion and dwell time multipliers for dynamic ETA computation."),
        ("OpenWeatherMap API", "Meteorological Data Provider",
         "Provides live temperature (°C), relative humidity (%), and precipitation weather condition codes for the Malinta–Novaliches corridor via HTTP GET, supplying live dynamic inputs to the Random Forest load prediction pipeline."),
        ("Blynk IoT Cloud Platform & Bridge", "Fleet Operator Dashboard",
         "Receives synchronized vehicle metrics via the blynk_operator_bridge.py daemon, populating configurable dashboard widgets across Virtual Pins V0–V9 (live GPS radar, passenger count, seat capacity percentage, LTE signal, and battery voltage).")
    ]

    t2 = doc.add_table(rows=len(t2_data), cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)

    for r_idx, row in enumerate(t2.rows):
        comp, ctype, cfunc = t2_data[r_idx]
        cell_comp = row.cells[0]
        cell_type = row.cells[1]
        cell_func = row.cells[2]

        cell_comp.text = comp
        cell_type.text = ctype
        cell_func.text = cfunc

        for cell in (cell_comp, cell_type, cell_func):
            set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            if r_idx == 0:
                set_cell_background(cell, "701C1C")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9F9F9")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_p(
        "All hardware components in Table 1 were selected based on three criteria: technical compatibility with the edge microcontroller's "
        "native peripheral interfaces, availability and cost-effectiveness in the local Philippine electronics market (MakerLab PH, e-Gizmo), and "
        "documented robustness in transit IoT deployments. The ESP32 edge microcontroller was chosen for its integrated dual-core processing "
        "architecture and dedicated camera DVP interface, allowing concurrent execution of the high-speed optical beam state machine and camera "
        "frame buffering in external PSRAM. The Luat Air780E LTE Cat-1 cellular module replaces obsolete 2G/3G modules following national 3G network "
        "shutdowns by major Philippine carriers. The XL4015 buck converter (5A peak rating) and automotive TVS/rectifier diodes safeguard delicate "
        "logic boards from heavy load dump transients and voltage spikes generated by jeepney alternators. Software components in Table 2 were "
        "chosen for their open-source licensing, modular microservice architecture, and rapid real-time performance."
    )

    # Cellular Signal Fluctuation & Offline Resiliency Backup Plan (Addressing Panel 1.2 & 1.3)
    add_p(
        "A critical engineering requirement identified during route field trials is maintaining seamless passenger counting and location tracking "
        "despite severe cellular connectivity fluctuations. Cellular signal dead spots and transient packet loss are frequent along dense urban sectors "
        "of the Malinta-Novaliches route (e.g., underneath the NLEX overpass, near high-voltage utility lines, and across heavily congested commercial centers). "
        "To ensure continuous data integrity without data loss, FlowJeep implements a two-tier store-and-forward backup architecture spanning both edge hardware and client software:"
    )
    add_p(
        "1. Edge Hardware Store-and-Forward Flash Ring Buffer: The ESP32 edge microcontroller firmware incorporates a non-volatile circular ring buffer "
        "managed in internal SPIFFS / Non-Volatile Storage (NVS) flash memory. The ring buffer is pre-allocated with 1,000 telemetry slots. "
        "When the Luat Air780E LTE Cat-1 module detects network registration loss (CSQ < 5 or AT+NETOPEN error), the microcontroller ceases live MQTT/HTTP publishing "
        "and immediately diverts all incoming sensor events (timestamped passenger ingress/egress records, incremental headcount delta, GPS latitude/longitude, "
        "instantaneous speed, and satellite fix status) into flash memory. Each record is serialized into a compact 32-byte binary struct. "
        "The edge counting state machine continues executing with zero latency, guaranteeing that no passenger boarding or alighting transition is missed during cellular dropouts. "
        "The firmware polls the modem at 5-second intervals via background AT commands. Once a stable cellular bearer is re-established (CREG/CGREG=1 or 5), "
        "the MCU executes an autonomous burst-transmission sequence, dispatching stored records in FIFO (First-In, First-Out) chronological order to the Firebase ingestion endpoint "
        "with their original hardware timestamps preserved. This completely resolves the panel critique regarding signal dropouts and invalidates the assumption that internet dependency halts system tracking."
    )
    add_p(
        "2. Client Application Graceful Degradation and Local Caching: On the passenger and operator client side, the React 19 + TypeScript application "
        "(packaged via Capacitor for Android and rendered responsively on iOS browsers) implements offline-first caching via browser LocalStorage and IndexedDB. "
        "When an end-user traverses a cellular dead zone or experiences mobile data throttling, the client application avoids blank screens, runtime exceptions, or fatal error modals. "
        "The application retains the most recently synced vehicle position, route geometry polyline, and occupancy tally in client memory, while visibly rendering an amber "
        "'Offline Mode (Last updated: HH:MM)' status chip in the header navigation bar. The estimated arrival time (ETA) display smoothly transitions from real-time GPS telemetry "
        "to a dead-reckoning projection calibrated by historical segment travel times. An exponential backoff background listener monitors browser online events (navigator.onLine); "
        "as soon as connectivity is restored, the application silently re-synchronizes with Firebase Realtime Database and updates the visual interface without requiring a manual page refresh."
    )

    add_heading_1("Design Project Flow")
    p_fig3 = doc.add_paragraph()
    p_fig3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_f3 = p_fig3.add_run("Figure 3. Hardware Block Diagram of the Design Project")
    run_f3.font.bold = True
    run_f3.font.italic = True

    # Embed Figure 3 Image (Simple Hardware Block Diagram)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    figures_dir = os.path.abspath(os.path.join(script_dir, "..", "figures"))
    fig3_candidates = [
        os.path.join(figures_dir, "flowjeep_simple_original_format_hardware_block_diagram.png"),
        os.path.join(figures_dir, "flowjeep_simple_hardware_block_diagram.png"),
        "flowjeep_simple_hardware_block_diagram.png",
        "flowjeep_hardware_block_diagram.png"
    ]
    img3_file = next((p for p in fig3_candidates if os.path.exists(p)), None)
    if img3_file:
        p_img3 = doc.add_paragraph()
        p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img3.paragraph_format.space_before = Pt(4)
        p_img3.paragraph_format.space_after = Pt(8)
        run_img3 = p_img3.add_run()
        run_img3.add_picture(img3_file, width=Inches(6.5))

    add_p(
        "Figure 3 presents the hardware block diagram of the FlowJeep on-board vehicle unit, detailing the physical "
        "electronic modules, electrical interfaces, power conditioning paths, and wired interconnections integrated into the "
        "custom enclosure. The hardware architecture comprises five dedicated physical subsystems: the vehicle power regulation "
        "and protection subsystem, the central edge processing subsystem, the peripheral sensing subsystem, the wired cellular "
        "telecommunication subsystem, and the physical diagnostic and control interface."
    )
    add_p(
        "1. Vehicle Power Regulation and Protection Subsystem: The prototype draws operational power directly from the jeepney's "
        "nominal 12V DC automotive lead-acid battery and alternator. To safeguard sensitive digital electronics against severe "
        "electrical transients common in public utility vehicles (e.g., alternator load dumps, inductive spikes, and cranking voltage dips), "
        "power enters through a heavy-duty 2-pin screw terminal block followed by a 12V DC latching rocker switch (SW1) and a 3A "
        "automotive blade fuse housed in a waterproof inline 16 AWG holder. Reverse polarity protection is enforced by a 1N5408 rectifier "
        "diode (3A, 1000V), while high-voltage transient surges are clamped by a 1.5KE27CA bidirectional Transient Voltage Suppressor (TVS) diode. "
        "Conditioned DC power feeds into an XL4015 DC-DC step-down switching buck converter (5A continuous rating), which efficiently steps "
        "the noisy 12V–14.4V automotive line down to a stable, regulated 5.0V DC system rail (VCC). High-frequency switching ripple is suppressed "
        "using low-ESR electrolytic filter capacitors (470 µF / 50V at input; 1000 µF / 16V at output) alongside a 100 nF ceramic decoupling capacitor, "
        "distributing clean 5.0V power to the microcontroller, cellular modem, GPS receiver, and active infrared sensors."
    )
    add_p(
        "2. Central Edge Processing Subsystem: Central processing is performed by an ESP32-CAM / ESP32-S3 microcontroller module (U1) "
        "running a dual-core 32-bit Xtensa LX6 microprocessor clocked at 240 MHz, equipped with 520 KB internal SRAM and 8 MB external "
        "Pseudo-Static RAM (PSRAM). The microcontroller manages all low-level hardware orchestration via dedicated freeRTOS tasks, including "
        "asynchronous NMEA sentence parsing, sub-millisecond GPIO interrupt handling for doorway directional transit, instant camera frame "
        "capture triggering, and serial AT command telemetry dispatch."
    )
    add_p(
        "3. Peripheral Sensing and Ingress Detection Subsystem: Mounted at strategic vehicle points and interfaced directly to the microcontroller: "
        "(a) Geospatial Positioning: A u-blox GY-NEO6MV2 GPS receiver (U4) paired with an external active SMA patch antenna mounted on the vehicle "
        "roof is hardwired to the microcontroller via hardware serial UART1 (GPIO 3/1; 9600 bps), streaming NMEA 0183 ($GPRMC) sentences at 1 Hz; "
        "(b) Directional Doorway Beam Detection: Two E18-D80NK active infrared photoelectric sensors are installed across the doorway threshold "
        "in an inline sequence (~18–25 cm separation). Their active-LOW NPN open-collector signal lines are wired directly to hardware interrupt-enabled "
        "pins GPIO 13 (Outer Beam, IR1) and GPIO 14 (Inner Beam, IR2) with 10 kΩ pull-up resistors. Sequential beam trips decode physical entry versus "
        "exit directionality with microsecond precision; and "
        "(c) Optical Doorway Capture: An OmniVision OV3660 / OV2640 camera sensor is hardwired to the ESP32 camera controller via an 8-bit parallel "
        "Digital Video Port (DVP) and SCCB configuration bus using a 24-pin flexible flat cable (FFC) extension, capturing an instant high-resolution "
        "JPEG snapshot of the doorway threshold exclusively upon an IR trip event."
    )
    add_p(
        "4. Wired Cellular Telecommunication Subsystem: Remote data telemetry is provided by an industrial Luat Air780E LTE Cat-1 cellular module (U2) "
        "featuring an on-board Nano SIM slot and an external SMA 4G whip antenna. In strict accordance with physical hardware design principles, "
        "the cellular modem is permanently and directly wired to the ESP32 microcontroller via hardware UART2 (GPIO 16/17; 115200 bps baud rate). "
        "The microcontroller exercises full serial control over the modem using standardized 3GPP AT commands and embedded TCP/IP-MQTT protocol "
        "stacks, ensuring robust, low-latency transmission of telemetry payloads to the remote cloud broker over cellular RF."
    )
    add_p(
        "5. Physical Diagnostics and Controls: The board incorporates 5mm status LEDs connected to GPIO outputs through 1 kΩ current-limiting "
        "resistors to provide immediate visual confirmation of power rails, GPS satellite lock, and cellular network registration. A tactile momentary "
        "push button (SW2) wired to the microcontroller EN/BOOT line allows manual system rebooting and firmware programming via a 3-pin FTDI header."
    )

    add_heading_1("Statistical Treatment of Data")
    add_p(
        "This section presents the statistical procedures applied to data collected during field testing and user evaluation of FlowJeep. "
        "The procedures are organized by evaluation dimension and correspond directly to the research hypotheses and research questions. "
        "All inferential statistical tests will be conducted at a significance level of α = 0.05. Where the Shapiro-Wilk test indicates that error "
        "distributions violate normality assumptions, non-parametric equivalents replace their parametric counterparts, as specified below."
    )

    add_heading_2("1. Descriptive Statistics")
    add_p(
        "Descriptive statistics are used to summarize user acceptance data collected through the five-point Likert scale survey administered to daily "
        "commuters on the Malinta–Novaliches route. For each survey item, the mean (M) and standard deviation (SD) will be computed across all respondents. "
        "The mean represents the central tendency of ratings per item, while the standard deviation indicates the degree of dispersion in respondent scores. "
        "Overall usability ratings per dimension, covering learnability, operability, and interface satisfaction, are derived by averaging item means "
        "within each dimension. Survey responses are interpreted using the following standard rating ranges: Excellent (4.21–5.00), Good (3.41–4.20), "
        "Fair (2.61–3.40), Poor (1.81–2.60), and Very Poor (1.00–1.80). These ranges apply uniformly to the ISO/IEC 25010 quality characteristics and the "
        "TAM subscales (PU and PEOU), as shown in Table 3."
    )

    # Table 3: Five-Point Likert Scale Rating Ranges
    p_t3 = doc.add_paragraph()
    p_t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t3 = p_t3.add_run("Table 3: Five-Point Likert Scale Rating Ranges")
    run_t3.font.bold = True

    t3_data = [
        ("Rating Scale", "Mean Range", "Qualitative Interpretation", "Application"),
        ("5", "4.21 – 5.00", "Excellent (Strongly Agree)", "ISO/IEC 25010 quality dimensions; TAM subscales (PU, PEOU)"),
        ("4", "3.41 – 4.20", "Good (Agree)", "ISO/IEC 25010 quality dimensions; TAM subscales (PU, PEOU) [Acceptance Threshold ≥ 3.41]"),
        ("3", "2.61 – 3.40", "Fair (Neutral / Undecided)", "ISO/IEC 25010 quality dimensions; TAM subscales (PU, PEOU)"),
        ("2", "1.81 – 2.60", "Poor (Disagree)", "ISO/IEC 25010 quality dimensions; TAM subscales (PU, PEOU)"),
        ("1", "1.00 – 1.80", "Very Poor (Strongly Disagree)", "ISO/IEC 25010 quality dimensions; TAM subscales (PU, PEOU)")
    ]

    t3 = doc.add_table(rows=len(t3_data), cols=4)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)

    for r_idx, row in enumerate(t3.rows):
        for c_idx, val in enumerate(t3_data[r_idx]):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            if r_idx == 0:
                set_cell_background(cell, "701C1C")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9F9F9")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2("2. Participants of the Study and Sampling")
    add_p(
        "The target population for the user acceptance evaluation consists of daily commuters who regularly use the Malinta–Novaliches jeepney "
        "route operated by MAVANODA. Three inclusion criteria apply: (1) must use the corridor as a regular commuting route on at least three days per week; "
        "(2) must have completed at least one full trip aboard an instrumented FlowJeep vehicle during the designated field evaluation period; and (3) must be "
        "at least 18 years of age. Commuters below 18 years of age, one-time or irregular route users, and riders who did not board an instrumented vehicle are excluded."
    )
    add_p(
        "The accessible population is bounded by the daily ridership of the two instrumented MAVANODA units deployed for field evaluation. The Changing "
        "Transport and GIZ evaluation of the Public Utility Vehicle Modernization Program (2019) reported an average daily ridership of approximately 300 passengers "
        "per traditional jeepney unit on comparable Metro Manila corridors. Because MAVANODA operates traditional jeepneys on the Malinta–Novaliches line, "
        "this figure is applied to the two instrumented vehicles, yielding an estimated accessible population of N = 600 commuters per day across both units. "
        "Applying Slovin's formula at a 95% confidence level (margin of error e = 0.05):"
    )

    p_slov = doc.add_paragraph()
    p_slov.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_slov = p_slov.add_run("n = N / (1 + N · e²) = 600 / (1 + 600 · (0.05)²) = 600 / 2.50 = 240")
    run_slov.font.bold = True

    add_p(
        "The study therefore targets a sample size of n = 240 commuter respondents. A statistical power analysis using G*Power 3.1 for a one-sample t-test "
        "(one-tailed, α = 0.05, power 1 - β = 0.80, medium effect size d = 0.50) yields a minimum required sample of n = 34. The target sample of 240 substantially "
        "exceeds this statistical floor, ensuring robust statistical power and accommodating potential incomplete survey submissions."
    )
    add_p(
        "Sampling will be conducted using purposive sampling. This non-probability sampling method is methodologically necessary because the research requires "
        "respondents who have directly experienced the FlowJeep prototype under live commuting conditions on the designated route. Research team members will "
        "intercept commuters immediately upon alighting at the Malinta or Novaliches terminals, verifying inclusion criteria before administering the digital instrument."
    )

    add_heading_2("3. Methodological Suitability of Statistical Tools and Benchmarks")
    add_p(
        "Every statistical tool and instrument utilized in this methodology was systematically selected based on data type, distributional characteristics, "
        "and physical measurement constraints:"
    )
    add_p(
        "1. Haversine Distance Formula: To quantify GPS tracking accuracy, Euclidean distance is mathematically invalid because latitude and longitude "
        "represent spherical angular coordinates. The Haversine formula calculates the great-circle distance over an earth radius of R ≈ 6,371,000 meters. "
        "For small urban baseline displacements (5 to 50 meters), the spherical earth assumption introduces an error of less than 0.001%, providing millimetric "
        "precision for scalar error determination between system-reported vehicle coordinates and field-surveyed reference points."
    )
    add_p(
        "2. Shapiro-Wilk Normality Pre-Testing: Distance error metrics (Haversine meters) and absolute time deviations (ETA seconds) are strictly non-negative "
        "(d ≥ 0) and inherently right-skewed under urban multipath conditions. Applying parametric Student's t-tests without testing distributional assumptions "
        "risks Type I errors. Therefore, the Shapiro-Wilk test (α = 0.05) is applied as a mandatory pre-test. When error distributions violate normality, "
        "the non-parametric Wilcoxon signed-rank test is applied against the median benchmark, ensuring rigorous inferential validity."
    )
    add_p(
        "3. One-Sample t-Test (User Acceptability & TAM): While individual Likert items are ordinal, composite scores formed by summing or averaging multiple items "
        "(e.g., 6 items for PU, 6 items for PEOU) satisfy interval properties under the Central Limit Theorem. Testing composite means against the 'Good' threshold "
        "(μ₀ = 3.41) using a one-sample t-test is standard practice in HCI and transit technology adoption studies (Davis, 1989), supported by Cronbach's alpha (≥ 0.70) "
        "for internal scale consistency."
    )
    add_p(
        "4. One-Way Repeated Measures ANOVA and Friedman Test: For passenger counting accuracy, the three measurement streams (IR-only, IR-directed vision, "
        "and manual observer ground truth) are recorded simultaneously on the exact same trip segments. They represent within-subject, repeated-measures data. "
        "Using independent-samples tests would constitute a statistical flaw. Repeated Measures ANOVA (with Mauchly's sphericity test and Greenhouse-Geisser correction) "
        "or the non-parametric Friedman test correctly controls for inter-trip ridership variance, followed by Bonferroni post-hoc comparisons to prove that IR-directed "
        "vision is significantly closer to ground truth than IR-only counting."
    )
    add_p(
        "5. Pearson r, Spearman ρ, R², MAE, and RMSE: For the Random Forest passenger load prediction model, Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE) "
        "provide intuitive, unpenalized and outlier-penalized metrics in passenger units. Pearson correlation (r) measures linear association, replaced by Spearman rank "
        "correlation (ρ) if residuals fail normality. Setting the coefficient of determination acceptance threshold at R² ≥ 0.50 represents a realistic, achievable target "
        "for a prototype system deployed across two vehicles, whereas expecting the R² = 0.739 reported by Rashvand et al. (2025) on a 1-year, 155-line municipal dataset "
        "would be statistically unrealistic for early-stage field trials."
    )
    add_p(
        "6. One-Sample Proportion z-Test: Commuter waiting marker display is a binary Bernoulli event (success vs. failure). With 20 test activations per session "
        "across ten sessions (n = 200 total trials), normal approximation conditions (n·p ≥ 5 and n·(1-p) ≥ 5) are well satisfied, justifying the one-sample proportion z-test "
        "against the p₀ = 0.90 reliability threshold."
    )

    # Table 4: Master Summary of Hypothesis Thresholds
    p_t4 = doc.add_paragraph()
    p_t4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t4 = p_t4.add_run("Table 4: Master Summary of Hypothesis Thresholds and Statistical Benchmarks")
    run_t4.font.bold = True

    t4_data = [
        ("Hypothesis / RQ", "Parameter / Metric", "Threshold Value", "Statistical Test", "Methodological Basis"),
        ("H1: System Acceptability (RQ 3)", "Mean ISO/IEC 25010 rating across 5 dimensions", "μ₀ ≥ 3.41", "One-sample t-test (one-tailed, α = 0.05)", "Lower boundary of 'Good' rating range on 5-point Likert scale"),
        ("H2: GPS Positional Accuracy (RQ 4.1)", "Mean Haversine error (meters) vs. reference device", "μ₀ < 13.0 m", "One-sample t-test / Wilcoxon signed-rank (one-tailed, α = 0.05)", "Upper bound of consumer GPS error under urban multipath conditions (Tomaštík et al., 2022)"),
        ("H3: ETA Computation Accuracy (RQ 4.4)", "Mean Absolute Deviation (MAD, seconds) vs. actual arrival", "μ₀ < 90.0 s", "One-sample t-test / Wilcoxon signed-rank (one-tailed, α = 0.05)", "Corresponds to 375–625 m vehicle displacement at 15–25 km/h corridor speeds"),
        ("H4: Passenger Counting Accuracy (RQ 4.2)", "Passenger counts across 3 conditions (IR-only, IR-directed vision, Observer)", "Omnibus p < 0.05; IR-directed vision closer to Ground Truth", "Repeated Measures ANOVA / Friedman test with Bonferroni post-hoc", "Establishes statistical superiority of IR-directed computer vision fusion over optical beam counting alone"),
        ("H4: ML Load Prediction (RQ 4.3)", "Coefficient of determination (R²) and Pearson r", "R² ≥ 0.50, p < 0.05", "Pearson r / Spearman ρ, F-test for regression significance", "Realistic operational acceptance floor calibrated to prototype training scale (Rashvand et al., 2025)"),
        ("H5: Commuter Technology Acceptance (RQ 3.2)", "Mean TAM PU and PEOU subscale ratings", "μ₀ ≥ 3.41", "One-sample t-test (one-tailed, α = 0.05)", "Indicates favorable adoption intent on 5-point Likert scale (Davis, 1989)"),
        ("RQ 4.5: Demand Marker Display Rate", "Marker display success percentage", "p₀ ≥ 0.90 (90%)", "One-sample proportion z-test (α = 0.05)", "Standard reliability floor for real-time paratransit notification services"),
        ("RQ 4.5: Demand Marker Display Latency", "Elapsed time (seconds) from button tap to map render", "< 2.0 seconds", "Descriptive mean ± SD vs. 2.0 s ceiling", "Firebase-mediated IoT real-time latency benchmark (Hasib et al., 2026; Kassim et al., 2022)")
    ]

    t4 = doc.add_table(rows=len(t4_data), cols=5)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4)

    for r_idx, row in enumerate(t4.rows):
        for c_idx, val in enumerate(t4_data[r_idx]):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            if r_idx == 0:
                set_cell_background(cell, "701C1C")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(9.5)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9F9F9")
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(9)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2("4. Detailed Inferential Procedures")
    add_p(
        "One-Sample t-Test (Hypotheses 1 and 5): The one-sample t-test determines whether the sample mean of user acceptance ratings differs "
        "significantly from a specified reference benchmark (μ₀ = 3.41). A one-tailed formulation is adopted because the alternative hypothesis asserts "
        "that mean acceptability ratings significantly exceed the 'Good' threshold rather than merely differ from it. For H1, tests are conducted across "
        "the five ISO/IEC 25010 characteristics (Functional Suitability, Usability, Reliability, Performance Efficiency, Security). For H5, tests are "
        "conducted separately on the TAM Perceived Usefulness and Perceived Ease of Use subscales. The null hypothesis is rejected when t > t_crit at (n - 1) df and α = 0.05."
    )
    add_p(
        "One-Sample t-Test and Wilcoxon Signed-Rank Test (Hypotheses 2 and 3): Positional error (Haversine distance in meters between FlowJeep vehicle GPS fixes "
        "and reference device coordinates at 10 fixed waypoints) and ETA error (absolute deviation in seconds between predicted arrival and actual arrival at 20 test points) "
        "are evaluated against operational ceilings (13.0 meters and 90.0 seconds, respectively). A one-tailed test evaluates whether the mean error is significantly below "
        "the performance ceiling. Prior to testing, the Shapiro-Wilk test evaluates normality. If normality is satisfied, the one-sample t-test is performed; if violated, "
        "the non-parametric Wilcoxon signed-rank test is applied against the median ceiling."
    )
    add_p(
        "One-Way Repeated Measures ANOVA and Friedman Test (Hypothesis 4 - Passenger Counting): Passenger counting accuracy is evaluated across three within-subject "
        "conditions recorded simultaneously on the same trip segments: (1) IR-only counts from the edge state machine, (2) IR-directed vision counts combining IR direction "
        "with YOLOv8n doorway person counts, and (3) field-observer ground-truth counts. Repeated measures ANOVA assesses whether significant differences exist across counting methods. "
        "Mauchly's test evaluates sphericity; if violated, the Greenhouse-Geisser correction is applied. If data violates normality, the Friedman test is used. "
        "Significant omnibus findings are followed by Bonferroni-adjusted post-hoc pairwise comparisons to verify that IR-directed vision counts exhibit significantly smaller "
        "deviations from ground truth than IR-only counts."
    )
    add_p(
        "Pearson Correlation and Coefficient of Determination (Hypothesis 4 - ML Load Prediction): The agreement between Random Forest model load predictions and "
        "observed passenger occupancy across corridor trip segments is quantified using Pearson's correlation coefficient (r) and the coefficient of determination (R²). "
        "If residuals violate normality under the Shapiro-Wilk test, Spearman's rank correlation (ρ) replaces Pearson's r. An F-test for regression significance determines "
        "whether R² differs significantly from zero, benchmarked against the R² ≥ 0.50 threshold."
    )
    add_p(
        "One-Sample Proportion z-Test and Latency Evaluation (Research Question 4.5): Real-time commuter waiting location marker display reliability is evaluated "
        "as a proportion problem. A one-sample proportion z-test assesses whether the marker display success rate significantly exceeds the 90% (p₀ = 0.90) threshold at α = 0.05: "
        "z = (p̂ - p₀) / sqrt(p₀(1 - p₀) / n). Marker display latency is summarized as mean elapsed time ± standard deviation and benchmarked against the < 2.0-second real-time ceiling."
    )

    add_heading_1("Multiple Constraints")
    add_p(
        "The engineering design, implementation, and deployment of FlowJeep are governed by multiple real-world constraints that shaped technical choices across all system layers:"
    )
    add_p(
        "1. Economic Constraints: Traditional jeepney operators such as MAVANODA operate with tight operating margins and minimal capital reserves. "
        "To ensure practical replicability, all hardware components were selected exclusively from low-cost, commercially available off-the-shelf catalog modules "
        "(ESP32-CAM, u-blox NEO-6M, E18-D80NK, Luat Air780E, XL4015), keeping the total allocated prototype hardware cost to approximately PHP 4,056.64 per vehicle "
        "(or PHP 3,056.64 when tapping directly into the vehicle's existing 12V battery system). "
        "The selection of the Luat Air780E LTE Cat-1 module (~PHP 350.00) rather than expensive industrial modems substantially lowers edge hardware expenses while providing reliable 4G data rates. "
        "On the software side, the system completely eliminates recurring proprietary licensing fees by utilizing open-source and free-tier technologies: React 19, TypeScript, "
        "Vite, Tailwind CSS, Leaflet, Capacitor, Python Flask, scikit-learn, Ultralytics YOLOv8, OpenStreetMap, OSRM, and Firebase Realtime Database. "
        "Packaging the application for Android via Capacitor avoids Apple App Store developer enrollment fees (US $99/year) during initial prototyping, while iOS commuters "
        "can access the identical interface via a responsive mobile web application. Cellular data costs are minimized through the use of MQTT over TLS, which transmits compact "
        "binary/JSON telemetry payloads and event-triggered snapshots rather than continuous video streams."
    )
    add_p(
        "To rigorously validate the economic feasibility of FlowJeep for jeepney operators and cooperatives (addressing Panel Member 3's recommendation), "
        "a comprehensive Cost-Benefit Analysis (CBA) was conducted based on operational data from the Malinta-Novaliches route, as presented in Table 8."
    )

    p_t8 = doc.add_paragraph()
    p_t8.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_t8 = p_t8.add_run("Table 8: Cost-Benefit Analysis (CBA) for FlowJeep On-Board Deployment (Per Vehicle)")
    run_t8.font.bold = True

    t8_headers = [("Parameter / Cost Category", "Cost / Savings Item", "Unit Cost / Value (PHP)", "Frequency", "Monthly Impact (PHP)", "Financial Rationale & Operational Assumptions")]
    t8_data = [
        ("Capital Expenditure (CapEx)", "On-Board Edge Hardware Prototype (Vehicle-Tapped)", "3,056.64", "One-Time", "--", "Complete 31-item hardware unit tapping jeepney 12V DC power; excludes standalone test battery."),
        ("Capital Expenditure (CapEx)", "Installation, Harnessing & Calibration", "500.00", "One-Time", "--", "Non-destructive mechanical installation on ceiling header, sensor alignment, and initial route setup."),
        ("Total Initial Investment", "Total CapEx per Jeepney", "3,556.64", "One-Time", "--", "Fully amortized over operational vehicle lifetime (>3 years)."),
        ("Operational Expenditure (OpEx)", "Cellular SIM IoT Data Subscription", "65.00", "Monthly", "-65.00", "IoT telemetry payload (50-100 KB/day) on flexible local prepaid data package (approx. PHP 50-75/mo)."),
        ("Operational Expenditure (OpEx)", "Preventive Maintenance & Lens Cleaning", "50.00", "Monthly", "-50.00", "Periodic lens wipe, screw tightening, and wire harness visual inspection by cooperative mechanic."),
        ("Total Recurring Costs", "Total OpEx per Jeepney", "115.00", "Monthly", "-115.00", "Negligible recurring operating burden representing <0.5% of gross monthly earnings."),
        ("Tangible Economic Benefit", "Cruising Fuel Reduction ('Patok' Avoidance)", "175.00 / day", "Daily (26 days/mo)", "+4,550.00", "Eliminates empty cruising along MacArthur Hwy seeking passengers; saves 2.7L diesel/day @ PHP 65.00/L."),
        ("Tangible Economic Benefit", "Terminal Dispatch & Barker Fee Reduction", "50.00 / day", "Daily (26 days/mo)", "+1,300.00", "Direct commuter waiting signals reduce reliance on informal terminal barkers who charge PHP 5-10 per dispatch."),
        ("Tangible Economic Benefit", "Increased Seat Turnover & Reduced Deadheading", "40.00 / day", "Daily (26 days/mo)", "+1,040.00", "Optimal capacity transparency allows passengers along intermediate stops to board quickly, increasing daily fares."),
        ("Gross Monthly Benefits", "Total Economic Gains Generated", "265.00 / day", "Monthly", "+6,890.00", "Direct gross operational savings and incremental fare revenues realized by operator/driver."),
        ("Net Monthly Economic Gain", "Net Financial Benefit (Benefits - OpEx)", "260.58 / day", "Monthly", "+6,775.00", "Net cash increase in driver/operator take-home earnings every month."),
        ("Financial Return Metric", "Payback Period (CapEx / Net Daily Benefit)", "--", "Amortization", "13.6 Days", "Initial hardware investment of PHP 3,556.64 is completely recovered within 14 operational days.")
    ]

    t8_table = doc.add_table(rows=1, cols=6)
    t8_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t8_table)
    h8_cells = t8_table.rows[0].cells
    for i, title in enumerate(t8_headers[0]):
        h8_cells[i].text = title
        set_cell_background(h8_cells[i], "1F2937")
        set_cell_margins(h8_cells[i], top=90, bottom=90, left=90, right=90)
        p = h8_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(8.5)
            run.font.name = 'Times New Roman'

    for r_idx, row_data in enumerate(t8_data):
        row = t8_table.add_row()
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            if c_idx in [2, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx in [3]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT

            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.0)
                if c_idx in [0, 1] or r_idx in [2, 5, 9, 10, 11]:
                    run.font.bold = True
            if r_idx in [2, 5]:
                set_cell_background(cell, "F3F4F6")
            elif r_idx in [9, 10, 11]:
                set_cell_background(cell, "ECFDF5")
            elif r_idx % 2 == 1:
                set_cell_background(cell, "F9FAFB")

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_p(
        "As demonstrated by the Cost-Benefit Analysis in Table 8, FlowJeep delivers a rapid payback period of less than 14 to 18 operational days. "
        "The initial capital outlay (PHP 3,056.64 for hardware plus PHP 500.00 installation) is rapidly amortized through daily diesel fuel savings "
        "(averaging 2.5 to 3.0 liters per day) achieved by curbing cruising behavior along MacArthur Highway and Paso de Blas. "
        "With negligible ongoing cellular data costs (PHP 65.00/month), each participating jeepney generates an estimated net financial dividend of "
        "over PHP 6,700.00 monthly in added take-home income, proving that the system is not only technically viable but highly economically attractive."
    )
    add_p(
        "2. Manufacturability Constraints: The on-board vehicle unit is designed for assembly using standard hand tools, modular pin interconnects, and non-destructive vehicle mounting, "
        "without requiring specialized PCB fabrication equipment or automated surface-mount assembly. Standard terminal blocks (2-pin 5.00mm for 12V power lines, 3-pin 5.08mm for IR sensors) "
        "and DuPont connectors accommodate 18 AWG stranded power wiring and 22 AWG signal wiring. The custom enclosure is 3D-printed using durable thermoplastic filament (PETG/ABS), "
        "allowing local fabrication, physical adjustments for varied jeepney doorway geometries, and rapid replacement of damaged physical parts."
    )
    add_p(
        "3. Health and Safety Constraints: Operating on public utility vehicles exposes electronic hardware to severe mechanical vibration, engine heat, road dust, and "
        "extreme automotive electrical transients. Electrical safety is safeguarded by a 3A fast-acting automotive blade fuse housed in an IP67 waterproof inline holder on the positive "
        "12V battery tap line, protecting the vehicle's electrical harness from overcurrent and short-circuit fires. An automotive-grade 1.5KE27CA bidirectional TVS diode clamps inductive load dumps "
        "and alternator voltage spikes up to 40V, while a 1N5408 diode provides reverse polarity protection against accidental inverted battery connections. A heavy-duty 12V latching rocker switch "
        "allows the driver to manually disconnect the unit when the engine is shut down, eliminating standby battery drainage during overnight layovers. The enclosure is sealed with a perimeter "
        "silicone gasket and PG7 waterproof cable entry glands to prevent moisture, dust, and diesel exhaust ingress."
    )
    add_p(
        "4. Environmental and Ethical Constraints: The vehicle unit draws power directly from the jeepney's 12V electrical system and incorporates no hazardous lithium-ion batteries, "
        "eliminating battery degradation, chemical disposal hazards, and in-cabin thermal runaway risks. On the ethical and privacy side, the system complies strictly with Republic Act No. 10173 "
        "(Data Privacy Act of 2012). Doorway camera snapshots are captured only upon IR beam interruptions, processed in volatile server memory by YOLOv8n to count detected bodies, and then permanently "
        "deleted from server storage within 24 hours. No facial recognition algorithms or biometric identifiers are implemented. Commuter 'I'm Waiting' signals are stored in Firebase as anonymous "
        "geographic coordinates without collecting user identities, phone numbers, or tracking individual commuter travel histories."
    )
    add_p(
        "5. Mechanism for Long-Term Sustainability: To satisfy Panel Member 3's mandate for an institutionalized sustainability mechanism, FlowJeep is architected "
        "around a cooperative co-ownership model with the Malinta-Valenzuela-Novaliches Transport Service Cooperative (MAVANODA). Rather than operating as an isolated, short-lived academic experiment, "
        "long-term operational viability is anchored on four institutional and technical pillars:"
    )
    add_p(
        "a. Cooperative Fleet Maintenance Pool: MAVANODA will establish a modest cooperative maintenance fund funded by a tiny daily deduction (PHP 2.00 to PHP 3.00 per vehicle per day) "
        "from participating drivers' daily savings. This collective pool covers emergency component replacements (e.g., replacement fuses, IR sensors, or wiring harnesses) without placing an upfront burden on individual drivers."
    )
    add_p(
        "b. Readily Available Off-the-Shelf Modular Spares: Every physical component in the BOM (Table 1) was deliberately selected from standard electronic catalog parts available locally in Manila "
        "(e.g., MakerLab Electronics, e-Gizmo, Shopee, Lazada) rather than proprietary custom ASICs. A cooperative mechanic trained during deployment can swap out a damaged IR sensor (PHP 120.00), "
        "buck regulator (PHP 75.00), or TVS diode (PHP 71.17) in under 15 minutes using a simple screwdriver, ensuring zero reliance on external specialized technical support."
    )
    add_p(
        "c. Telco Bulk Data Agreement: Rather than drivers managing individual SIM card top-ups, MAVANODA can leverage corporate IoT machine-to-machine (M2M) pooled data SIM packages "
        "from major Philippine telecommunication providers (Globe Telecom / Smart Communications), reducing monthly data connectivity expenses to under PHP 50.00 per vehicle while guaranteeing uninterrupted service."
    )
    add_p(
        "d. Open-Source Ecosystem and Academic Handover: All software codebases (C++ firmware, Python Flask vision backend, and React/Capacitor client frontend) are documented and released under "
        "permissive open-source licensing. Maintenance manuals and troubleshooting flowcharts will be transferred to MAVANODA officers and future PUP Computer Engineering capstone cohorts for ongoing feature expansion."
    )

    add_heading_1("3D Model")
    add_p(
        "The physical on-board vehicle unit is housed in a custom-designed, ruggedized enclosure engineered specifically for installation on Philippine traditional jeepneys. "
        "The enclosure accommodates the edge microcontroller, Luat Air780E cellular modem, GPS receiver, power regulation board, and terminal block interconnects, with dedicated apertures "
        "for the camera lens, PG7 cable glands, power switch, and antenna pigtails. Figures 5 through 9 present the orthogonal engineering views of the prototype enclosure:"
    )

    # 3D Model Figures Callouts
    for fig_num, fig_title in [
        ("Figure 5", "Front View of the Prototype Enclosure"),
        ("Figure 6", "Top View of the Prototype Enclosure"),
        ("Figure 7", "Back View of the Prototype Enclosure"),
        ("Figure 8", "Right Side View of the Prototype Enclosure"),
        ("Figure 9", "Left Side View of the Prototype Enclosure"),
    ]:
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_f = p_fig.add_run(f"{fig_num}: {fig_title}")
        run_f.font.bold = True
        run_f.font.italic = True
        p_desc = doc.add_paragraph()
        p_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_desc = p_desc.add_run(f"[Orthogonal CAD rendering corresponding to {fig_title}. Reflected in prototype housing design for Luat Air780E, ESP32, and OV3660 camera.]")
        run_desc.font.size = Pt(10)
        run_desc.font.italic = True
        run_desc.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # Save document directly to paper/manuscripts/Chapter 3_Revised.docx and Chapter 3.docx
    script_dir = os.path.dirname(os.path.abspath(__file__))
    manuscripts_dir = os.path.abspath(os.path.join(script_dir, "..", "manuscripts"))
    os.makedirs(manuscripts_dir, exist_ok=True)

    for target in ["Chapter 3_Revised.docx", "Chapter 3.docx"]:
        abs_target = os.path.join(manuscripts_dir, target)
        try:
            doc.save(abs_target)
            print(f"Successfully modified/saved: {abs_target}")
        except PermissionError:
            print(f"Warning: {target} is locked by Word; could not overwrite.")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_file = os.path.abspath(os.path.join(script_dir, "..", "manuscripts", "Chapter 3_Revised.docx"))
    build_chapter_3_docx(out_file)
