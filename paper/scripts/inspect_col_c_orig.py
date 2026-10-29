import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb_orig = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4)_backup.xlsx', data_only=False)
ws_orig = wb_orig['Gantt Chart']

for r in [2, 9, 10, 11, 12, 17, 24, 72]:
    c = ws_orig.cell(r, 3)
    font_color = getattr(c.font.color, 'rgb', None) if c.font and c.font.color else None
    fill_color = getattr(c.fill.start_color, 'rgb', None) if c.fill else None
    print(f"Row {r} Col C: val='{c.value}', fill={fill_color}, font={c.font.name} {c.font.size}pt bold={c.font.bold} color={font_color}")
