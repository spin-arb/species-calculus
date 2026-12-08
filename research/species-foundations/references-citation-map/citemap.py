"""Citation map of the bll-2013 bibliography (rules frozen in log.md §0).

Run from the repository root once sources/cache/b.txt exists
(pdftotext -layout of the SHA-pinned PDF). Writes matches.tsv and
entries_cited.tsv beside this file; prints a summary. Reproduces nothing
of the manuscript's prose: a match row keeps only a 24-character window
of mathematical notation around a bracket for disposition.
"""
import re, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
t = open('sources/cache/b.txt').read()
bibstart = t.index('Bibliography\n\n [1]')
body, bib = t[:bibstart], t[bibstart:]
idx_start = bib.find('\nIndex') if '\nIndex' in bib else len(bib)
entries = sorted({int(m[1]) for m in re.finditer(r'^\s*\[(\d+)\]\s+[A-Z]', bib, re.M)})
N = max(entries)
assert entries == list(range(1, N + 1)), 'bibliography not contiguous'

def page(pos):  # printed page = leaf - 4
    return t.count('\f', 0, pos) + 1 - 4

# unit headings in the body
heads = []
for m in re.finditer(r'^\s*(\d\.\d(?:\.\d)?)\s{2,}[A-Z]', body, re.M):
    heads.append((m.start(), '§' + m[1]))
for m in re.finditer(r'^\s*Exercise (\d\.\d+)\.', body, re.M):
    heads.append((m.start(), 'Ex ' + m[1]))
heads.sort()
def unit(pos):
    u = '§0.1'
    for p, h in heads:
        if p <= pos: u = h
        else: break
    return u

OK_BEFORE = set(' \t\n(,;')
rows, cited = [], defaultdict(list)
for m in re.finditer(r'\[([0-9][0-9 ,–\-]*)\]', body):
    inner = m[1]
    nums = []
    for part in re.split(r'\s*,\s*', inner.strip()):
        r = re.fullmatch(r'(\d+)\s*[–\-]\s*(\d+)', part)
        if r: nums += list(range(int(r[1]), int(r[2]) + 1))
        elif part.isdigit(): nums.append(int(part))
        else: nums = None; break
    before = body[m.start() - 1] if m.start() else '\n'
    win = body[max(0, m.start() - 12):m.end() + 12].replace('\n', ' ').replace('\t', ' ')
    ok = nums is not None and all(1 <= n <= N for n in nums) and before in OK_BEFORE
    disp = 'citation' if ok else 'rejected'
    if ok and page(m.start()) == 58 and m[0] == '[2]':
        ok, disp = False, 'override: rejected'  # p. 58 §2.4: a displaced ℘ superscript in a display (℘[2][σ]), not a citation (log §1)
    rows.append((page(m.start()), unit(m.start()), m[0], disp, repr(before), win))
    if ok:
        for n in nums: cited[n].append((page(m.start()), unit(m.start())))

with open(os.path.join(HERE, 'matches.tsv'), 'w') as f:
    f.write('page\tunit\tbracket\tdisposition\tchar_before\twindow\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
with open(os.path.join(HERE, 'entries_cited.tsv'), 'w') as f:
    f.write('entry\tlocators\n')
    for n in sorted(cited):
        f.write(f'[{n}]\t' + '; '.join(f'p. {p} {u}' for p, u in cited[n]) + '\n')
print('entries', N, 'bib page', page(bibstart))
print('matches', len(rows), 'citations', sum(r[3] == 'citation' for r in rows),
      'distinct entries cited', len(cited))
