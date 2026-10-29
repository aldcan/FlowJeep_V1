import sys
import openpyxl
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=True)
ws = wb['Gantt Chart']

for r in range(8, 46):
    valA = ws.cell(r, 1).value
    valB = ws.cell(r, 2).value
    lead = ws.cell(r, 3).value
    start = ws.cell(r, 4).value
    end = ws.cell(r, 5).value
    days = ws.cell(r, 6).value
    status = ws.cell(r, 7).value
    deliv = ws.cell(r, 8).value
    if valA:
        print(f"\n=== Row {r:02d}: {valA} ===")
    else:
        print(f"R{r:02d} | {str(status):<12} | {str(lead)[:20]:<20} | {str(start)[:10]} to {str(end)[:10]} ({days}d) | {str(valB)[:40]}")
