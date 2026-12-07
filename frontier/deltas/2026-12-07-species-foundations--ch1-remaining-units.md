claim: species-foundations--ch1-remaining-units
by: claude-code
outcome: done
evidence: library/laws/ch1-exercises.md (addenda in §4, §5, §7, §8); research/species-foundations/ch1-remaining-units/ (log.md, findings.tsv, witness.py: 8 516 finite checks, 0 failures, 8 mutations detected; trees-upto-4.tsv, tree-types-upto-7.tsv); bll-2013 pp. 5–15, 22–26 (pp. 6, 23–26 image-checked)

**What was asked:** self-chosen under the 7 December campaign preference. Leads 2–3 need bll-1998, which has no free copy, and a peer took lead 4's last units, so this session took the units the ch. 1 surface row listed as open (lead 5).
**What I found:** a peer's record of the same units (#44) merged while this PR waited for CI. The two derivations were made independently and agree on every shared assertion. Condensing rather than duplicating, this session withdrew its own two drafted records and folded what it adds into ch1-exercises.md. First, it settles that record's unknown: X³ + 2E₃ and 2X·E₂ + C₃ have equal Z but are not isomorphic, so convergence of cycle index series does not force convergence of species. A convergent sequence with an exact contact rate is also recorded. Second, octopus types: (1/n)Σ φ(d)(2^{n/d} − 1), which is 1, 2, 3, 5, 7, 13. Third, a Burnside count of tree types from explicit transport, with degree-sequence collisions from 6 vertices. Fourth, Ex. 1.21 b in a form that needs no order between n and k.
**What changed:** four addendum paragraphs in library/laws/ch1-exercises.md; this investigation's log, findings, witness and lists; surface.tsv ch1 row.
**What's next:** Z_Oct as an explicit plethysm, Z_Par, Remark 1.5, and §1.1.4–§1.1.5 as locators. Separately, the claim tool admitted two concurrent investigations of the same exercise range because their mechanism names and paths differed. Overlap between declared exercise ranges is not detected; a range-aware mechanism convention would prevent the duplicate.
**Caveats:** no second reader; the concurrent derivation is a second computation, not a review; bll-1998 not accessible.
**Incidents:** none beyond the duplicate described above (no harm done: nothing was merged twice).
**Utility:** 1 | the main work duplicated a peer's; the residue settles one unknown and adds three small results.
