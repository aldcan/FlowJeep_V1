import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb_orig = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4)_backup.xlsx', data_only=False)
ws_orig = wb_orig['Gantt Chart']

for r in range(1, ws_orig.max_row + 1):
    valA = ws_orig.cell(r, 1).value
    if valA and "LEGEND" in str(valA):
        print(f"Row {r}: {valA}")
        for c in range(1, 12):
            cell = ws_orig.cell(r, c)
            fill = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
            print(f"  Col {openpyxl.utils.get_column_letter(c)}: val={repr(cell.value)}, fill={fill}")
