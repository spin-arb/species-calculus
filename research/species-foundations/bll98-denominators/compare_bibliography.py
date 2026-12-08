"""Compare entry numbers cited in the bll-1998 preface (pp. xi-xix, publisher-hosted
frontmatter sample, sha256 5c6038e6...) with the bll-2013 bibliography identities
(research/species-foundations/references-citation-map/entries.tsv).

Frozen rule: an entry AGREES when every surname named at the citation occurs among the
2013 entry's first_surname/other_surnames (accents, case and hyphens folded, 'de Bruijn'/'van Lint'
particles kept); otherwise DISAGREES. Then test the shift hypothesis: does the named
author set match 2013 entry n-1 instead?
"""
import csv, sys, unicodedata, pathlib
here = pathlib.Path(__file__).resolve().parent
ent = here.parent / "references-citation-map" / "entries.tsv"

def fold(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().replace("-", " ").strip()

E13 = {}
with open(ent, encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        names = [r["first_surname"]] + [x for x in r["other_surnames"].split(",") if x.strip()]
        E13[int(r["entry"])] = (set(fold(x) for x in names), r["year"], r)

rows = list(csv.DictReader(open(here / "preface_citations.tsv", encoding="utf-8"), delimiter="\t"))
seen = set(); agree = []; disagree = []
for r in rows:
    n = int(r["entry"]); assert n not in seen, n; seen.add(n)
    named = set(fold(x) for x in r["named_surnames"].split(";"))
    def match(k):
        return k in E13 and named <= E13[k][0]
    (agree if match(n) else disagree).append((n, r, match(n - 1), match(n + 1)))
print(f"distinct entries cited in preface: {len(rows)}; range {min(seen)}..{max(seen)}")
print(f"agree with bll-2013 same number: {len(agree)}")
print(f"disagree: {len(disagree)}")
for n, r, m1, p1 in disagree:
    e = E13.get(n)
    print(f"  [{n}] p.{r['page']} named {r['named_surnames']}; 2013 [{n}] = {e[2]['first_surname']} {e[2]['other_surnames']} {e[1]}; matches 2013 [{n-1}]: {m1}; [{n+1}]: {p1}")
lo = [n for n,*_ in agree if n < 22]; hi = [n for n,*_ in agree if n > 22]
print(f"agreeing below 22: {len(lo)}, above 22: {len(hi)}; max entry cited {max(seen)} (2013 has {max(E13)})")
sys.exit(0)
