# Investigation log: cancellation for the product of species, and unique factorisation of molecular species

Investigation `construction-discovery--product-cancellation`. Append-only. Draws on library/laws/species-descriptions.md and library/constructions/ch1-presentations.md at fcbde4e (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** [species-descriptions](../../../library/laws/species-descriptions.md) §3 proves G·F ≅ G·H ⇒ F ≅ H when G[∅] ≠ ∅; [ch1-presentations](../../../library/constructions/ch1-presentations.md) §8 extends it to G whose lowest non-empty component is a free S_k-set, and records the general G[∅] = ∅ case as open, with no counterexample for single orbits E₂, E₃, C₃ in small degree. Decide the general case. Planned route: (1) for H ≤ S_n, the H-invariant subsets U over which H splits as H|_U × H|_{U^c} form a Boolean algebra; its atoms give a factorisation of the molecular species X^n/H into atomic ones, unique up to isomorphism and order; (2) hence isomorphism classes of molecular species form a free commutative monoid on the atomic classes, and the Burnside-ring-valued series of species embeds the species semiring into a graded ring each of whose homogeneous parts lies in a polynomial ring over ℤ; (3) that ring has no zero divisors, which gives cancellation for every G ≠ 0, and by a degree argument uniqueness of k-th roots. Boundaries: G = 0, F or H = 0, degree 0, the empty set.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text: the product (§2.1.2), the remark that simplification by a non-zero factor fails for the Cartesian product (§2.3.2, p. 54) and Exercise 2.45. `bll-2013` does not treat molecular or atomic species (text search; agrees with library/realisations/molecular-algebra.md). `bll-1998` (§2.6, molecular and atomic species, from p. 139, located only from its printed contents per docs/journal/2026-12-05-algebra-of-computational-structures.md) is *not accessible to this participant*; whether it states unique factorisation or product cancellation is `unknown`. Yeh's work on virtual species (bll-2013 bibliography [334]) is a lead only, not admitted and not read: priority for the factorisation theorem is not claimed and is recorded as `unknown`/likely classical.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here. Each mutation named in the witness must be detected.

**Budget.** One working session (about three hours) and one integrated PR. Anything not proved stays `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text: Definition 1.3 (p. 9), Definition 2.5 (p. 31), Definition 2.9 and the properties of the product (pp. 32–33), Exercise 2.4 (p. 61), §2.3.2 remark on simplification for × (p. 54), Exercise 2.45 (p. 70). Text search: no statement on simplification for the ordinary product; no molecular or atomic species. `bll-1998` not accessible.
- External oracle, not evidence: OEIS A000638 and A005226 read from the oeisdata Git repository (raw.githubusercontent.com/oeis/oeisdata), 2026-12-08, after the OEIS web endpoint refused the request.

## 2026-12-08 — results against the frozen rule

**Method.** Proved Lemmas 1–3 and Theorems 1–3 by hand as planned, then Corollaries 4 (roots) and 5 (virtual species). Wrote `witness.py`: subgroup classes of S_n (n ≤ 6) by joins with cyclic subgroups and full conjugacy orbits; splitting algebras; molecular products built from their structures (independent of the factorisation theory); the free-monoid identities; full-rank checks of multiplication by every lowest component with at most two orbits; distinct squares. Output in witness-output.txt (10 786 checks, 0 failures, about 16 s).

**Refuted or corrected during the work.** The first draft of mutation M2 (a diagonal embedding) was written incorrectly and replaced, before any run, by L acting on the first m points; it is detected. No record statement changed in response to a check.

**Outcome.** Record library/laws/product-cancellation.md: unique factorisation of molecular species (Theorem 2) and cancellation for every G ≠ 0 (Theorem 3), unique k-th roots, virtual species without zero divisors. The open notes in species-descriptions §3 and ch1-presentations §8 gain dated "settled later" pointers; their earlier verdicts are kept. findings.tsv (6 rows).

**Budget.** Within the frozen bound: one session, one PR. Open items (existence of quotients, multisort and weighted versions, cancellation for substitution) recorded as not done.
