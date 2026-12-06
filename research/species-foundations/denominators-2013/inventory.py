#!/usr/bin/env python3
"""Denominator inventory for bll-2013 rows of frontier/surface.tsv.
Reads only the locally cached pinned PDF text (sources/cache/b.txt, from pdftotext -layout of the
SHA-256-pinned book.pdf) and library/ + research/ Markdown. Emits labels and counts only, no source text."""
import re,sys,glob,collections
t=open('sources/cache/b.txt').read().split('\n')
# TOC leaf units (printed contents, pp. i-ii): lines 14-58
toc=[]
for l in t[:62]:
    m=re.match(r'\s*(\d\.\d+(?:\.\d+)?)\s+([A-Z].*?)\s*(?:\. ){3,}',l)
    if m: toc.append(m[1])
secs={s for s in toc}
leaf=[s for s in toc if s.count('.')==2 or (s.count('.')==1 and not any(x.startswith(s+'.') for x in toc) and s not in('1.3','2.5','3.3'))]
rng={'1':(1092,1352),'2':(2948,3676),'3':(4648,5524)}
ex={}
for n,(a,b) in rng.items():
    got=sorted({int(m[1]) for l in t[a:b] for m in [re.match(r'\s*Exercise \d\.(\d+)\.',l)] if m})
    ex[n]=list(range(1,got[-1]+1))  # numbering verified contiguous; one heading (2.2) is garbled by pdftotext layout
bib=sorted({int(m[1]) for l in t[5524:] for m in [re.match(r'\s*\[(\d+)\]',l)] if m})
units={'intro':['0.1'],'ch1':[s for s in leaf if s[0]=='1']+[f'Ex 1.{i}' for i in ex['1']],
 'ch2':[s for s in leaf if s[0]=='2']+[f'Ex 2.{i}' for i in ex['2']],
 'ch3':[s for s in leaf if s[0]=='3']+[f'Ex 3.{i}' for i in ex['3']],
 'references':[f'[{i}]' for i in bib]}
# citations in records
txt=''
for f in glob.glob('library/**/*.md',recursive=True)+glob.glob('research/**/*.md',recursive=True)+glob.glob('research/**/*.tsv',recursive=True):
    if 'denominators-2013' in f: continue
    txt+=open(f).read()+'\n'
cited=set()
for m in re.finditer(r'Ex(?:ercises?|s?\.)\s*((?:\d\.\d+[a-z]?(?:\s*(?:,|and|–|-|to|&)\s*)?)+)',txt):
    nums=re.findall(r'(\d)\.(\d+)',m[1])
    seq=[(c,int(n)) for c,n in nums]
    for c,n in seq: cited.add(f'Ex {c}.{n}')
    if re.search(r'(–|-|to)\s*\d\.\d+',m[1]) and len(seq)>=2:
        for k in range(seq[0][1],seq[-1][1]+1): cited.add(f'Ex {seq[0][0]}.{k}')
for m in re.finditer(r'(?:§|Section |Sections? )(\d\.\d+(?:\.\d+)?)',txt):
    cited.add(m[1])
for m in re.finditer(r'\[(\d+)\]',txt): cited.add(m[0])  # weak: markdown refs; reported separately
rows=[]
for k,u in units.items():
    hit=[x for x in u if x in cited and k!='references']
    rows.append((k,len(u),len(hit)))
    print(k,len(u),len(hit),file=sys.stderr)
print('row\tdenominator_units\tcited_units\tunits')
for k,u in units.items():
    hit=[x for x in u if x in cited] if k!='references' else []
    print(f'{k}\t{len(u)}\t{len(hit)}\t'+' '.join(u))
