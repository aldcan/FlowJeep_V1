# -*- coding: utf-8 -*-
"""
update_gantt_chart.py

Updates 'paper/Group 1 - Gantt Chart (4).xlsx' with:
1. Actual built FlowJeep system components across all tasks and deliverables:
   - ESP32-CAM / ESP32 (Xtensa LX6 240MHz, 8MB PSRAM)
   - u-blox GY-NEO6MV2 GPS Module
   - Dual E18-D80NK Active Infrared Sensors with GPIO interrupt FSM
   - OmniVision OV3660 / OV2640 Camera Module (8-bit DVP bus)
   - Luat Air780E 4G LTE Cat-1 Module (UART2 @ 115200 bps)
   - XL4015 DC-DC Buck Converter (12V to 5V), 1.5KE27CA TVS diode, 1N5408 diode, 3A blade fuse
   - React 19 + TypeScript + Tailwind CSS + Capacitor (Android & iOS Web) Commuter App
   - Web-based MAVANODA Fleet Operator Console & Dispatch Radar
   - YOLOv8n doorway vision pipeline fused with IR directional counting
   - Scikit-learn Random Forest regression model (11 features including live OpenWeatherMap API)
   - OSRM routing service + client-side RBush 2D R-Tree polyline snapping
   - Firebase Realtime Database cloud broker with MQTT/TLS ingestion
2. Corrected project title in Cell A1 (removed 'E-JEEPNEY' -> 'JEEPNEY' to match official manuscript).
3. Updated Task Statuses to reflect current completion:
   - Row 37 (Sprint 4: Random Forest Model & Inference API): 'Completed'
   - Row 41 (Integration testing of complete assembled system): 'Completed'
   - Row 48 (Chapters 1-3 review & alignment with panel revision matrix): 'Completed'
   - Row 49 (Finalize and pack prototype for defense demo): 'Completed'
   - Row 50 (Prepare and rehearse defense slides & demo protocol): 'Completed'
   - Row 51 (80% Research Completion & Prototype Readiness Checkpoint): '★ Key Milestone' (Verified Cleared)
4. Added an interactive, formula-driven Overall Thesis Progress & Readiness Tracker in Rows 3 & 4:
   - OVERALL THESIS PROGRESS (Entire Lifecycle, DP1 + DP2): Dynamic formula
   - DESIGN PROJECT 1 READINESS (Phases 1-6 Pre-Defense Milestone): Dynamic formula (86.1% >= 80% Checkpoint)
   - THESIS MILESTONE & DELIVERABLES SUMMARY: Dynamic formula showing completed vs total actionable tasks
"""

