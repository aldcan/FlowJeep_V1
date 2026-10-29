# -*- coding: utf-8 -*-
"""
restore_member_shading.py

Restores the colored shaded background fill for each member in Column C ("ASSIGNED TO")
across all tasks (Rows 9 to 66), in the Member Color Legend (Row 68), and in the
Status/Type Legend (Row 69), exactly matching the original design.
"""

import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def restore_shading():
    file_path = os.path.join("paper", "Group 1 - Gantt Chart (4).xlsx")
    wb = openpyxl.load_workbook(file_path)
    ws = wb["Gantt Chart"]

    # Member Colors (Solid fills with bold white text)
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

    font_member_cell = Font(name="Arial", size=9, bold=True, color="FFFFFF")
    font_status_completed = Font(name="Arial", size=9, bold=True, color="006100")
    font_status_not_started = Font(name="Arial", size=9, bold=False, color="375623")
    font_status_milestone = Font(name="Arial", size=9, bold=True, color="555555")

    fill_status_completed = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid") # Soft green
    fill_status_not_started = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid") # Light gray
    fill_status_milestone = PatternFill(start_color="EFEFEF", end_color="EFEFEF", fill_type="solid")

    border_cell = Border(
        left=Side(style="thin", color="D3D3D3"),
        right=Side(style="thin", color="D3D3D3"),
        top=Side(style="thin", color="D3D3D3"),
        bottom=Side(style="thin", color="D3D3D3")
    )

    # 1. APPLY COLORED SHADING TO COLUMN C ("ASSIGNED TO") ACROSS ROWS 9 TO 66
    for r in range(9, 67):
        cell_c = ws.cell(r, 3)
        val = str(cell_c.value or "")
        
        # Only format if it's a task row (has description in Col B)
        if ws.cell(r, 2).value:
            if "Monta" in val:
                cell_c.fill = fill_blue
                cell_c.font = font_member_cell
                cell_c.alignment = Alignment(horizontal="center", vertical="center")
            elif "Cabaccan" in val:
                cell_c.fill = fill_green
                cell_c.font = font_member_cell
                cell_c.alignment = Alignment(horizontal="center", vertical="center")
            elif "Cerezo" in val:
                cell_c.fill = fill_orange
                cell_c.font = font_member_cell
                cell_c.alignment = Alignment(horizontal="center", vertical="center")
            elif "Deciembre" in val:
                cell_c.fill = fill_purple
                cell_c.font = font_member_cell
                cell_c.alignment = Alignment(horizontal="center", vertical="center")
            elif "All" in val:
                cell_c.fill = fill_milestone
                cell_c.font = font_member_cell
                cell_c.alignment = Alignment(horizontal="center", vertical="center")

            # Also ensure Column G (Status) has its authentic soft styling
            cell_g = ws.cell(r, 7)
            status_val = str(cell_g.value or "")
            if status_val == "Completed":
                cell_g.fill = fill_status_completed
                cell_g.font = font_status_completed
                cell_g.alignment = Alignment(horizontal="center", vertical="center")
            elif status_val == "Not Started":
                cell_g.fill = fill_status_not_started
                cell_g.font = font_status_not_started
                cell_g.alignment = Alignment(horizontal="center", vertical="center")
            elif "Milestone" in status_val:
                cell_g.fill = fill_status_milestone
                cell_g.font = font_status_milestone
                cell_g.alignment = Alignment(horizontal="center", vertical="center")

    # 2. RESTORE ROW 2 ("TEAM MEMBERS:")
    ws["A2"].value = "TEAM MEMBERS:"
    ws["A2"].fill = PatternFill(start_color="1B2A4A", end_color="1B2A4A", fill_type="solid")
    ws["A2"].font = Font(name="Arial", size=9, bold=True, color="FFFFFF")

    row2_members = [
        ("C2", "■ Montañez, Andrei Chayne", fill_blue),
        ("E2", "■ Cabaccan, Aldrian", fill_green),
        ("G2", "■ Cerezo, Ranzel", fill_orange),
        ("H2", "■ Deciembre, Sarah Shumelle", fill_purple),
    ]
    for cell_id, text, fill_col in row2_members:
        c = ws[cell_id]
        c.value = text
        c.fill = fill_col
        c.font = font_member_cell
        c.alignment = Alignment(horizontal="center", vertical="center")

    # 3. RESTORE MEMBER COLOR LEGEND (ROW 68)
    ws.merge_cells("A68:B68")
    ws["A68"].value = "MEMBER COLOR LEGEND:"
    ws["A68"].font = Font(name="Arial", size=9, bold=True, color="000000")
    ws["A68"].alignment = Alignment(horizontal="left", vertical="center")
    fill_legend_hdr = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
    ws["A68"].fill = fill_legend_hdr
    ws["B68"].fill = fill_legend_hdr

    legend_members = [
        ("C68", "■ Montañez, Andrei Chayne", fill_blue),
        ("D68", "■ Cabaccan, Aldrian", fill_green),
        ("E68", "■ Cerezo, Ranzel", fill_orange),
        ("F68", "■ Deciembre, Sarah Shumelle", fill_purple),
        ("G68", "All", fill_milestone)
    ]
    for cell_id, text, fill_col in legend_members:
        c = ws[cell_id]
        c.value = text
        c.fill = fill_col
        c.font = font_member_cell
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border_cell

    # 4. RESTORE STATUS / TYPE LEGEND (ROW 69)
    ws.merge_cells("A69:B69")
    ws["A69"].value = "STATUS / TYPE LEGEND:"
    ws["A69"].font = Font(name="Arial", size=9, bold=True, color="000000")
    ws["A69"].alignment = Alignment(horizontal="left", vertical="center")
    ws["A69"].fill = fill_legend_hdr
    ws["B69"].fill = fill_legend_hdr

    legend_statuses = [
        ("C69", "Not Started", fill_status_not_started, Font(name="Arial", size=9, color="375623")),
        ("D69", "In Progress", PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid"), Font(name="Arial", size=9, bold=True, color="9C6500")),
        ("E69", "Completed", fill_status_completed, font_status_completed),
        ("F69", "★ Key Milestone", fill_status_milestone, font_status_milestone),
        ("G69", "⚠ Discarded Work", PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid"), Font(name="Arial", size=9, color="C00000")),
        ("H69", "⚠ Contingency", PatternFill(start_color="FFE7E7", end_color="FFE7E7", fill_type="solid"), Font(name="Arial", size=9, color="E67E22"))
    ]
    for cell_id, text, fill_col, font in legend_statuses:
        c = ws[cell_id]
        c.value = text
        c.fill = fill_col
        c.font = font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border_cell

    wb.save(file_path)
    print("Successfully restored member colored shaded cells across all rows, legends, and headers!")

if __name__ == "__main__":
    restore_shading()
