import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb_orig = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4)_backup.xlsx', data_only=False)
ws_orig = wb_orig['Gantt Chart']

print("Row 2 cells:")
for c in range(1, 15):
    cell = ws_orig.cell(2, c)
    font_color = getattr(cell.font.color, 'rgb', None) if cell.font and cell.font.color else None
    fill_color = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
    print(f"Col {openpyxl.utils.get_column_letter(c)}: val={repr(cell.value)}, fill={fill_color}, font={cell.font.name} {cell.font.size}pt bold={cell.font.bold} color={font_color}")

print("\nLegend row (Row 72) cells:")
for c in range(1, 15):
    cell = ws_orig.cell(72, c)
    font_color = getattr(cell.font.color, 'rgb', None) if cell.font and cell.font.color else None
    fill_color = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
    print(f"Col {openpyxl.utils.get_column_letter(c)}: val={repr(cell.value)}, fill={fill_color}, font={cell.font.name} {cell.font.size}pt bold={cell.font.bold} color={font_color}")
