import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

print("Row 2 current fills:")
for c in range(1, 10):
    cell = ws.cell(2, c)
    fill = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
    print(f"Col {openpyxl.utils.get_column_letter(c)}: val={repr(cell.value)}, fill={fill}")

print("\nCol C fills in tasks:")
for r in [9, 10, 11, 12, 15, 18, 19, 20]:
    cell = ws.cell(r, 3)
    fill = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
    print(f"Row {r} Col C: val={repr(cell.value)}, fill={fill}")

print("\nLegend row fills:")
for c in range(1, 8):
    cell = ws.cell(68, c)
    fill = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
    print(f"Col {openpyxl.utils.get_column_letter(c)}: val={repr(cell.value)}, fill={fill}")
