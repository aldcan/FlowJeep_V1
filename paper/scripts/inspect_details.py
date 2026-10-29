import sys
import openpyxl
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

print("--- Merged ranges in rows 46-75 ---")
for rng in sorted(ws.merged_cells.ranges, key=lambda x: (x.min_row, x.min_col)):
    if rng.min_row >= 46 and rng.max_row <= 75:
        print(f"  {rng}")

print("\n--- Details of rows 46-73 ---")
for r in range(46, 74):
    non_empty = []
    for c in range(1, 9):
        val = ws.cell(r, c).value
        if val is not None:
            non_empty.append(f"{get_column_letter(c)}: {str(val)[:30]}")
    timeline_fills = []
    for c in range(9, ws.max_column + 1):
        cell = ws.cell(r, c)
        if cell.fill and cell.fill.fill_type:
            # check color
            color = getattr(cell.fill.start_color, 'rgb', None) or getattr(cell.fill.start_color, 'theme', None)
            timeline_fills.append((get_column_letter(c), color))
    
    first_fill = timeline_fills[0] if timeline_fills else None
    last_fill = timeline_fills[-1] if timeline_fills else None
    print(f"Row {r:02d} | Fills: {len(timeline_fills)} ({first_fill}..{last_fill}) | {', '.join(non_empty)}")
