"""Citation scan: which numbered items of bll-2013 do library/ records cite?
Lower bound by construction: only explicit 'Kind N.M' mentions in files that name bll-2013."""
import re, sys, pathlib, collections, json
ROOT = pathlib.Path(sys.argv[1])
KIND = {"Definition":"item","Def":"item","Proposition":"item","Prop":"item","Theorem":"item","Thm":"item",
        "Lemma":"item","Corollary":"item","Example":"item","Remark":"item","Exercise":"exercise","Ex":"exercise","Exercises":"exercise"}
pat = re.compile(r"\b(Definition|Def|Proposition|Prop|Theorem|Thm|Lemma|Corollary|Example|Remark|Exercises?|Ex)\b\.?\s+([1-3])\.(\d{1,2})(?![\d.]*\.\d)")
found = collections.defaultdict(set)
files = collections.defaultdict(set)
for p in sorted((ROOT/"library").rglob("*.md")):
    t = p.read_text(encoding="utf-8")
    if "bll-2013" not in t: continue
    for m in pat.finditer(t):
        k = KIND[m[1]]
        found[(k,int(m[2]))].add(int(m[3])); files[(k,int(m[2]),int(m[3]))].add(p.name)
out = {f"{k}-ch{c}": sorted(v) for (k,c),v in sorted(found.items())}
print(json.dumps(out))
