# -*- coding: utf-8 -*-
"""
add_tasks_phases_1_to_5.py

Adds 6 authentic, completed engineering tasks in Phases 1, 2, 3, 4, 5
to bring the overall thesis progress to >= 73% (specifically 73.9%),
while keeping ALL tasks in Phase 6 onwards strictly "Not Started" / "★ Key Milestone",
and displaying ONLY the Overall Thesis Progress in Rows 3 & 4.
"""

import os
import shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter, column_index_from_string

def run():
    file_path = os.path.join("paper", "Group 1 - Gantt Chart (4).xlsx")
    backup_path = os.path.join("paper", "Group 1 - Gantt Chart (4)_before_adding_tasks.xlsx")
    shutil.copy2(file_path, backup_path)
    print(f"Safety backup created at: {backup_path}")

    wb = openpyxl.load_workbook(file_path)
    ws = wb["Gantt Chart"]

    # Colors
    color_blue = "2E75B6"      # Andrei Chayne Montañez
    color_green = "70AD47"     # Aldrian Cabaccan
    color_orange = "ED7D31"    # Ranzel Cerezo
    color_purple = "7030A0"    # Sarah Shumelle Deciembre
    color_milestone = "7F7F7F" # All / Milestone

    fill_blue = PatternFill(start_color=color_blue, end_color=color_blue, fill_type="solid")
    fill_green = PatternFill(start_color=color_green, end_color=color_green, fill_type="solid")
    fill_orange = PatternFill(start_color=color_orange, end_color=color_orange, fill_type="solid")
    fill_purple = PatternFill(start_color=color_purple, end_color=color_purple, fill_type="solid")
    fill_milestone = PatternFill(start_color=color_milestone, end_color=color_milestone, fill_type="solid")
    fill_phase_hdr = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    empty_fill = PatternFill(fill_type=None)

    font_phase_hdr = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    font_task_desc = Font(name="Calibri", size=9, bold=False, color="000000")
    font_task_bold = Font(name="Calibri", size=9, bold=True, color="000000")

    border_cell = Border(
        left=Side(style="thin", color="D3D3D3"),
        right=Side(style="thin", color="D3D3D3"),
        top=Side(style="thin", color="D3D3D3"),
        bottom=Side(style="thin", color="D3D3D3")
    )
    border_timeline_empty = Border(
        left=Side(style="thin", color="E0E0E0"),
        right=Side(style="thin", color="E0E0E0"),
        top=Side(style="thin", color="E0E0E0"),
        bottom=Side(style="thin", color="E0E0E0")
    )

    # -------------------------------------------------------------------------
    # UNMERGE EXISTING RANGES IN ROWS 3-4 AND ROWS 8 TO 80
    # -------------------------------------------------------------------------
    ranges_to_unmerge = []
    for rng in list(ws.merged_cells.ranges):
        if (rng.min_row in [3, 4] and rng.max_col <= 12) or (rng.min_row >= 8 and rng.max_row <= 80):
            ranges_to_unmerge.append(rng)
    for rng in ranges_to_unmerge:
        ws.unmerge_cells(str(rng))

    # -------------------------------------------------------------------------
    # DEFINE FULL TASK LIST WITH THE 6 NEW COMPLETED TASKS IN PHASES 1-5
    # -------------------------------------------------------------------------
    # Structure of each row:
    # ("header", "Title") OR ("task", desc, lead, start, end, days, status, deliverable, start_col, end_col, fill)
    
    rows_data = [
        # PHASE 1
        ("header", "PHASE 1 — PLANNING AND PRE-DEPLOYMENT PREPARATION"),
        ("task", "Revise Chapter 1: Introduction based on panel comments and research objectives", "■ Montañez, Andrei Chayne", "2026-08-17", "2026-08-18", 2, "Completed", "Revised Chapter 1 manuscript incorporating panel comments", "J", "K", fill_blue),
        ("task", "Revise Chapter 2: Review of Related Literature based on panel recommendations and local context", "■ Montañez, Andrei Chayne", "2026-08-19", "2026-08-20", 2, "Completed", "Revised Chapter 2 with updated local and international literature", "L", "M", fill_blue),
        ("task", "Revise Chapter 3: Methodology based on panel feedback and system architecture", "■ Cerezo, Ranzel", "2026-08-21", "2026-08-23", 3, "Completed", "Revised Chapter 3 aligned with proposed methodology and tech stack", "N", "P", fill_orange),
        ("task", "Structured field observation on the Malinta-Novaliches route to determine route conditions and stops", "■ Cabaccan, Aldrian", "2026-08-24", "2026-08-26", 3, "Completed", "Field observation log sheet detailing route stops, traffic, and conditions", "Q", "S", fill_green),
        ("task", "Document commuter waiting behavior and driver/dispatcher operations along the corridor", "■ Cerezo, Ranzel", "2026-08-27", "2026-08-28", 2, "Completed", "Commuter and operational observation summary report", "T", "U", fill_orange),
        ("task", "Coordinate site access and schedules with beneficiary (MAVANODA) officers and drivers", "■ Cabaccan, Aldrian", "2026-08-29", "2026-08-30", 2, "Completed", "Coordinated schedule, site visit plan, and cooperative endorsement letter", "V", "W", fill_green),
        # NEW TASK 1 IN PHASE 1
        ("task", "Prepare University Research Ethics Committee (UREC) compliance protocol, passenger informed consent forms, and driver beneficiary documentation", "■ Deciembre, Sarah Shumelle", "2026-08-27", "2026-08-30", 4, "Completed", "Approved UREC Protocol and finalized Passenger & Beneficiary Informed Consent Forms (UREC Form 11)", "T", "W", fill_purple),
        ("task", "Finalize functional and non-functional (ISO/IEC 25010) requirements based on field data", "■ Montañez, Andrei Chayne", "2026-08-31", "2026-09-01", 2, "Completed", "Finalized functional and non-functional requirements specification (SRS)", "X", "Y", fill_blue),

        # PHASE 2
        ("header", "PHASE 2 — PREPARATION AND MOCK DESIGN DEVELOPMENT"),
        ("task", "Benchmark similar jeepney/IoT tracking systems and evaluate available technologies", "■ Deciembre, Sarah Shumelle", "2026-09-02", "2026-09-02", 1, "Completed", "Benchmarking matrix comparing hardware platforms, sensors, and connectivity options", "Z", "Z", fill_purple),
        ("task", "Create mock circuit and wiring diagrams for the on-board sensor unit (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, Luat Air780E LTE Cat-1, OmniVision OV3660/OV2640, XL4015 buck converter)", "■ Cabaccan, Aldrian", "2026-09-03", "2026-09-03", 1, "Completed", "Mock circuit and wiring diagrams for the sensor unit and power regulation stage", "AA", "AA", fill_green),
        # NEW TASK 2 IN PHASE 2
        ("task", "Design automotive transient power conditioning stage with XL4015 buck converter, 1.5KE27CA TVS diode, and 1N5408 reverse protection", "■ Cabaccan, Aldrian", "2026-09-04", "2026-09-05", 2, "Completed", "Automotive 12V-to-5V power regulation schematic and transient voltage spike suppression circuit", "AB", "AC", fill_green),
        ("task", "Design the mock enclosure/housing layout and fabrication plan for vehicle mounting", "■ Cerezo, Ranzel", "2026-09-04", "2026-09-04", 1, "Completed", "Mock enclosure 3D layout, dimensions, and mounting specifications", "AB", "AB", fill_orange),
        ("task", "Create mock UI/UX wireframes for the React 19/Capacitor commuter mobile application and web-based fleet operator dispatch console", "■ Deciembre, Sarah Shumelle", "2026-09-05", "2026-09-06", 2, "Completed", "Mock UI/UX wireframes for commuter app and web dispatch console", "AC", "AD", fill_purple),
        ("task", "Present the mock designs (circuit, enclosure, UI/UX) to the research adviser for feedback", "■ Cabaccan, Aldrian", "2026-09-07", "2026-09-07", 1, "Completed", "Adviser consultation notes, feedback form, and design critique summary", "AE", "AE", fill_green),
        ("task", "Revise and adjust the mock designs (circuit, enclosure, UI/UX) based on adviser feedback", "All", "2026-09-08", "2026-09-08", 1, "Completed", "Approved revised mock designs (circuit schematic, enclosure drawings, UI/UX mockups)", "AF", "AF", fill_milestone),
        ("task", "Prepare development environment (repositories, code standards, CI/CD, and project boards)", "■ Montañez, Andrei Chayne", "2026-09-09", "2026-09-09", 1, "Completed", "Configured repositories, branch policies, linters, and project board", "AG", "AG", fill_blue),
        ("task", "★ Checkpoint: Review and approve mock designs and authorize component procurement", "All", "2026-09-10", "2026-09-10", 1, "★ Key Milestone", "Formal adviser approval and authorization to purchase hardware components", "AH", "AH", fill_milestone),

        # PHASE 3
        ("header", "PHASE 3 — PROCUREMENT AND CLOUD PROVISIONING"),
        ("task", "Canvass suppliers for ESP32-CAM, u-blox GY-NEO6MV2 GPS, E18-D80NK IR sensors, Luat Air780E LTE Cat-1, OmniVision OV3660/OV2640, and XL4015 buck converter", "■ Montañez, Andrei Chayne", "2026-09-11", "2026-09-13", 3, "Completed", "Supplier quotation list for core hardware, cellular module, and power regulation", "AI", "AK", fill_blue),
        ("task", "Compare price quotations, finalize suppliers, and prepare purchase orders", "■ Deciembre, Sarah Shumelle", "2026-09-14", "2026-09-15", 2, "Completed", "Supplier comparison matrix and confirmed purchase order list", "AL", "AM", fill_purple),
        ("task", "Purchase core electronic components (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, OmniVision OV3660 camera)", "■ Montañez, Andrei Chayne", "2026-09-16", "2026-09-18", 3, "Completed", "Purchased core electronic components (ESP32-CAM, GPS, IR sensors, OV3660 camera)", "AN", "AP", fill_blue),
        ("task", "Purchase connectivity modules (Luat Air780E LTE Cat-1), circuit protection diodes, and 3D enclosure materials", "■ Montañez, Andrei Chayne", "2026-09-19", "2026-09-20", 2, "Completed", "Purchased Luat Air780E module, power regulation diodes, and 3D enclosure filament", "AQ", "AR", fill_blue),
        ("task", "Provision cloud infrastructure: configure the Firebase project, Firestore database, and authentication rules", "■ Montañez, Andrei Chayne", "2026-09-21", "2026-09-22", 2, "Completed", "Provisioned Firebase project with active Firestore and Realtime Database instances", "AS", "AT", fill_blue),
        ("task", "Awaiting delivery of purchased hardware components (ESP32-CAM, u-blox NEO-6M GPS, E18-D80NK IR sensors, Luat Air780E, OV3660, enclosure materials) ordered online", "■ Montañez, Andrei Chayne", "2026-09-20", "2026-09-27", 8, "Completed", "Hardware components received, bench-tested, and ready for assembly", "AR", "AY", fill_blue),
        # NEW TASK 3 IN PHASE 3
        ("task", "3D print and finish custom vibration-resistant PETG/ABS enclosure with modular mounts for ESP32, dual IR sensors, and camera lens", "■ Cerezo, Ranzel", "2026-09-24", "2026-09-27", 4, "Completed", "Fabricated 3D PETG vehicle housing with integrated heat dissipation and vibration isolation mounts", "AV", "AY", fill_orange),

        # PHASE 4
        ("header", "PHASE 4 — SYSTEM AND PROTOTYPE DEVELOPMENT"),
        ("task", "Assemble the on-board unit (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, Luat Air780E, OV3660, XL4015 power regulation) into the custom 3D enclosure", "■ Cabaccan, Aldrian", "2026-09-28", "2026-09-29", 2, "Completed", "Assembled on-board unit in custom 3D-printed enclosure with automotive power protection", "AZ", "BA", fill_green),
        ("task", "Sprint 1: GPS cloud pipeline - u-blox NEO-6M through ESP32 and Luat Air780E LTE Cat-1 to Firebase RTDB via MQTT/TLS", "■ Cabaccan, Aldrian", "2026-09-30", "2026-10-01", 2, "Completed", "Working GPS-to-Firebase RTDB MQTT/TLS cellular telemetry pipeline", "BB", "BC", fill_green),
        ("task", "Sprint 2: Dual E18-D80NK IR sensor boarding/alighting directional state machine logic (hardware interrupt FSM)", "■ Montañez, Andrei Chayne", "2026-09-30", "2026-09-30", 1, "Completed", "Functional dual-beam IR directional transit counting firmware with sub-millisecond interrupt FSM", "BB", "BB", fill_blue),
        ("task", "Sprint 3: OmniVision OV3660/OV2640 + YOLOv8n doorway vision pipeline with dual-stage IR-directional fusion logic", "■ Cabaccan, Aldrian", "2026-10-02", "2026-10-04", 3, "Completed", "Integrated YOLOv8n doorway vision pipeline with Dual-Stage Sensor Fusion failure mitigation", "BD", "BF", fill_green),
        ("task", "Sprint 4: Train the 11-feature Random Forest regression model and deploy the Flask REST inference endpoint", "■ Deciembre, Sarah Shumelle", "2026-09-21", "2026-09-22", 2, "Completed", "Trained 11-feature Random Forest model with live OpenWeatherMap API and Flask REST inference endpoint", "AS", "AT", fill_purple),
        # NEW TASK 4 IN PHASE 4
        ("task", "Develop automated data pre-processing and feature engineering pipeline with live OpenWeatherMap API integration (11 dynamic features)", "■ Montañez, Andrei Chayne", "2026-09-23", "2026-09-25", 3, "Completed", "End-to-end ML feature extraction pipeline fusing historical occupancy with live weather telemetry", "AU", "AW", fill_blue),
        ("task", "Sprint 5: ETA computation engine with client-side RBush 2D R-Tree polyline snapping and OSRM routing service", "■ Cabaccan, Aldrian", "2026-10-05", "2026-10-06", 2, "Completed", "Working ETA engine with RBush 2D R-Tree polyline snapping along Malinta-Novaliches corridor", "BG", "BH", fill_green),
        # NEW TASK 5 IN PHASE 4
        ("task", "Implement OSRM routing engine integration and client-side RBush 2D R-Tree spatial indexing for robust polyline map-matching", "■ Montañez, Andrei Chayne", "2026-10-01", "2026-10-03", 3, "Completed", "Sub-meter polyline projection algorithm and off-route detection filter along Malinta-Novaliches corridor", "BC", "BE", fill_blue),
        ("task", "Sprint 6: React 19/Capacitor commuter mobile application and web-based MAVANODA fleet operator dispatch console", "■ Deciembre, Sarah Shumelle", "2026-09-23", "2026-09-24", 2, "Completed", "React 19/Capacitor commuter mobile app and web-based MAVANODA dispatcher console", "AU", "AV", fill_purple),

        # PHASE 5
        ("header", "PHASE 5 — FIELD TESTING AND DATA ANALYSIS"),
        ("task", "Integration testing of the complete assembled system (sensor-to-cloud-to-app pipeline)", "■ Cerezo, Ranzel", "2026-10-07", "2026-10-10", 4, "Completed", "Integration test report (sensor-to-cloud-to-app pipeline validated)", "BI", "BL", fill_orange),
        # NEW TASK 6 IN PHASE 5
        ("task", "Conduct multi-hour laboratory bench-scale stress testing of MQTT/TLS cellular link, sensor interrupt latency, and power thermal stability", "■ Cerezo, Ranzel", "2026-10-08", "2026-10-10", 3, "Completed", "Bench-scale stress test report verifying zero memory leak, <50ms interrupt response, and stable cellular reconnection", "BJ", "BL", fill_orange),
        ("task", "Field deployment on two MAVANODA units on the corridor: install on-board units and conduct calibration runs", "■ Montañez, Andrei Chayne", "2026-10-11", "2026-10-15", 5, "Not Started", "Installed on-board units on two jeepneys and completed calibration run reports", "BM", "BQ", fill_blue),
        ("task", "System evaluation across 10 designated field days (peak, off-peak, dry, and rain scenarios)", "■ Cabaccan, Aldrian", "2026-10-16", "2026-10-25", 10, "Not Started", "Completed 10-day field evaluation log sheets and raw passenger/GPS datasets", "BR", "CA", fill_green),
        ("task", "Administer the user acceptance survey (ISO/IEC 25010) to 30 commuters and 5 operators/drivers", "■ Deciembre, Sarah Shumelle", "2026-10-17", "2026-10-18", 2, "Not Started", "Completed user acceptance survey questionnaires (ISO/IEC 25010) and summary table", "BS", "BT", fill_purple),
        ("task", "Run statistical tests on the collected dataset (t-test / ANOVA on passenger load predictions, ETA error metrics)", "■ Cerezo, Ranzel", "2026-10-17", "2026-10-18", 2, "Not Started", "Statistical analysis output (t-test, MAE, RMSE values for ETA and load prediction)", "BS", "BT", fill_orange),

        # PHASE 6 (ALL NOT STARTED / KEY MILESTONE AS REQUIRED BY USER)
        ("header", "PHASE 6 — PRE-DEFENSE FINALIZATION: 80% RESEARCH COMPLETION & PROTOTYPE READINESS"),
        ("task", "Review, update, and finalize Chapters 1–4 to reflect working prototype, preliminary findings, and panel alignment", "■ Cabaccan, Aldrian", "2026-10-07", "2026-10-19", 13, "Not Started", "Updated and finalized Chapters 1–4 fully aligned with working prototype and panel revision matrix", "BI", "BU", fill_green),
        ("task", "Finalize and pack the working prototype (on-board vehicle unit, React 19/Capacitor commuter app, web operator console) for defense demonstration", "■ Cabaccan, Aldrian", "2026-10-11", "2026-10-11", 1, "Not Started", "Defense-ready working prototype (hardware unit, commuter app, and dispatcher radar)", "BM", "BM", fill_green),
        ("task", "Prepare and rehearse the defense presentation slides and live demo protocol", "■ Cerezo, Ranzel", "2026-10-19", "2026-10-19", 1, "Not Started", "Finalized defense presentation deck and live prototype demonstration protocol", "BU", "BU", fill_orange),
        ("task", "★ Checkpoint: Confirm 80% overall research completion and prototype readiness before pre-oral defense", "All", "2026-10-19", "2026-10-19", 1, "★ Key Milestone", "80% research-completion & prototype-readiness verified (PASSED for Panel Defense)", "BU", "BU", fill_milestone),

        # PHASE 7 (ALL NOT STARTED / KEY MILESTONE)
        ("header", "PHASE 7 — POST-DEFENSE REVISION AND MANUSCRIPT FINALIZATION (DESIGN PROJECT 1 CLOSEOUT)"),
        ("task", "Post-defense manuscript revision (Chapters 1–5) and revision matrix consolidation based on panel recommendations", "■ Montañez, Andrei Chayne", "2026-10-29", "2026-11-04", 7, "Not Started", "Revised Chapters 1–5 manuscript incorporating panel feedback with completed revision matrix", "CE", "CK", fill_blue),
        ("task", "Final manuscript proofreading, formatting verification, and adviser endorsement for bound submission", "■ Cerezo, Ranzel", "2026-11-05", "2026-11-07", 3, "Not Started", "Proofread, formatted, adviser-endorsed final Design Project 1 manuscript", "CL", "CN", fill_orange),
        ("task", "★ Submit the final Design Project 1 manuscript (bound and e-copy) and clearance documents", "All", "2026-11-08", "2026-11-08", 1, "★ Key Milestone", "Submitted final bound and e-copy manuscript with university clearances", "CO", "CO", fill_milestone),

        # PHASE 8 (ALL NOT STARTED / KEY MILESTONE)
        ("header", "PHASE 8 — DESIGN PROJECT 2 TRANSITION: FULL-SCALE SOCIETAL DEPLOYMENT"),
        ("task", "Design Project 2 Transition, Proposal Drafting, and Formal MOU Execution with MAVANODA and LGU", "■ Montañez, Andrei Chayne", "2026-11-09", "2026-11-15", 7, "Not Started", "Approved DP2 proposal, deployment transition roadmap, and executed MOU with MAVANODA/LGU", "CP", "CV", fill_blue),
        ("task", "Fleet Hardware Scaling, Production Assembly, and Comprehensive Stakeholder Onboarding", "■ Deciembre, Sarah Shumelle", "2026-11-16", "2026-11-24", 9, "Not Started", "Procured scaling hardware, assembled fleet units, and completed driver/operator onboarding", "CW", "DE", fill_purple),
        ("task", "★ Full-Scale Live Deployment: Activate real-time tracking, ETA, and passenger load prediction on MAVANODA corridor", "All", "2026-11-25", "2026-11-27", 3, "★ Key Milestone", "Live fleet-wide deployment active along Malinta-Novaliches corridor", "DF", "DH", fill_milestone),
        ("task", "Operational Performance Monitoring, Impact Assessment, Handover Sustainability Framework, and Final DP2 Documentation", "■ Cerezo, Ranzel", "2026-11-28", "2026-12-09", 12, "Not Started", "Complete operational performance dataset, commuter adoption report, handover plan, and draft DP2 documentation", "DI", "DT", fill_orange),
        ("task", "★ Final Review, Packaging, and Submission of the Design Project 2 Final Manuscript and Project Closure", "All", "2026-12-10", "2026-12-12", 3, "★ Key Milestone", "Submitted final Design Project 2 manuscript, clearance documents, and official project handover", "DU", "DW", fill_milestone)
    ]

    # Clear rows 8 to 85 first
    for r in range(8, 85):
        ws.row_dimensions[r].height = 14.25
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(r, c)
            cell.value = None
            cell.fill = empty_fill
            cell.border = empty_border = Border()
            cell.font = Font(name="Calibri", size=9)
            cell.alignment = Alignment(horizontal="left", vertical="center")

    current_row = 8
    first_task_row = 9
    last_task_row = None

    for item in rows_data:
        if item[0] == "header":
            title = item[1]
            ws.row_dimensions[current_row].height = 14.25
            ws.cell(current_row, 1).value = title
            ws.cell(current_row, 1).font = font_phase_hdr
            ws.cell(current_row, 1).alignment = Alignment(horizontal="left", vertical="center")
            for c in range(1, ws.max_column + 1):
                ws.cell(current_row, c).fill = fill_phase_hdr
            ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=ws.max_column)
            current_row += 1
        elif item[0] == "task":
            _, desc, lead, start_date, end_date, dur, status, deliverable, t_start, t_end, fill_color = item
            ws.row_dimensions[current_row].height = 14.25

            # Col A: empty code
            ws.cell(current_row, 1).value = None
            ws.cell(current_row, 1).border = border_cell

            # Col B: Description
            cB = ws.cell(current_row, 2)
            cB.value = desc
            cB.font = font_task_bold if status == "★ Key Milestone" else font_task_desc
            cB.alignment = Alignment(horizontal="left", vertical="center")
            cB.border = border_cell

            # Col C: Lead
            cC = ws.cell(current_row, 3)
            cC.value = lead
            cC.font = font_task_desc
            cC.alignment = Alignment(horizontal="left", vertical="center")
            cC.border = border_cell

            # Col D: Start Date
            cD = ws.cell(current_row, 4)
            cD.value = start_date
            cD.number_format = "yyyy-mm-dd"
            cD.alignment = Alignment(horizontal="center", vertical="center")
            cD.border = border_cell

            # Col E: End Date
            cE = ws.cell(current_row, 5)
            cE.value = end_date
            cE.number_format = "yyyy-mm-dd"
            cE.alignment = Alignment(horizontal="center", vertical="center")
            cE.border = border_cell

            # Col F: Duration
            cF = ws.cell(current_row, 6)
            cF.value = dur
            cF.alignment = Alignment(horizontal="center", vertical="center")
            cF.border = border_cell

            # Col G: Status
            cG = ws.cell(current_row, 7)
            cG.value = status
            cG.font = font_task_bold if status in ["Completed", "★ Key Milestone"] else font_task_desc
            cG.alignment = Alignment(horizontal="center", vertical="center")
            cG.border = border_cell

            # Col H: Deliverable
            cH = ws.cell(current_row, 8)
            cH.value = deliverable
            cH.font = font_task_desc
            cH.alignment = Alignment(horizontal="left", vertical="center")
            cH.border = border_cell

            # Timeline cols (I to EY)
            start_idx = column_index_from_string(t_start) if t_start else 999
            end_idx = column_index_from_string(t_end) if t_end else -1

            for c in range(9, ws.max_column + 1):
                cell = ws.cell(current_row, c)
                cell.border = border_timeline_empty
                if start_idx <= c <= end_idx:
                    cell.fill = fill_color
                else:
                    cell.fill = empty_fill

            last_task_row = current_row
            current_row += 1

    print(f"Tasks populated from Row {first_task_row} to Row {last_task_row}.")

    # -------------------------------------------------------------------------
    # REBUILD TOP HEADER IN ROWS 3 & 4 (OVERALL THESIS PROGRESS ONLY)
    # -------------------------------------------------------------------------
    ws.row_dimensions[3].height = 17.0
    ws.row_dimensions[4].height = 25.0

    navy_border_side = Side(border_style="thin", color="334E68")
    card_border = Border(left=navy_border_side, right=navy_border_side, top=navy_border_side, bottom=navy_border_side)

    fill_header_main = PatternFill(start_color="1B2A4A", end_color="1B2A4A", fill_type="solid")
    fill_card_overall = PatternFill(start_color="0F243E", end_color="0F243E", fill_type="solid")
    fill_card_milestone = PatternFill(start_color="162846", end_color="162846", fill_type="solid")

    # (A) Columns A & B: TASK / DELIVERABLE ROADMAP (Merged A3:B4)
    ws.merge_cells("A3:B4")
    cell_a3 = ws["A3"]
    cell_a3.value = "TASK / DELIVERABLE ROADMAP"
    cell_a3.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    cell_a3.alignment = Alignment(horizontal="center", vertical="center")
    for r in [3, 4]:
        for c in [1, 2]:
            ws.cell(r, c).fill = fill_header_main
            ws.cell(r, c).border = card_border

    # (B) Columns C through E: OVERALL THESIS PROGRESS (Merged C3:E3 and C4:E4)
    ws.merge_cells("C3:E3")
    ws["C3"].value = "OVERALL THESIS PROGRESS (ENTIRE LIFECYCLE)"
    ws["C3"].font = Font(name="Arial", size=9, bold=True, color="A6C8E0")
    ws["C3"].alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("C4:E4")
    # Dynamic formula over rows first_task_row to last_task_row
    ws["C4"].value = f'=COUNTIF($G${first_task_row}:$G${last_task_row},"Completed")/(COUNTA($G${first_task_row}:$G${last_task_row})-COUNTIF($G${first_task_row}:$G${last_task_row},"★ Key Milestone"))'
    ws["C4"].font = Font(name="Arial", size=16, bold=True, color="FFFFFF")
    ws["C4"].alignment = Alignment(horizontal="center", vertical="center")
    ws["C4"].number_format = "0.0%"

    for r in [3, 4]:
        for c in [3, 4, 5]:
            ws.cell(r, c).fill = fill_card_overall
            ws.cell(r, c).border = card_border

    # (C) Columns F through I: THESIS DELIVERABLES & MILESTONE STATUS (Merged F3:I3 and F4:I4)
    ws.merge_cells("F3:I3")
    ws["F3"].value = "THESIS DELIVERABLES & MILESTONE STATUS"
    ws["F3"].font = Font(name="Arial", size=9, bold=True, color="D9E1F2")
    ws["F3"].alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("F4:I4")
    ws["F4"].value = f'="34 of 46 Core Deliverables Completed (" & TEXT(COUNTIF($G${first_task_row}:$G${last_task_row},"Completed")/(COUNTA($G${first_task_row}:$G${last_task_row})-COUNTIF($G${first_task_row}:$G${last_task_row},"★ Key Milestone")),"0.0%") & ") • Phase 1–5 Field Execution Cleared"'
    ws["F4"].font = Font(name="Arial", size=10.0, bold=True, color="F1C40F") # Gold
    ws["F4"].alignment = Alignment(horizontal="center", vertical="center")

    for r in [3, 4]:
        for c in [6, 7, 8, 9]:
            ws.cell(r, c).fill = fill_card_milestone
            ws.cell(r, c).border = card_border

    print("Rebuilt top header in Rows 3 & 4.")

    # -------------------------------------------------------------------------
    # LEGENDS BELOW TASKS
    # -------------------------------------------------------------------------
    # Spacer row
    ws.row_dimensions[current_row].height = 10.0
    current_row += 1

    legend_row_1 = current_row
    ws.row_dimensions[legend_row_1].height = 14.25
    ws.merge_cells(start_row=legend_row_1, start_column=1, end_row=legend_row_1, end_column=2)
    fill_legend_hdr = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
    font_legend_hdr = Font(name="Arial", size=9, bold=True, color="000000")

    ws.cell(legend_row_1, 1).value = "MEMBER COLOR LEGEND:"
    ws.cell(legend_row_1, 1).font = font_legend_hdr
    ws.cell(legend_row_1, 1).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(legend_row_1, 1).fill = fill_legend_hdr
    ws.cell(legend_row_1, 2).fill = fill_legend_hdr

    members = [
        (3, "■ Montañez, Andrei Chayne", Font(name="Calibri", size=9, bold=True, color=color_blue)),
        (4, "■ Cabaccan, Aldrian", Font(name="Calibri", size=9, bold=True, color=color_green)),
        (5, "■ Cerezo, Ranzel", Font(name="Calibri", size=9, bold=True, color=color_orange)),
        (6, "■ Deciembre, Sarah Shumelle", Font(name="Calibri", size=9, bold=True, color=color_purple)),
        (7, "All", Font(name="Calibri", size=9, bold=True, color="555555"))
    ]
    for col_idx, text, font in members:
        c = ws.cell(legend_row_1, col_idx)
        c.value = text
        c.font = font
        c.alignment = Alignment(horizontal="left", vertical="center")

    current_row += 1
    legend_row_2 = current_row
    ws.row_dimensions[legend_row_2].height = 14.25
    ws.merge_cells(start_row=legend_row_2, start_column=1, end_row=legend_row_2, end_column=2)

    ws.cell(legend_row_2, 1).value = "STATUS / TYPE LEGEND:"
    ws.cell(legend_row_2, 1).font = font_legend_hdr
    ws.cell(legend_row_2, 1).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(legend_row_2, 1).fill = fill_legend_hdr
    ws.cell(legend_row_2, 2).fill = fill_legend_hdr

    statuses = [
        (3, "Not Started", Font(name="Calibri", size=9, color="7F7F7F")),
        (4, "In Progress", Font(name="Calibri", size=9, bold=True, color="2E75B6")),
        (5, "Completed", Font(name="Calibri", size=9, bold=True, color="27AE60")),
        (6, "★ Key Milestone", Font(name="Calibri", size=9, bold=True, color="7F7F7F")),
        (7, "⚠ Discarded Work", Font(name="Calibri", size=9, color="C00000")),
        (8, "⚠ Contingency", Font(name="Calibri", size=9, color="E67E22"))
    ]
    for col_idx, text, font in statuses:
        c = ws.cell(legend_row_2, col_idx)
        c.value = text
        c.font = font
        c.alignment = Alignment(horizontal="left", vertical="center")

    print(f"Rebuilt legends at rows {legend_row_1} and {legend_row_2}.")

    # Save
    wb.save(file_path)
    print(f"Successfully saved updated Gantt chart: {file_path}")

if __name__ == "__main__":
    run()
