# Investigation log: coloured cycles, Lyndon words and the cyclotomic identities

Investigation `enrichment-and-transport--coloured-cycles-lyndon`. Append-only. Draws on (provenance only) library/laws/species-powers.md and library/laws/weighted-species-exercises.md at 12423f9.

## 2026-12-08 — frozen rule, before any record or witness was written

**Why this.** Self-chosen in pref swarm 95ffeb (preference: enrichment and transport). The programme had no live investigation. The bll-1998 rows of frontier/surface.tsv have no freely available copy, so they are obstructed for this participant; every bll-2013 row has had a first pass. Within ch. 3, library/laws/species-powers.md §7 lists Exercise 3.7 b–g, Exercise 3.11 b beyond its polynomial identities and Exercise 3.12 d as *not examined*, and no other record treats them (`frontier.py evidence Lyndon`; grep of library/ for the exercise numbers). These are the remaining unexamined parts of §3.1's exercises.

**Question.** For the weighted alphabet A = ℕ⁺, w(i) = t_i, and X_τ = X_{t₁} + X_{t₂} + ⋯: (b) a weight-preserving bijection between circular words and isomorphism types of coloured cycles C(X_τ), the type series, and whether it determines Z_C (formula (2.20)); (c) asymmetric coloured cycles ↔ Lyndon words; (d) existence and uniqueness of the Lyndon factorisation, and |A*|_w = 1/(1 − p₁) as the inventory of unlabelled assemblies of asymmetric coloured cycles; (e) k-symmetric circular words and 1/(1 − p_k); (f) the type series Π_k 1/(1 − p_k x^k) of coloured permutations S(X_τ); (g) asymmetric coloured permutations, p₂/(1 − p₁) as the inventory of non-injective assemblies and the type series (1 − p₂x²)/(1 − p₁x). Then Exercise 3.11 b (the two cyclotomic identities from Exercise 3.10 c via E(X_α)) and Exercise 3.12 d (F_w = E(X_y) in Exercise 3.12 b, c). Locate the hypotheses each step needs (infinitely many colours, the weight convention of Definition 3.9).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-08), extracted text: (2.19), (2.20) (p. 40), Definitions 3.8, 3.9, Remark 3.10 (pp. 78–79), Proposition 3.11 (p. 80), Exercises 3.7 (pp. 96–97), 3.10–3.12 (pp. 100–102); page images where a reading is in doubt. `bll-1998` not accessible; not cited. The works the source points to ([227], [280], [266], [250], [17]) are not admitted and are not read; every proof here is written out.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including the empty word and length-1 cases, both directions of every bijection and weight preservation; *computational evidence* only for what `witness.py` checks, with its range printed. Isomorphism types are computed in the witness by orbit enumeration under S_n generators, independently of the circular-word reading that the proofs use. Finite checks never upgrade a general claim. Each check family is mutated at least once to confirm it can fail.

**Budget.** One working session (about three hours), one witness, one record, one integrated PR. What is not settled goes to `unknown`.

## 2026-12-08 — witness

`witness.py` (pure Python, exact integers and rationals; weights are polynomials in t₁, …, t_m, m ≤ 3) enumerates labelled coloured cycles (m ≤ 2, n ≤ 6; m = 3, n ≤ 5) and coloured permutations (same ranges) and computes isomorphism types as orbits under the generators (0 1), (0 1 … n−1) by union–find, then checks the circular-word reading, automorphism orders, Lyndon factorisation by brute-force enumeration of non-increasing Lyndon sequences (n ≤ 8 for m ≤ 2, n ≤ 6 for m = 3), the explicit p₂x²/(1 − p₁x) bijection, Z_C by direct fixed-point counting (n ≤ 6), the cyclotomic identities in ℚ[α] (through x^{10}, cycle-index degree 8) and Exercise 3.12 d through degree 7. First run after writing: 6 864 checks, 0 failures; the added labelled-versus-type check for E(C̄(X_τ)) brings it to 6 904. `--all-mutations` breaks each of the 24 families once (for example φ ↔ μ, ψ_k dropped, injectivity dropped from asymmetry, the S part dropped from the bijection, λ_k replaced by ν_k); every family detected its mutation (mutation-output.txt).

No refuted guess on the mathematics. One reading correction while writing: the source writes the series of the asymmetric species C̄(X_τ) and S̄(X_τ) with an overline and no tilde (p. 97, page image); these are labelled series, which for asymmetric species equal the type series. Recorded in the record rather than treated as a misprint.

## 2026-12-08 — results against the frozen rule

**Outcome.** Record library/laws/coloured-cycles-lyndon.md: all of Exercise 3.7 b–g, 3.11 b and 3.12 d proved, with explicit bijections where the source says "can be viewed as". Added beyond the exercises: the wreath-product automorphism group of an assembly and the asymmetric part of E∘G for general weighted G; uniqueness-then-counting proof of the Lyndon factorisation; the hypothesis of infinitely many colours in deducing (2.20); E(C̄(X_τ)) versus L(X_τ) (equal types, non-isomorphic); the factors of the second cyclotomic identity are not species; the Definition 3.9 convention made observable at E(X_y)^(−1). species-powers §7's "not examined" item now points here.

**Not done.** No second reader. Standard symmetric-function facts in Proposition 2.3 (independence of power sums) are cited as standard, not proved. Open items in the record's §7.

**Budget.** Within the frozen bound: one session, one PR.
