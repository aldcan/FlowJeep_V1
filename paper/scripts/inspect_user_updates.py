import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

print(f"Max row: {ws.max_row}, Max col: {ws.max_column}")
for r in range(1, ws.max_row + 1):
    valA = ws.cell(r, 1).value
    valB = ws.cell(r, 2).value
    valG = ws.cell(r, 7).value
    if any([valA, valB, valG]):
        print(f"R{r:02d} | Col A: {str(valA)[:35]:<35} | Status (Col G): {str(valG):<16} | Col B: {str(valB)[:50]}")
