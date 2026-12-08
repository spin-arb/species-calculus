"""Entry identity (number, first-named surname, year) and name-consistency
checks for the bll-2013 bibliography (log.md §0, rules 1, 5; §2 below).
Run from the repository root after citemap.py. Writes entries.tsv.
Keeps only surnames and years: facts needed for a locator, not entries."""
import re, os, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
t = open('sources/cache/b.txt').read()
bs = t.index('Bibliography\n\n [1]')
b = t[bs:]
end = b.find('\nIndex\n')
b = b[:end] if end > 0 else b
b = re.sub(r'\n\s*\d+\s+BIBLIOGRAPHY\s*\n|\nBIBLIOGRAPHY\s+\d+\s*\n|\n\s*\d{3}\s*\n', '\n', b)
b = re.sub(r'\s+\d{3}\s+BIBLIOGRAPHY\s', ' ', b)
b = re.sub(r'\s+BIBLIOGRAPHY\s+\d{3}\s', ' ', b)
E = {}
for e in re.split(r'\n\s*(?=\[\d+\]\s+[A-Z])', b):
    m = re.match(r'\[(\d+)\]\s*(.*)', e, re.S)
    if m: E[int(m[1])] = ' '.join(m[2].split())
def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
def authors(s):
    out = []
    for part in re.split(r',\s+|\s+and\s+', s):
        part = re.sub(r'^and\s+', '', part.strip())
        m = re.fullmatch(r'((?:[A-ZÀ-Ž][a-zà-ž]?\.\s?-?\s?)+)\s*(.+)', part)
        if not m or len(m[2].split()) > 3 or any(w[0].islower() and w not in ('de', 'van', 'von', 'der', 'la', 'le', 'du', 'da') for w in m[2].split()):
            break
        out.append(m[2].strip())
    return out
HAND = {40: 'Bromwich'}  # hand-read: surname prefixed by a particle the parser rejects (log §2)
rows = []
for n in sorted(E):
    s = E[n]
    au = authors(s)
    yrs = re.findall(r'\b(1[6-9]\d\d|20[01]\d)\b', s)
    rows.append((n, HAND.get(n) or (au[0] if au else 'unknown'), ', '.join(au[1:]) if len(au) > 1 else '', yrs[-1] if yrs else 'unknown'))
with open(os.path.join(HERE, 'entries.tsv'), 'w') as f:
    f.write('entry\tfirst_surname\tother_surnames\tyear\tcontained_in\n')
    for r in rows:
        inn = re.search(r'\bin \[(\d+)\]', E[r[0]])
        f.write('\t'.join(map(str, r)) + '\t' + (f'[{inn[1]}]' if inn else '') + '\n')
first = {r[0]: r[1] for r in rows}
allnames = {r[0]: fold(r[1] + ' ' + r[2]) for r in rows}
# alphabetical order anomalies
prev = ''
for r in rows:
    k = fold(r[1]).replace(' ', '')
    if k < prev: print('ORDER', r[0], r[1], 'after', prev)
    prev = k
# name-consistency of in-text "Name [n]" citations
body = t[:bs]
for m in re.finditer(r'([A-ZÀ-Ž][\ẅ’\-–À-ž ]{1,40}?)\s+\[(\d+(?:,\s*\d+)*)\]', body):
    pre = m[1].split()[-1] if m[1].split() else ''
    if body[m.start(2) - 2] not in ' \n[': continue
    names = [fold(x) for x in re.split(r'[–-]', pre) if len(x) > 1]
    for n in map(int, m[2].split(',')):
        if n in allnames and names and not all(x.rstrip('̈') in allnames[n] or x[:4] in allnames[n] for x in names):
            print('NAME', n, repr(pre), '->', first[n], '|', allnames[n][:60])
