"""Denominators for the bll-1998 rows of frontier/surface.tsv, with cross-checks.

Run from anywhere: python3 -I units.py [REPO_ROOT]. Reads contents.tsv (the printed
contents, pp. ix-x, read from the publisher-hosted frontmatter sample), checks it against
the independent listings frozen in the log, derives page spans, and counts citation
presence of each unit in library/ (rule R3 of log.md). Exit status 1 on any failed check.
"""
import csv, pathlib, re, sys, unicodedata

here = pathlib.Path(__file__).resolve().parent
root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parents[2]
fails = 0
def check(ok, msg):
    global fails
    print(("ok   " if ok else "FAIL ") + msg)
    fails += (not ok)

ROMAN = {"v": 5, "xi": 11}
units = list(csv.DictReader(open(here / "contents.tsv", encoding="utf-8"), delimiter="\t"))

# --- C1: page spans. Arabic units in printed order must have non-decreasing starts;
# each span ends one page before the next start (or the same page when two units start
# on one page: x.0 and x.1 share p. 1 in chapter 1); the last ends at p. 457.
arabic = [u for u in units if u["kind"] != "front"]
starts = [int(u["start_page"]) for u in arabic]
check(starts == sorted(starts), "C1 arabic start pages non-decreasing in printed order")
for i, u in enumerate(arabic):
    nxt = starts[i + 1] if i + 1 < len(arabic) else 458
    u["end_page"] = max(int(u["start_page"]), nxt - 1)
    u["pages"] = u["end_page"] - int(u["start_page"]) + 1

# --- C2: chapter and back-matter ranges agree with the publisher page (Cambridge Core
# chapter listing, retrieved 2026-12-08; frozen in log.md).
PUBLISHER = {"bll98-ch1": (1, 58), "bll98-ch2": (59, 161), "bll98-ch3": (162, 276),
             "bll98-ch4": (277, 340), "bll98-ch5": (341, 392), "bll98-app1": (393, 407),
             "bll98-app2": (408, 433)}
for row, (a, b) in PUBLISHER.items():
    us = [u for u in arabic if u["row"] == row]
    check(int(us[0]["start_page"]) == a and us[-1]["end_page"] == b,
          f"C2 {row}: contents span {us[0]['start_page']}-{us[-1]['end_page']} = publisher {a}-{b}")
back = {u["unit"]: (int(u["start_page"]), u["end_page"]) for u in arabic if u["kind"] == "back"}
check(back == {"biblio": (434, 446), "notation": (447, 448), "index": (449, 457)},
      f"C2 back matter spans {back} = publisher 434-446, 447-448, 449-457")

# --- C3: section numbers and titles agree with the nLab listing (retrieved 2026-12-08,
# sha256 in log.md), which omits the x.0 introductions. Folded comparison; the known
# wording differences are listed, not hidden.
NLAB = {"1.1": "Notion of Species of Structures", "1.2": "Associated Series",
        "1.3": "Addition and Multiplication", "1.4": "Substitution and Differentiation",
        "2.1": "Pointing and Cartesian Product", "2.2": "Functorial Composition",
        "2.3": "Weighted Species", "2.4": "Extension to Multisort Context",
        "2.5": "Virtual Species", "2.6": "Molecular and Atomic Species",
        "3.1": "Lagrange Inversion", "3.2": "Implicit Species Theorem",
        "3.3": "Quadratic Iterative Methods", "3.4": "Elements of Asymptotic Analysis",
        "4.1": "The Dissymmetry Theorem for Trees", "4.2": "Connected Graphs and Blocks",
        "4.3": "Proof of the Substitution Formula", "4.4": "Asymmetric Structures",
        "5.1": "L-Species", "5.2": "Combinatorial Differential Equations"}
def fold(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())
secs = {u["unit"]: u["title"] for u in units if u["kind"] == "section" and not u["unit"].endswith(".0")}
check(set(secs) == set(NLAB), f"C3 same {len(NLAB)} numbered non-introductory sections as nLab")
diff = [k for k in NLAB if fold(NLAB[k]) != fold(secs.get(k, ""))]
for k in diff:
    print(f"     wording differs at {k}: printed '{secs.get(k)}' / nLab '{NLAB[k]}'")
check(set(diff) == {"2.4", "4.3"}, "C3 wording differs only at 2.4 (article) and 4.3 (plural)")

# --- C4: section start pages already recorded in the repository from a reading of the
# printed contents (docs/journal/2026-12-05-algebra-of-computational-structures.md and
# deltas) agree.
JOURNAL = {"2.3": 79, "2.5": 120, "2.6": 139, "3.1": 164, "3.2": 191, "3.3": 222,
           "5.2": 358, "5.0": 341}
