import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

for r in [48, 51, 52]:
    c = ws.cell(r, 2)
    print(f"Row {r} Col B border: top={c.border.top.style if c.border.top else None}, bottom={c.border.bottom.style if c.border.bottom else None}, left={c.border.left.style if c.border.left else None}, right={c.border.right.style if c.border.right else None}")
    c_time = ws.cell(r, 20)
    print(f"Row {r} Col T border: top={c_time.border.top.style if c_time.border.top else None}, bottom={c_time.border.bottom.style if c_time.border.bottom else None}")
