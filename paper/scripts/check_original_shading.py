import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb_orig = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4)_backup.xlsx', data_only=False)
ws_orig = wb_orig['Gantt Chart']

print("Checking backup rows 2, 7, 8, 9, 10, etc.")
for r in range(1, 15):
    for c in range(1, 10):
        cell = ws_orig.cell(r, c)
        fill = getattr(cell.fill.start_color, 'rgb', None) if cell.fill else None
        val = str(cell.value)[:25] if cell.value is not None else ""
        if fill or val:
            print(f"R{r}C{c} ({openpyxl.utils.get_column_letter(c)}{r}): val='{val}', fill={fill}")
