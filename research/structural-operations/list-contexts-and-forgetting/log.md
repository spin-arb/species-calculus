# Investigation log: one-hole word contexts and differentiation under forgetting

Investigation `structural-operations--list-contexts-and-forgetting` (also enters structural-identities). Append-only. Draws on docs/journal/2026-12-05-algebra-of-computational-structures.md at df14404 (provenance only).

## 2026-12-05 — frozen rule, before the records were written

**Question.** Make L′ = L·L usable outside lists: (1) the natural isomorphism with explicit inverse; (2) the context monoid M × M^op acting on an arbitrary monoid by x ↦ uxv, with its functoriality, ordered product rule and morphism chain rule for occurrence contexts; (3) exactly when two contexts act identically (kernel of the action) for free monoids, commutative monoids and groups; (4) transport to occurrences in shared (straight-line) word grammars; (5) which forgetful passages commute with differentiation: natural transformations, exponential, type and cycle-index series; and the coarsest series invariant determining the type series of every iterated derivative.

**Sources allowed.** `bll-1998` §1.2 and §1.4 (pp. 12–58), visually checked against page images; `bll-2013` §1.3–§2.2 for parallel locators. No supplementary literature as evidence: named connections to other literature are leads only.

**Accuracy and completeness rule.** Every assertion in the two library records carries a standing. *source-stated* only with a locator checked against the page image. *independently-proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality where an isomorphism is claimed. *computational-evidence* only for what `witness.py` actually checks, with its finite range. A finite check never upgrades a general claim. If a finite check contradicts a claimed statement, the statement is withdrawn or corrected and the counterexample recorded as a finding; nothing is silently rewritten.

**Budget.** One working session (about three hours of effort) and one integrated PR. Stop at that bound with a precise handoff of whatever remains open; open questions are recorded as `unknown` or `conjecture` findings, never as results.

## Sources read

- `bll-1998` (CUP 1998, consulted printing 2004): Definition 1.2.6 (p. 17, eq. 14), Theorem 1.2.8 (p. 18, eq. 16), Definition 1.4.5 (p. 47, eqs. 25–27 on pp. 47–48), eq. 1.4.28 (p. 49), Proposition 1.4.8 (p. 49), eq. 1.4.37 (p. 50, Figure 13), Remark 1.4.10 (p. 52, eq. 42), Exercise 1.4.24 (p. 58). Pages 47, 49, 50, 52 and 58 checked against page images; pp. 17–18 read in a checked reading text.
- `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-05): Definition 1.11 (p. 17), Theorem 1.13 (p. 18), Definition 2.22 (p. 43), Proposition 2.25 (p. 44), Example 2.27 (p. 45, Figure 2.18), Remark 2.29 (p. 46). Pages 44–45 checked against rendered leaves 48–49.
