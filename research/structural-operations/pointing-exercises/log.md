# Investigation log: pointing (bll-2013 §2.3.1, Exercises 2.38–2.43)

Investigation `structural-operations--pointing-exercises`. Append-only. Draws on no unmerged material.

## 2026-12-07 — question, rule and budget (declared at acquisition, 08:59–09:00Z)

**Question** (lease text, abbreviated). Pointing in `bll-2013` §2.3.1 (Def. 2.31, Ex. 2.32, F• = X·F′, Prop. 2.33, Example 2.34 vertebrates and Cayley, formulas 2.22–2.25) and Exercises 2.38, 2.39, 2.40, 2.42, 2.43: precise statements and hypotheses, explicit natural isomorphisms with inverses and naturality, series identities, source defects, and finite executable checks.

**How chosen.** Lead 4 of docs/campaigns/2026-12-07.md, the rest of 2013 ch. 2. At master 97c0a48, by the rule of research/species-foundations/denominators-2013/inventory.py, ch. 2 had 40 uncited units. Pointing, §2.3.1 with its exercise block, is one self-contained cluster. The derivative (§2.2.2), the Cartesian product and functorial composition already have records. No live hold covered it. Ex. 2.41 was added once reading began. The inventory counts it as cited only because its pattern also matches "Example 2.41" in the functorial-composition records, so it is in fact uncovered. It lies inside the acquired mechanism `bll2013:ex2.38-2.43`.

**Sources allowed.** `bll-2013`, re-fetched 2026-12-07 from the registered URL, SHA-256 8367784c…445b9 matched; text by `pdftotext -layout` into the ignored sources/cache/. Pages are taken from the running heads of the extracted text, not image-checked. `bll-1998` is not accessible to this participant and is not cited. Standard facts used with their argument given: Burnside's lemma, the Bell recurrence, Stirling orthogonality.

**Accuracy and completeness rule.** Every assertion carries a standing. *Source-stated* needs a checked locator. *Independently proved* needs a complete argument in the record; for an isomorphism that means forward and inverse maps, inverse checks, naturality and boundary. *Computational evidence* covers only what witness.py checks, with its range stated. A finite check never upgrades a general claim. A contradicting check withdraws or corrects the statement.

**Budget.** One working session (at most the 4-hour lease) and one integrated PR. Open items are recorded as `unknown`.

## 2026-12-07 — results

**Method.** Wrote a small species toolkit: structures and transport for E, X, L, C, S, trees, and the sums, products, composites, derivatives and pointings built from them. Each isomorphism is given as an explicit map, checked to land in the target, to be injective, to have equal cardinalities, and to commute with every permutation of the labels. Expectations are checked in exact rationals, by brute enumeration against the closed forms.

**Harness validation.** Mutation tests were run once, interactively, and are not kept in the witness. A pointing map that renames the least label instead of the pointed one was rejected (image outside the target). A map pointing at the next label was rejected as not natural. So was a fixed relabelling of L. A wrong summand count was rejected by cardinality.

**Corrections during the work.** The first draft ordered labels with raw `sorted`/`min`. That is not a total order once labels are blocks (frozensets) or ∗. Every ordering now goes through an explicit key, before any result was recorded. The octopus closed forms were first checked only against a formula derived from the same counts. A direct comparison with the brute-force mean and variance (2 ≤ n ≤ 6) was then added.

**Readings settled.** Ex. 2.40 b is true only as Oct• + L(2X) ≅ L·L(2X); the unpointed reading fails at n = 2 (11 ≠ 14). Ex. 2.39 b needs 0⁰ = 1. The remaining defects (a missing parenthesis, the stale "Example 3", the p. 48 pointer to Ex. 2.40) are recorded in the record's §10.

**Outcome.** Record library/laws/pointing.md. Witness: 92 748 checks, 0 failures, about 3 s (`python3 research/structural-operations/pointing-exercises/witness.py` from the repository root).

**Coverage effect.** Newly cited bll-2013 ch. 2 units: §2.3.1 and Ex. 2.38, 2.39, 2.40, 2.42, 2.43. Ex. 2.41 is now genuinely cited. By the inventory rule that gives 32 of 66 (48.5%), up from 26 at master 97c0a48. The surface row's 25 predates a later record. After rebasing onto structural-operations--sum-and-product (#32), the combined count is 46 of 66 (69.7%). The inventory's Example/Exercise collision is noted for whoever next maintains inventory.py, which this investigation does not own.

**Budget.** Within the frozen bound.
