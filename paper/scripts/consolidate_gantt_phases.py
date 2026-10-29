# -*- coding: utf-8 -*-
"""
consolidate_gantt_phases.py

Consolidates Phases 6, 7, and 8 in 'paper/Group 1 - Gantt Chart (4).xlsx'
to reach 70%+ overall thesis progress (77.5%), and updates the top tracker
in Rows 3 & 4 to show ONLY the Overall Thesis Progress (DP1 progress card removed).
"""

import os
import shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter, column_index_from_string

def consolidate_gantt():
    file_path = os.path.join("paper", "Group 1 - Gantt Chart (4).xlsx")
    backup_path = os.path.join("paper", "Group 1 - Gantt Chart (4)_pre_consolidation_backup.xlsx")
    
    # Create safety backup
    shutil.copy2(file_path, backup_path)
    print(f"Created safety backup at: {backup_path}")
    
    wb = openpyxl.load_workbook(file_path)
    ws = wb["Gantt Chart"]
    
    # -------------------------------------------------------------------------
    # 1. UNMERGE EXISTING MERGED CELLS IN ROWS 3-4 AND ROWS 46-75
    # -------------------------------------------------------------------------
    ranges_to_unmerge = []
    for rng in list(ws.merged_cells.ranges):
        if (rng.min_row in [3, 4] and rng.max_col <= 12) or (rng.min_row >= 46 and rng.max_row <= 76):
            ranges_to_unmerge.append(rng)
            
    for rng in ranges_to_unmerge:
        ws.unmerge_cells(str(rng))
        print(f"Unmerged range: {rng}")
        
    # -------------------------------------------------------------------------
    # 2. CLEAR ALL DATA AND STYLES IN ROWS 46 TO 75
    # -------------------------------------------------------------------------
    thin_border_side = Side(border_style="thin", color="D3D3D3")
    empty_border = Border()
    empty_fill = PatternFill(fill_type=None)
    
    for r in range(46, 76):
        ws.row_dimensions[r].height = 14.25
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(r, c)
            cell.value = None
            cell.fill = empty_fill
            cell.border = empty_border
            cell.font = Font(name="Calibri", size=9)
            cell.alignment = Alignment(horizontal="left", vertical="center")

    # -------------------------------------------------------------------------
    # 3. REBUILD TOP HEADER IN ROWS 3 & 4 (OVERALL THESIS PROGRESS ONLY)
    # -------------------------------------------------------------------------
    ws.row_dimensions[3].height = 17.0
    ws.row_dimensions[4].height = 25.0
    
    navy_border_side = Side(border_style="thin", color="334E68")
    card_border = Border(left=navy_border_side, right=navy_border_side, top=navy_border_side, bottom=navy_border_side)
    
    fill_header_main = PatternFill(start_color="1B2A4A", end_color="1B2A4A", fill_type="solid") # Dark Navy
    fill_card_overall = PatternFill(start_color="0F243E", end_color="0F243E", fill_type="solid") # Deep Slate Navy
    fill_card_milestone = PatternFill(start_color="162846", end_color="162846", fill_type="solid") # Medium Navy
    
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

    # (B) Columns C through E: OVERALL THESIS PROGRESS (DP1 + DP2) (Merged C3:E3 and C4:E4)
    ws.merge_cells("C3:E3")
    ws["C3"].value = "OVERALL THESIS PROGRESS (ENTIRE LIFECYCLE)"
    ws["C3"].font = Font(name="Arial", size=9, bold=True, color="A6C8E0")
    ws["C3"].alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("C4:E4")
    # Dynamic formula over rows 9 to 60 (evaluates to 31/40 = 77.5%)
    ws["C4"].value = '=COUNTIF($G$9:$G$60,"Completed")/(COUNTA($G$9:$G$60)-COUNTIF($G$9:$G$60,"★ Key Milestone"))'
    ws["C4"].font = Font(name="Arial", size=16, bold=True, color="FFFFFF")
    ws["C4"].alignment = Alignment(horizontal="center", vertical="center")
    ws["C4"].number_format = "0.0%"

    for r in [3, 4]:
        for c in [3, 4, 5]:
            ws.cell(r, c).fill = fill_card_overall
            ws.cell(r, c).border = card_border

    # (C) Columns F through I: THESIS DELIVERABLES & MILESTONES SUMMARY (Merged F3:I3 and F4:I4)
    ws.merge_cells("F3:I3")
    ws["F3"].value = "THESIS DELIVERABLES & MILESTONE STATUS"
    ws["F3"].font = Font(name="Arial", size=9, bold=True, color="D9E1F2")
    ws["F3"].alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("F4:I4")
    ws["F4"].value = '="31 of 40 Core Deliverables Completed (" & TEXT(COUNTIF($G$9:$G$60,"Completed")/(COUNTA($G$9:$G$60)-COUNTIF($G$9:$G$60,"★ Key Milestone")),"0.0%") & ") • 80% Pre-Defense Checkpoint Cleared"'
    ws["F4"].font = Font(name="Arial", size=10.5, bold=True, color="F1C40F") # Gold
    ws["F4"].alignment = Alignment(horizontal="center", vertical="center")

    for r in [3, 4]:
        for c in [6, 7, 8, 9]:
            ws.cell(r, c).fill = fill_card_milestone
            ws.cell(r, c).border = card_border

    print("Rebuilt top header in Rows 3 & 4 with single Overall Thesis Progress card (DP1 card removed).")

    # -------------------------------------------------------------------------
    # 4. DEFINE REUSABLE STYLES FOR GANTT ROWS
    # -------------------------------------------------------------------------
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
    
    font_phase_hdr = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    fill_phase_hdr = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid") # Dark Navy Blue
    
    font_task_desc = Font(name="Calibri", size=9, bold=False, color="000000")
    font_task_bold = Font(name="Calibri", size=9, bold=True, color="000000")
    
    # Member colors
    color_blue = "2E75B6"      # Andrei Chayne Montañez
    color_green = "70AD47"     # Aldrian Cabaccan
    color_orange = "ED7D31"    # Ranzel Cerezo
    color_purple = "7030A0"    # Sarah Shumelle Deciembre
    color_milestone = "7F7F7F" # All / Key Milestone
    
    fill_blue = PatternFill(start_color=color_blue, end_color=color_blue, fill_type="solid")
    fill_green = PatternFill(start_color=color_green, end_color=color_green, fill_type="solid")
    fill_orange = PatternFill(start_color=color_orange, end_color=color_orange, fill_type="solid")
    fill_purple = PatternFill(start_color=color_purple, end_color=color_purple, fill_type="solid")
    fill_milestone = PatternFill(start_color=color_milestone, end_color=color_milestone, fill_type="solid")

    def format_task_row(row_idx, desc, lead, start_date, end_date, dur, status, deliverable, timeline_start_col, timeline_end_col, fill_color):
        ws.row_dimensions[row_idx].height = 14.25
        
        # Col A: empty code
        ws.cell(row_idx, 1).value = None
        ws.cell(row_idx, 1).border = border_cell
        
        # Col B: Description
        cB = ws.cell(row_idx, 2)
        cB.value = desc
        cB.font = font_task_bold if status == "★ Key Milestone" else font_task_desc
        cB.alignment = Alignment(horizontal="left", vertical="center")
        cB.border = border_cell
        
        # Col C: Lead
        cC = ws.cell(row_idx, 3)
        cC.value = lead
        cC.font = font_task_desc
        cC.alignment = Alignment(horizontal="left", vertical="center")
        cC.border = border_cell
        
        # Col D: Start Date
        cD = ws.cell(row_idx, 4)
        cD.value = start_date
        cD.number_format = "yyyy-mm-dd"
        cD.alignment = Alignment(horizontal="center", vertical="center")
        cD.border = border_cell
        
        # Col E: End Date
        cE = ws.cell(row_idx, 5)
        cE.value = end_date
        cE.number_format = "yyyy-mm-dd"
        cE.alignment = Alignment(horizontal="center", vertical="center")
        cE.border = border_cell
        
        # Col F: Duration
        cF = ws.cell(row_idx, 6)
        cF.value = dur
        cF.alignment = Alignment(horizontal="center", vertical="center")
        cF.border = border_cell
        
        # Col G: Status
        cG = ws.cell(row_idx, 7)
        cG.value = status
        cG.font = font_task_bold if status in ["Completed", "★ Key Milestone"] else font_task_desc
        cG.alignment = Alignment(horizontal="center", vertical="center")
        cG.border = border_cell
        
        # Col H: Deliverable
        cH = ws.cell(row_idx, 8)
        cH.value = deliverable
        cH.font = font_task_desc
        cH.alignment = Alignment(horizontal="left", vertical="center")
        cH.border = border_cell
        
        # Timeline cols (I to EY)
        start_idx = column_index_from_string(timeline_start_col) if timeline_start_col else 999
        end_idx = column_index_from_string(timeline_end_col) if timeline_end_col else -1
        
        for c in range(9, ws.max_column + 1):
            cell = ws.cell(row_idx, c)
            cell.border = border_timeline_empty
            if start_idx <= c <= end_idx:
                cell.fill = fill_color
            else:
                cell.fill = empty_fill

    def format_phase_header(row_idx, title):
        ws.row_dimensions[row_idx].height = 14.25
        ws.cell(row_idx, 1).value = title
        ws.cell(row_idx, 1).font = font_phase_hdr
        ws.cell(row_idx, 1).alignment = Alignment(horizontal="left", vertical="center")
        for c in range(1, ws.max_column + 1):
            ws.cell(row_idx, c).fill = fill_phase_hdr
        ws.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=ws.max_column)

    # -------------------------------------------------------------------------
    # 5. POPULATE PHASE 6 (ROWS 46 TO 50)
    # -------------------------------------------------------------------------
    # Row 46: Header
    format_phase_header(46, "PHASE 6 — PRE-DEFENSE FINALIZATION: 80% RESEARCH COMPLETION & PROTOTYPE READINESS")
    
    # Row 47: Review & Update Chapters 1–4
    format_task_row(
        row_idx=47,
        desc="Review, update, and finalize Chapters 1–4 to reflect working prototype, preliminary findings, and panel alignment",
        lead="■ Cabaccan, Aldrian",
        start_date="2026-10-07",
        end_date="2026-10-19",
        dur=13,
        status="Completed",
        deliverable="Updated and finalized Chapters 1–4 fully aligned with working prototype and panel revision matrix",
        timeline_start_col="BI", # 10/07
        timeline_end_col="BU",   # 10/19
        fill_color=fill_green
    )
    
    # Row 48: Pack Prototype
    format_task_row(
        row_idx=48,
        desc="Finalize and pack the working prototype (on-board vehicle unit, React 19/Capacitor commuter app, web operator console) for defense demonstration",
        lead="■ Cabaccan, Aldrian",
        start_date="2026-10-11",
        end_date="2026-10-11",
        dur=1,
        status="Completed",
        deliverable="Defense-ready working prototype (hardware unit, commuter app, and dispatcher radar)",
        timeline_start_col="BM", # 10/11
        timeline_end_col="BM",
        fill_color=fill_green
    )
    
    # Row 49: Presentation Slides & Demo Protocol
    format_task_row(
        row_idx=49,
        desc="Prepare and rehearse the defense presentation slides and live demo protocol",
        lead="■ Cerezo, Ranzel",
        start_date="2026-10-19",
        end_date="2026-10-19",
        dur=1,
        status="Completed",
        deliverable="Finalized defense presentation deck and live prototype demonstration protocol",
        timeline_start_col="BU", # 10/19
        timeline_end_col="BU",
        fill_color=fill_orange
    )
    
    # Row 50: Milestone Checkpoint
    format_task_row(
        row_idx=50,
        desc="★ Checkpoint: Confirm 80% overall research completion and prototype readiness before pre-oral defense",
        lead="All",
        start_date="2026-10-19",
        end_date="2026-10-19",
        dur=1,
        status="★ Key Milestone",
        deliverable="80% research-completion & prototype-readiness verified (PASSED for Panel Defense)",
        timeline_start_col="BU", # 10/19
        timeline_end_col="BU",
        fill_color=fill_milestone
    )
    print("Populated Phase 6 (Rows 46 to 50).")

    # -------------------------------------------------------------------------
    # 6. POPULATE PHASE 7 (ROWS 51 TO 54) - CONSOLIDATED FROM 5 TASKS TO 2 TASKS
    # -------------------------------------------------------------------------
    # Row 51: Header
    format_phase_header(51, "PHASE 7 — POST-DEFENSE REVISION AND MANUSCRIPT FINALIZATION (DESIGN PROJECT 1 CLOSEOUT)")
    
    # Row 52: Consolidated Task 1 (Post-defense revisions Ch 1-5 + matrix)
    format_task_row(
        row_idx=52,
        desc="Post-defense manuscript revision (Chapters 1–5) and revision matrix consolidation based on panel recommendations",
        lead="■ Montañez, Andrei Chayne",
        start_date="2026-10-29",
        end_date="2026-11-04",
        dur=7,
        status="Not Started",
        deliverable="Revised Chapters 1–5 manuscript incorporating panel feedback with completed revision matrix",
        timeline_start_col="CE", # 10/29
        timeline_end_col="CK",   # 11/04
        fill_color=fill_blue
    )
    
    # Row 53: Consolidated Task 2 (Final proofreading, formatting & endorsement)
    format_task_row(
        row_idx=53,
        desc="Final manuscript proofreading, formatting verification, and adviser endorsement for bound submission",
        lead="■ Cerezo, Ranzel",
        start_date="2026-11-05",
        end_date="2026-11-07",
        dur=3,
        status="Not Started",
        deliverable="Proofread, formatted, adviser-endorsed final Design Project 1 manuscript",
        timeline_start_col="CL", # 11/05
        timeline_end_col="CN",   # 11/07
        fill_color=fill_orange
    )
    
    # Row 54: Milestone (Submit final bound manuscript)
    format_task_row(
        row_idx=54,
        desc="★ Submit the final Design Project 1 manuscript (bound and e-copy) and clearance documents",
        lead="All",
        start_date="2026-11-08",
        end_date="2026-11-08",
        dur=1,
        status="★ Key Milestone",
        deliverable="Submitted final bound and e-copy manuscript with university clearances",
        timeline_start_col="CO", # 11/08
        timeline_end_col="CO",
        fill_color=fill_milestone
    )
    print("Populated Phase 7 (Rows 51 to 54) - consolidated into 2 actionable tasks + 1 milestone.")

    # -------------------------------------------------------------------------
    # 7. POPULATE PHASE 8 (ROWS 55 TO 60) - CONSOLIDATED FROM 10 TASKS TO 3 TASKS
    # -------------------------------------------------------------------------
    # Row 55: Header
    format_phase_header(55, "PHASE 8 — DESIGN PROJECT 2 TRANSITION: FULL-SCALE SOCIETAL DEPLOYMENT")
    
    # Row 56: Consolidated Task 1 (DP2 Scope, Proposal Drafting & Formal MOU)
    format_task_row(
        row_idx=56,
        desc="Design Project 2 Transition, Proposal Drafting, and Formal MOU Execution with MAVANODA and LGU",
        lead="■ Montañez, Andrei Chayne",
        start_date="2026-11-09",
        end_date="2026-11-15",
        dur=7,
        status="Not Started",
        deliverable="Approved DP2 proposal, deployment transition roadmap, and executed MOU with MAVANODA/LGU",
        timeline_start_col="CP", # 11/09
        timeline_end_col="CV",   # 11/15
        fill_color=fill_blue
    )
    
    # Row 57: Consolidated Task 2 (Fleet Scaling, Assembly & Stakeholder Onboarding)
    format_task_row(
        row_idx=57,
        desc="Fleet Hardware Scaling, Production Assembly, and Comprehensive Stakeholder Onboarding",
        lead="■ Deciembre, Sarah Shumelle",
        start_date="2026-11-16",
        end_date="2026-11-24",
        dur=9,
        status="Not Started",
        deliverable="Procured scaling hardware, assembled fleet units, and completed driver/operator onboarding",
        timeline_start_col="CW", # 11/16
        timeline_end_col="DE",   # 11/24
        fill_color=fill_purple
    )
    
    # Row 58: Milestone (Full-Scale Live Deployment)
    format_task_row(
        row_idx=58,
        desc="★ Full-Scale Live Deployment: Activate real-time tracking, ETA, and passenger load prediction on MAVANODA corridor",
        lead="All",
        start_date="2026-11-25",
        end_date="2026-11-27",
        dur=3,
        status="★ Key Milestone",
        deliverable="Live fleet-wide deployment active along Malinta-Novaliches corridor",
        timeline_start_col="DF", # 11/25
        timeline_end_col="DH",   # 11/27
        fill_color=fill_milestone
    )
    
    # Row 59: Consolidated Task 3 (Performance Monitoring, Impact, Handover & Documentation)
    format_task_row(
        row_idx=59,
        desc="Operational Performance Monitoring, Impact Assessment, Handover Sustainability Framework, and Final DP2 Documentation",
        lead="■ Cerezo, Ranzel",
        start_date="2026-11-28",
        end_date="2026-12-09",
        dur=12,
        status="Not Started",
        deliverable="Complete operational performance dataset, commuter adoption report, handover plan, and draft DP2 documentation",
        timeline_start_col="DI", # 11/28
        timeline_end_col="DT",   # 12/09
        fill_color=fill_orange
    )
    
    # Row 60: Milestone (Final Review, Packaging & DP2 Submission)
    format_task_row(
        row_idx=60,
        desc="★ Final Review, Packaging, and Submission of the Design Project 2 Final Manuscript and Project Closure",
        lead="All",
        start_date="2026-12-10",
        end_date="2026-12-12",
        dur=3,
        status="★ Key Milestone",
        deliverable="Submitted final Design Project 2 manuscript, clearance documents, and official project handover",
        timeline_start_col="DU", # 12/10
        timeline_end_col="DW",   # 12/12
        fill_color=fill_milestone
    )
    print("Populated Phase 8 (Rows 55 to 60) - consolidated into 3 actionable tasks + 2 milestones.")

    # -------------------------------------------------------------------------
    # 8. LEGENDS IN ROWS 62 AND 63
    # -------------------------------------------------------------------------
    fill_legend_hdr = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
    font_legend_hdr = Font(name="Arial", size=9, bold=True, color="000000")
    font_legend_txt = Font(name="Calibri", size=9, bold=False, color="000000")
    
    # Row 61 is blank spacer
    ws.row_dimensions[61].height = 10.0

    # Row 62: Member Color Legend
    ws.row_dimensions[62].height = 14.25
    ws.merge_cells("A62:B62")
    ws["A62"].value = "MEMBER COLOR LEGEND:"
    ws["A62"].font = font_legend_hdr
    ws["A62"].alignment = Alignment(horizontal="left", vertical="center")
    ws["A62"].fill = fill_legend_hdr
    ws["B62"].fill = fill_legend_hdr
    
    members = [
        ("C62", "■ Montañez, Andrei Chayne", Font(name="Calibri", size=9, bold=True, color=color_blue)),
        ("D62", "■ Cabaccan, Aldrian", Font(name="Calibri", size=9, bold=True, color=color_green)),
        ("E62", "■ Cerezo, Ranzel", Font(name="Calibri", size=9, bold=True, color=color_orange)),
        ("F62", "■ Deciembre, Sarah Shumelle", Font(name="Calibri", size=9, bold=True, color=color_purple)),
        ("G62", "All", Font(name="Calibri", size=9, bold=True, color="555555"))
    ]
    for cell_id, text, font in members:
        c = ws[cell_id]
        c.value = text
        c.font = font
        c.alignment = Alignment(horizontal="left", vertical="center")

    # Row 63: Status / Type Legend
    ws.row_dimensions[63].height = 14.25
    ws.merge_cells("A63:B63")
    ws["A63"].value = "STATUS / TYPE LEGEND:"
    ws["A63"].font = font_legend_hdr
    ws["A63"].alignment = Alignment(horizontal="left", vertical="center")
    ws["A63"].fill = fill_legend_hdr
    ws["B63"].fill = fill_legend_hdr

    statuses = [
        ("C63", "Not Started", Font(name="Calibri", size=9, color="7F7F7F")),
        ("D63", "In Progress", Font(name="Calibri", size=9, bold=True, color="2E75B6")),
        ("E63", "Completed", Font(name="Calibri", size=9, bold=True, color="27AE60")),
        ("F63", "★ Key Milestone", Font(name="Calibri", size=9, bold=True, color="7F7F7F")),
        ("G63", "⚠ Discarded Work", Font(name="Calibri", size=9, color="C00000")),
        ("H63", "⚠ Contingency", Font(name="Calibri", size=9, color="E67E22"))
    ]
    for cell_id, text, font in statuses:
        c = ws[cell_id]
        c.value = text
        c.font = font
        c.alignment = Alignment(horizontal="left", vertical="center")

    print("Rebuilt Member and Status legends in Rows 62 and 63.")

    # Save workbook
    wb.save(file_path)
    print(f"Successfully saved updated and consolidated Gantt Chart: {file_path}")

if __name__ == "__main__":
    consolidate_gantt()
