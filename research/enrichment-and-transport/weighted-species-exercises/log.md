# Investigation log: weighted-species exercises of bll-2013 §3.1

Investigation `enrichment-and-transport--weighted-species-exercises`. Append-only.

## 2026-12-06 — choice, scope and rule

**Why this.** Owner direction for this swarm run: the thinnest chapters against the new surface denominators. Re-running research/species-foundations/denominators-2013/inventory.py at 445f6fb gave ch1 25/34, ch2 26/66, ch3 12/35 units cited; ch. 3 is the thinnest measurable row (the bll-1998 rows have no denominator). Of ch. 3's 23 uncited units, the multisort ones (the subsection on multisort species and the exercises after the weighted block) were acquired by three peer investigations (`two-sort-species`, `two-sort-function-species`, and a third multisort hold) within 25 seconds of the run start, so this investigation takes the disjoint weighted block: Exercises 3.1–3.6, 3.8, 3.9 (Exercise 3.7 and 3.10–3.12 are already in library/laws/species-powers.md).

**Question (as claimed).** Which weighted-set, weighted-species and series identities (Proposition 3.11, formulas (3.5)–(3.12), the Hermite and Laguerre models) hold exactly, with explicit weight-preserving bijections and finite brute-force weighted cycle-index checks, and what hypotheses does each need?

**Sources.** `bll-2013`, SHA-256 8367784c…445b9, re-fetched 2026-12-06 and hash-verified; text extracted with pdftotext -layout (cache excluded from git); §3.1 pp. 75–83 and Exercises pp. 94–100 read in full. `bll-1998` not accessible, not cited.

**Rule (fixed at claim time, written here before the record).** Every exercise statement in the range is either (i) independently proved in the record, (ii) confirmed by exhaustive enumeration with the range printed and marked computational evidence, or (iii) listed as unknown/open. Every series identity in the range gets an exhaustive check. Each check family is mutated at least once to show it can fail. Budget: one session, one PR.

## 2026-12-06 — results

- witness.py: 5087 checks, 0 failures, ~3 s. Mutations: raising the outer cycle counter in the plethysm (ν_k(a^k) for ν_k(a)) fails (3.7) b, c; perturbing L_2 fails 20 Laguerre checks; perturbing H_3 fails 15 Hermite checks; a wrong inverse of the first-return map fails 794 checks; replacing the cartesian (Hadamard) product of cycle indices by the ordinary product fails d′.
- The extracted text of (3.8) is typographically damaged; the reading Σ_k (k/n)C(n,k)n^{n−k}s^k a^{⟨k⟩} is the one consistent with the source's own s = a = 1 specialisation (p. 81) and with enumeration for n ≤ 6. Not a source error claim.
- Exercise 3.8 c: ξ_j = (t^j + [j even](−1)^{j/2})/√((−1)^{j−1} j) is imaginary for even j; the product c^{σ_j/2}H_{σ_j}(ξ_j) is nevertheless a polynomial (only even powers of √c occur). Checked in that expanded form for every cycle type with n ≤ 7.
- Exercise 3.3 b: first-return bijection found and checked; Exercise 3.9 b reduces to Exercise 3.3 a through the predecessor map on list heads.
- Exercise 3.8 g iv and 3.9 e iv: proved by the cancellation Σ_{P⊆S}(−1)^{|P|} = [S = ∅] (matchings, resp. cut sets on cycles), after a first draft that only gestured at an involution was rewritten before integration.
- Not done: combinatorial proofs of Exercise 3.9 c, d; Proposition 3.11 f′ not computationally checked.
