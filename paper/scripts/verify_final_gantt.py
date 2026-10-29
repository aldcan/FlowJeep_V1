import sys
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=False)
ws = wb['Gantt Chart']

print("--- Top Tracker Verification (Rows 3 & 4) ---")
for r in [3, 4]:
    row_cells = [(openpyxl.utils.get_column_letter(c), ws.cell(r, c).value) for c in range(1, 10) if ws.cell(r, c).value is not None]
    print(f"Row {r}: {row_cells}")

completed_1_to_5 = []
not_started_1_to_5 = []
phase6_onwards = []
milestones = []

current_phase = ""
for r in range(8, 67):
    valA = ws.cell(r, 1).value
    valB = ws.cell(r, 2).value
    status = ws.cell(r, 7).value
    lead = ws.cell(r, 3).value
    
    if valA and valA.startswith("PHASE"):
        current_phase = valA
        print(f"\n{current_phase}")
        continue
        
    if "PHASE 6" in current_phase or "PHASE 7" in current_phase or "PHASE 8" in current_phase:
        phase6_onwards.append((r, current_phase[:20], status, valB[:40]))
        print(f"  R{r:02d} [{str(status):<15}] {str(valB)[:50]}")
    else:
        if status == 'Completed':
            completed_1_to_5.append((r, valB[:40]))
        elif status == 'Not Started':
            not_started_1_to_5.append((r, valB[:40]))
        elif status == '★ Key Milestone':
            milestones.append((r, valB[:40]))
        print(f"  R{r:02d} [{str(status):<15}] {str(lead):<28} | {str(valB)[:45]}")

print("\n--- Summary Verification ---")
print(f"Phase 1–5 Completed Tasks: {len(completed_1_to_5)}")
print(f"Phase 1–5 Not Started Tasks: {len(not_started_1_to_5)}")
print(f"Phase 6 onwards total rows: {len(phase6_onwards)}")

# Ensure no completed tasks in Phase 6 onwards
phase6_completed = [x for x in phase6_onwards if x[2] == 'Completed']
print(f"Phase 6 onwards Completed Tasks: {len(phase6_completed)} (MUST BE 0)")

phase6_not_started = [x for x in phase6_onwards if x[2] == 'Not Started']
phase6_milestones = [x for x in phase6_onwards if x[2] == '★ Key Milestone']
print(f"Phase 6 onwards Not Started: {len(phase6_not_started)}")
print(f"Phase 6 onwards Milestones: {len(phase6_milestones)}")

total_completed = len(completed_1_to_5)
total_not_started = len(not_started_1_to_5) + len(phase6_not_started)
total_actionable = total_completed + total_not_started
pct = (total_completed / total_actionable) * 100

print(f"\nTotal Completed: {total_completed}")
print(f"Total Not Started: {total_not_started}")
print(f"Total Actionable: {total_actionable}")
print(f"OVERALL THESIS PROGRESS: {pct:.2f}% (Target: >= 73%)")

# Check rows 70 onwards
residual = []
for r in range(70, 85):
    for c in range(1, 15):
        if ws.cell(r, c).value is not None:
            residual.append((r, c, ws.cell(r, c).value))
print(f"Residual cells in rows 70+: {len(residual)}")
