import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

print("--- Top Tracker Verification (Rows 3 & 4) ---")
for r in [3, 4]:
    row_cells = [(openpyxl.utils.get_column_letter(c), ws.cell(r, c).value) for c in range(1, 10) if ws.cell(r, c).value is not None]
    print(f"Row {r}: {row_cells}")

print("\n--- Merged Cells ---")
for rng in sorted(ws.merged_cells.ranges, key=lambda x: (x.min_row, x.min_col)):
    if rng.min_row in [1, 2, 3, 4] or rng.min_row >= 45:
        print(f"  {rng}")

# Evaluate task count and status
completed = []
not_started = []
milestones = []
other = []

for r in range(9, 61):
    status = ws.cell(r, 7).value
    desc = ws.cell(r, 2).value or ws.cell(r, 1).value
    if status == 'Completed':
        completed.append((r, desc))
    elif status == 'Not Started':
        not_started.append((r, desc))
    elif status == '★ Key Milestone':
        milestones.append((r, desc))
    elif status is not None:
        other.append((r, status, desc))

print(f"\n--- Task Breakdown (Rows 9-60) ---")
print(f"Completed Tasks: {len(completed)}")
print(f"Not Started Tasks: {len(not_started)}")
print(f"Key Milestones: {len(milestones)}")
print(f"Other Statuses: {len(other)}")
total_actionable = len(completed) + len(not_started)
print(f"Total Actionable Tasks: {total_actionable}")
percent_done = (len(completed) / total_actionable) * 100
print(f"Calculated Completion Rate: {percent_done:.2f}% (Target: > 70%)")

print("\n--- Rows 46 to 63 Structure ---")
for r in range(46, 64):
    hdr = ws.cell(r, 1).value
    desc = ws.cell(r, 2).value
    lead = ws.cell(r, 3).value
    status = ws.cell(r, 7).value
    deliv = ws.cell(r, 8).value
    if hdr:
        print(f"R{r:02d} [HEADER]: {hdr[:70]}")
    else:
        print(f"R{r:02d} [{str(status):<15}] {str(lead):<28} | {str(desc)[:45]}... -> {str(deliv)[:30]}")

# Check rows 64 to 75 to ensure no residual data
residual = []
for r in range(64, 80):
    for c in range(1, 15):
        if ws.cell(r, c).value is not None:
            residual.append((r, c, ws.cell(r, c).value))
print(f"\nResidual cells in rows 64+: {len(residual)}")
