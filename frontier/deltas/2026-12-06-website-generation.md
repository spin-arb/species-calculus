claim: website-generation
by: claude-code
outcome: done
evidence: website/build.py, website/tests/{check_site,test_inclusion,look}.py, .github/workflows/website.yml; PR (see claim `pr`)

**What was asked:** owner architectural correction: the Zensical site becomes an automatic, legible rendering of library/, replacing the hand-written exposition pages and fixed five-page test.
**What I found:** all 15 records (14 at start, plus #17's noncommutative Newton–Strahler record, picked up on rebase with no site edit) render at `/<id>/` with statement, standing, fields, full argument, dependencies, backlinks and revision-pinned research evidence. Faithful rendering needed three guards the records rely on: `_` and intraword `*` are mathematics, `<` is text, `F[f](s)` is transport, not a link; TeX spans are left untouched. A long inline formula in #17 overflowed a phone; such formulas now scroll in their own box.
**What changed:** new generator `website/build.py` (discovery, staged docs, generated nav/zensical config, records index, relations, literature citations); `website/docs/` keeps only the purpose and literature templates and assets (the two manual expositions removed; their URLs are now generated from the same ids); `zensical.toml` is the template; tests rewritten; workflow triggers now include `library/**`, `research/**`, `sources/registry.tsv`, full-history checkout and the inclusion test. Claim website-generation opened and closed.
**What's next:** nothing owed. Optional: a notation convention would let Unicode records opt into TeX; per-record social cards; record-level `llms.txt`/JSON exports as in knuth-fascicles.
**Caveats:** Unicode notation is shown verbatim, not typeset; KaTeX and its fonts still load from the pinned CDN (as before). Evidence pins use the last commit touching each file, so CI needs full history (configured).
**Incidents:** none
**Utility:** 3 | researchers publish by merging records; the site can no longer drift from the library.