for k, p in JOURNAL.items():
    u = next(u for u in units if u["unit"] == k)
    check(int(u["start_page"]) == p, f"C4 §{k} starts p. {p} as recorded in the journal")

# --- R3: citation presence in library/. On any line that names bll-1998, a unit is
# cited when a section locator §c.s, or a numbered item c.s.k with an item word, or
# 'Appendix k' occurs. Chapter-only mentions are counted separately (they cite a row,
# not a unit). Presence is not depth: many such lines say the book was not read.
ITEM = r"(?:Proposition|Theorem|Lemma|Corollary|Definition|Example|Exercise|Remark|Figure|eq\.|equation)s?\s*\(?(\d)\.(\d)\.\d+"
cited = {}; chapter_only = {}; located = {}; pagechecks = []
for p in sorted((root / "library").rglob("*.md")):
    for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if "bll-1998" not in line:
            continue
        # restrict to the text after the first bll-1998 mention, up to a bll-2013 mention
        seg = line[line.index("bll-1998"):]
        if "bll-2013" in seg:
            seg = seg[:seg.index("bll-2013")]
        hits = set(f"{a}.{b}" for a, b in re.findall(r"§\s?([1-5])\.(\d)", seg))
        hits |= set(f"{a}.{b}" for a, b in re.findall(ITEM, seg))
        hits |= set("app" + k for k in re.findall(r"Appendix\s?([12])", seg))
        for h in hits:
            cited.setdefault(h, set()).add(f"{p.relative_to(root)}:{ln}")
        # R3b: an item locator c.s.k carrying a printed page within the same parenthesis
        # or clause (', p. N' / '(p. N') records a reading of the page, not only a pointer.
        for a, b, pg in re.findall(ITEM + r"[^;()]{0,25}?\(?pp?\. ?(\d+)", seg):
            located.setdefault(f"{a}.{b}", set()).add(f"{p.relative_to(root)}:{ln}")
            pagechecks.append((f"{a}.{b}", int(pg), f"{p.relative_to(root)}:{ln}"))
        for c in re.findall(r"(?:ch\.|[Cc]hapter)\s?([1-5])", seg):
            chapter_only.setdefault(f"bll98-ch{c}", set()).add(f"{p.relative_to(root)}:{ln}")

print("\nrow\tunits\tpages\tcited_units\tcited\tpage_located\tchapter_mentions")
out = []
for row in ["bll98-front", "bll98-ch1", "bll98-ch2", "bll98-ch3", "bll98-ch4", "bll98-ch5",
            "bll98-app1", "bll98-app2", "bll98-biblio"]:
    us = [u for u in units if u["row"] == row]
    c = [u["unit"] for u in us if u["unit"] in cited]
    pages = sum(u.get("pages", 0) for u in us) or "v-xx"
    lo = [u["unit"] for u in us if u["unit"] in located]
    print(f"{row}\t{len(us)}\t{pages}\t{len(c)}\t{' '.join(c) or '-'}\t{' '.join(lo) or '-'}\t{len(chapter_only.get(row, ()))}")
    out.append((row, len(us), pages, len(c), " ".join(c) or "-", " ".join(lo) or "-"))
# C5: every page-located item's printed page lies inside its section's span.
span = {u["unit"]: (int(u["start_page"]), u["end_page"]) for u in arabic}
bad = [(k, pg, w) for k, pg, w in pagechecks if not span[k][0] <= pg <= span[k][1]]
check(not bad, f"C5 {len(pagechecks)} page-located items fall inside their section spans (bad: {bad})")
unk = sorted(set(cited) - {u["unit"] for u in units})
check(not unk, f"R3 every cited locator is a unit of the contents (unmatched: {unk})")
with open(here / "denominators.tsv", "w", encoding="utf-8") as f:
    f.write("row\tunits\tpages\tcited_units\tcited\tpage_located\n")
    for r in out:
        f.write("\t".join(map(str, r)) + "\n")
print("\nper-unit evidence lines:")
for k in sorted(cited):
    print(f"  {k}: {', '.join(sorted(cited[k]))}")
print("page-located (R3b):")
for k in sorted(located):
    print(f"  {k}: {', '.join(sorted(located[k]))}")
print(f"total units {len(units)}; cited {len(set(cited) & {u['unit'] for u in units})}; page-located {len(located)}")
print(f"\n{fails} failed check(s)")
sys.exit(1 if fails else 0)
