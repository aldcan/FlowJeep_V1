import sys
import openpyxl
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('paper/Group 1 - Gantt Chart (4).xlsx', data_only=True)
ws = wb['Gantt Chart']

cols_to_check = ['CE', 'CK', 'CL', 'CN', 'CO', 'CP', 'CV', 'CW', 'DE', 'DF', 'DH', 'DI', 'DT', 'DU', 'DW']
for c_letter in cols_to_check:
    c_idx = openpyxl.utils.column_index_from_string(c_letter)
    v6 = ws.cell(6, c_idx).value
    v7 = ws.cell(7, c_idx).value
    v8 = ws.cell(8, c_idx).value
    print(f"Col {c_letter} ({c_idx}): r6={v6}, r7={v7}, r8={v8}")
