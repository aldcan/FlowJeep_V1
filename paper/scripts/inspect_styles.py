import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

for r in [46, 48, 51, 52, 59, 72, 73]:
    c = ws.cell(r, 1)
    fill_color = getattr(c.fill.start_color, 'rgb', None) if c.fill else None
    font_color = getattr(c.font.color, 'rgb', None) if c.font and c.font.color else None
    font_info = f"{c.font.name}, {c.font.size}pt, bold={c.font.bold}, color={font_color}"
    print(f"Row {r} (h={ws.row_dimensions[r].height}): fill={fill_color}, font={font_info}, val={str(c.value)[:40]}")
    c2 = ws.cell(r, 2)
    font_color2 = getattr(c2.font.color, 'rgb', None) if c2.font and c2.font.color else None
    print(f"   Col B: font={c2.font.name}, {c2.font.size}pt, bold={c2.font.bold}, color={font_color2}, val={str(c2.value)[:40]}")
