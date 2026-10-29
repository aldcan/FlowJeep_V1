import sys
import openpyxl
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=True)
ws = wb['Gantt Chart']

# Check columns J to EY
print("Mapping columns to dates:")
for c in range(10, ws.max_column + 1):
    c_letter = get_column_letter(c)
    w_val = ws.cell(5, c).value
    d_val = ws.cell(7, c).value
    # Let's see if there's any date info in row 5 or 7
    if w_val:
        print(f"Col {c_letter} ({c}): {repr(w_val).strip()[:40]}")
