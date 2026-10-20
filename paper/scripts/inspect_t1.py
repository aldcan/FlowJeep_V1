# -*- coding: utf-8 -*-
with open('paper/scripts/generate_chapter_3.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Table 1:')
end_idx = text.find('Table 2:', idx)
table1_slice = text[idx:end_idx]

import re
matches = [line.strip() for line in table1_slice.splitlines() if line.strip().startswith('("') and line.strip().endswith('),')]
print(f"Total tuple lines: {len(matches)}")
for m in matches:
    print(m[:80].encode('ascii', errors='replace').decode('ascii'))