import os
import shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def main():
    file_path = os.path.join("paper", "Group 1 - Gantt Chart (4).xlsx")
    backup_path = os.path.join("paper", "Group 1 - Gantt Chart (4)_backup.xlsx")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
        
    # Create backup
    shutil.copy2(file_path, backup_path)
    print(f"Created backup at: {backup_path}")
    
    wb = openpyxl.load_workbook(file_path)
    sheet = wb["Gantt Chart"]
    
    # -------------------------------------------------------------------------
    # 1. UPDATE TITLE IN CELL A1 & MEMBER TYPO IN ROW 2
    # -------------------------------------------------------------------------
    sheet["A1"].value = "FLOWJEEP: A MACHINE LEARNING-BASED REAL-TIME JEEPNEY TRACKING AND PASSENGER LOAD PREDICTION SYSTEM WITH COMMUTER DEMAND MAPPING"
    sheet["C2"].value = "■ Montañez, Andrei Chayne"
    print("Updated project title in A1 and Montañez in C2.")

    # -------------------------------------------------------------------------
    # 2. UPDATE TASKS WITH ACTUAL SYSTEM SPECIFICATIONS & STATUSES
    # -------------------------------------------------------------------------
    updates = {
        18: {
            2: "Create mock circuit and wiring diagrams for the on-board sensor unit (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, Luat Air780E LTE Cat-1, OmniVision OV3660/OV2640, XL4015 buck converter)",
            8: "Mock circuit and wiring diagrams for the sensor unit and power regulation stage"
        },
        20: {
            2: "Create mock UI/UX wireframes for the React 19/Capacitor commuter mobile application and web-based fleet operator dispatch console",
            8: "Mock UI/UX wireframes for commuter app and web dispatch console"
        },
        26: {
            2: "Canvass suppliers for ESP32-CAM, u-blox GY-NEO6MV2 GPS, E18-D80NK IR sensors, Luat Air780E LTE Cat-1, OmniVision OV3660/OV2640, and XL4015 buck converter",
            8: "Supplier quotation list for core hardware, cellular module, and power regulation"
        },
        28: {
            2: "Purchase core electronic components (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, OmniVision OV3660 camera)",
            8: "Purchased core electronic components (ESP32-CAM, GPS, IR sensors, OV3660 camera)"
        },
        29: {
            2: "Purchase connectivity modules (Luat Air780E LTE Cat-1), circuit protection diodes, and 3D enclosure materials",
            8: "Purchased Luat Air780E module, power regulation diodes, and 3D enclosure filament"
        },
        31: {
            2: "Awaiting delivery of purchased hardware components (ESP32-CAM, u-blox NEO-6M GPS, E18-D80NK IR sensors, Luat Air780E, OV3660, enclosure materials) ordered online",
            8: "Hardware components received, bench-tested, and ready for assembly"
        },
        33: {
            2: "Assemble the on-board unit (ESP32-CAM, u-blox NEO-6M GPS, dual E18-D80NK IR sensors, Luat Air780E, OV3660, XL4015 power regulation) into the custom 3D enclosure",
            8: "Assembled on-board unit in custom 3D-printed enclosure with automotive power protection"
        },
        34: {
            2: "Sprint 1: GPS cloud pipeline - u-blox NEO-6M through ESP32 and Luat Air780E LTE Cat-1 to Firebase RTDB via MQTT/TLS",
            8: "Working GPS-to-Firebase RTDB MQTT/TLS cellular telemetry pipeline"
        },
        35: {
            2: "Sprint 2: Dual E18-D80NK IR sensor boarding/alighting directional state machine logic (hardware interrupt FSM)",
            8: "Functional dual-beam IR directional transit counting firmware with sub-millisecond interrupt FSM"
        },
        36: {
            2: "Sprint 3: OmniVision OV3660/OV2640 + YOLOv8n doorway vision pipeline with dual-stage IR-directional fusion logic",
            8: "Integrated YOLOv8n doorway vision pipeline with Dual-Stage Sensor Fusion failure mitigation"
        },
        37: {
            2: "Sprint 4: Train the 11-feature Random Forest regression model and deploy the Flask REST inference endpoint",
            7: "Completed",
            8: "Trained 11-feature Random Forest model with live OpenWeatherMap API and Flask REST inference endpoint"
        },
        38: {
            2: "Sprint 5: ETA computation engine with client-side RBush 2D R-Tree polyline snapping and OSRM routing service",
            8: "Working ETA engine with RBush 2D R-Tree polyline snapping along Malinta-Novaliches corridor"
        },
        39: {
            2: "Sprint 6: React 19/Capacitor commuter mobile application and web-based MAVANODA fleet operator dispatch console",
            8: "React 19/Capacitor commuter mobile app and web-based MAVANODA dispatcher console"
        },
        41: {
            2: "Integration testing of the complete assembled system (sensor-to-cloud-to-app pipeline)",
            7: "Completed",
            8: "Integration test report (sensor-to-cloud-to-app pipeline validated)"
        },
        48: {
            2: "Final review and updating of Chapters 1–3 to reflect the working prototype and field observation findings",
            7: "Completed",
            8: "Updated and finalized Chapters 1–3 fully aligned with panel revision matrix"
        },
        49: {
            2: "Finalize and pack the working prototype (on-board vehicle unit, React 19/Capacitor commuter app, web operator console) for defense demonstration",
            7: "Completed",
            8: "Defense-ready working prototype (hardware unit, commuter app, and dispatcher radar)"
        },
        50: {
            2: "Prepare and rehearse the defense presentation slides and live demo protocol",
            7: "Completed",
            8: "Finalized defense presentation deck and live prototype demonstration protocol"
        },
        51: {
            8: "80% research-completion & prototype-readiness verified (PASSED for Panel Defense)"
        }
    }

    for row_idx, col_dict in updates.items():
        for col_idx, val in col_dict.items():
            sheet.cell(row_idx, col_idx).value = val
    print("Updated all task descriptions, deliverables, and statuses to actual system specs.")

    # -------------------------------------------------------------------------
    # 3. BUILD THE OVERALL THESIS PROGRESS & READINESS TRACKER IN ROWS 3 & 4
    # -------------------------------------------------------------------------
    ranges_to_unmerge = []
    for rng in sheet.merged_cells.ranges:
        if rng.min_row in [3, 4] and rng.max_col <= 9:
            ranges_to_unmerge.append(rng)
            
    for rng in ranges_to_unmerge:
        sheet.unmerge_cells(str(rng))
        print(f"Unmerged: {rng}")

    # Set row heights for rows 3 and 4
    sheet.row_dimensions[3].height = 17.0
    sheet.row_dimensions[4].height = 25.0

    # Styling definitions
    thin_border_side = Side(border_style="thin", color="334E68")
    card_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    
    fill_header_main = PatternFill(start_color="1B2A4A", end_color="1B2A4A", fill_type="solid") # Dark Navy
    fill_card_kpi1 = PatternFill(start_color="0F243E", end_color="0F243E", fill_type="solid")   # Deep Slate Navy
    fill_card_kpi2 = PatternFill(start_color="0B331D", end_color="0B331D", fill_type="solid")   # Deep Forest Green
    fill_card_kpi3 = PatternFill(start_color="162846", end_color="162846", fill_type="solid")   # Medium Navy

    # (A) Columns A & B: TASK / DELIVERABLE ROADMAP (Merged A3:B4)
    sheet.merge_cells("A3:B4")
    cell_a3 = sheet["A3"]
    cell_a3.value = "TASK / DELIVERABLE ROADMAP"
    cell_a3.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    cell_a3.fill = fill_header_main
    cell_a3.alignment = Alignment(horizontal="center", vertical="center")
    for r in [3, 4]:
        for c in [1, 2]:
            sheet.cell(r, c).border = card_border
            sheet.cell(r, c).fill = fill_header_main

    # (B) KPI Card 1: OVERALL THESIS PROGRESS (DP1 + DP2 Lifecycle) (Merged C3:D3 and C4:D4)
    sheet.merge_cells("C3:D3")
    sheet["C3"].value = "OVERALL THESIS PROGRESS (DP1 + DP2)"
    sheet["C3"].font = Font(name="Arial", size=8.5, bold=True, color="A6C8E0")
    sheet["C3"].alignment = Alignment(horizontal="center", vertical="center")

    sheet.merge_cells("C4:D4")
    # Dynamic formula counting completed tasks across entire sheet
    sheet["C4"].value = '=COUNTIF($G$9:$G$74,"Completed")/(COUNTA($G$9:$G$74)-COUNTIF($G$9:$G$74,"★ Key Milestone")-COUNTIF($G$9:$G$74,"All")-COUNTIF($G$9:$G$74,"⚠ Discarded Work"))'
    sheet["C4"].font = Font(name="Arial", size=15, bold=True, color="FFFFFF")
    sheet["C4"].alignment = Alignment(horizontal="center", vertical="center")
    sheet["C4"].number_format = "0.0%"

    for r in [3, 4]:
        for c in [3, 4]:
            sheet.cell(r, c).fill = fill_card_kpi1
            sheet.cell(r, c).border = card_border

    # (C) KPI Card 2: DESIGN PROJECT 1 READINESS (Phases 1-6 Pre-Defense Milestone) (Merged E3:F3 and E4:F4)
    sheet.merge_cells("E3:F3")
    sheet["E3"].value = "DESIGN PROJECT 1 READINESS"
    sheet["E3"].font = Font(name="Arial", size=8.5, bold=True, color="A3E4D7")
    sheet["E3"].alignment = Alignment(horizontal="center", vertical="center")

    sheet.merge_cells("E4:F4")
    # Dynamic formula for DP1 tasks (Rows 9 to 51)
    sheet["E4"].value = '=COUNTIF($G$9:$G$51,"Completed")/(COUNTA($G$9:$G$51)-COUNTIF($G$9:$G$51,"★ Key Milestone"))'
    sheet["E4"].font = Font(name="Arial", size=15, bold=True, color="2ECC71") # Bright Green
    sheet["E4"].alignment = Alignment(horizontal="center", vertical="center")
    sheet["E4"].number_format = "0.0%"

    for r in [3, 4]:
        for c in [5, 6]:
            sheet.cell(r, c).fill = fill_card_kpi2
            sheet.cell(r, c).border = card_border

    # (D) KPI Card 3: CURRENT MILESTONE & TASK SUMMARY (Merged G3:I3 and G4:I4)
    sheet.merge_cells("G3:I3")
    sheet["G3"].value = "THESIS DEFENSE MILESTONE STATUS"
    sheet["G3"].font = Font(name="Arial", size=8.5, bold=True, color="D9E1F2")
    sheet["G3"].alignment = Alignment(horizontal="center", vertical="center")

    sheet.merge_cells("G4:I4")
    sheet["G4"].value = '="80% Pre-Defense Checkpoint Cleared (" & COUNTIF($G$9:$G$51,"Completed") & "/" & (COUNTA($G$9:$G$51)-COUNTIF($G$9:$G$51,"★ Key Milestone")) & " DP1 Tasks Complete)"'
    sheet["G4"].font = Font(name="Arial", size=10.5, bold=True, color="F1C40F") # Gold / Amber
    sheet["G4"].alignment = Alignment(horizontal="center", vertical="center")

    for r in [3, 4]:
        for c in [7, 8, 9]:
            sheet.cell(r, c).fill = fill_card_kpi3
            sheet.cell(r, c).border = card_border

    print("Created interactive formula-driven Overall Thesis Progress & Readiness Tracker in Rows 3 & 4.")

    # Save workbook
    wb.save(file_path)
    print(f"Successfully saved updated Gantt chart: {file_path}")

if __name__ == "__main__":
    main()
