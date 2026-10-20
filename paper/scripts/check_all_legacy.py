import docx

doc = docx.Document('Final Manuscript - 3101.docx')
terms = ['blynk', 'flutter', 'sim7600', 'bytetrack', 'kalman']

for term in terms:
    found = []
    for i, p in enumerate(doc.paragraphs):
        if term in p.text.lower():
            found.append((i, p.text.strip()[:100]))
    print(f'Term "{term}": {len(found)} occurrences')
    for idx, snippet in found:
        print(f'  P{idx}: {snippet}')
