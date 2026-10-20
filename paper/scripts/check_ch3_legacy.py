import docx

doc = docx.Document('Final Manuscript - 3101.docx')
terms = ['blynk', 'flutter', 'sim7600', 'bytetrack', 'kalman']

print("=== CHECKING CHAPTER 3 (P370 to P591) ===")
ch3_hits = []
for i in range(370, 592):
    p = doc.paragraphs[i]
    for term in terms:
        if term in p.text.lower():
            ch3_hits.append((i, term, p.text.strip()[:100]))

print(f"Total occurrences in Chapter 3: {len(ch3_hits)}")
for idx, term, snippet in ch3_hits:
    print(f"P{idx} [{term}]: {snippet}")
