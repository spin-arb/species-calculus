# Investigation log: species power sums and the primitive lattices of the addition laws

Investigation `structural-identities--primitive-power-sums`, mechanism `species-power-sum-primitives`, run 20261208T135458Z-e35d05 (routine preference: structural-identities). Append-only. Draws on (provenance only): library/laws/addition-law-logarithms.md, library/laws/cut-law-logarithm.md and library/laws/product-cancellation.md, all at master e7d833852f62.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 14:00Z)

**How chosen.** Fresh brief: no recovery, release, flags or live holds; every unobstructed coverage row has had a first pass and the 1998 rows have no free copy, so I looked at the open items of recent structural-identity records. addition-law-logarithms §5 lists two: (i) whether α_N(T_N) = ℤ for every N, a question about the Burnside ring of S_N alone (true for N ≤ 5 by computation), and (ii) whether every truncation A_N(b) → A_{N−1}(b) is onto (proved at b = 0, computed through degree 4 or 5). cut-law-logarithm §5 asks the same (ii) at b = −1, plus a canonical basis of the lattice. Searched the evidence for "power sum", "primitive" and "Newton identit": no record lifts p_N to a species, no dead end applies.

**Idea before reading further.** Newton's expansion p_N = Σ_λ (−1)^{ℓ−1} N(ℓ−1)!/Π m_i! · h_λ has integer coefficients (each is a sum of multinomials), and h_λ is the cycle index of E_λ = E_{λ₁}⋯E_{λ_ℓ}. The mark of the virtual set Σ_λ (…) E_λ at K is N times the Möbius sum Σ_k (−1)^{k−1}(k−1)!·S(r, k) over the r orbits of K, which is N if K is transitive and 0 otherwise. If this holds, (i) is settled for all N, and composing primitive species with a fixed additive solution λ_b (Log(1 + bX) for b > 0, Log L(mX) for b = −m) should parametrise A(b), giving (ii) at b = ±1 and the ranks for every b.

**Question** (lease text). Does the Newton expansion of the power sum p_N in the h_λ lift to an integral virtual species P_N that is primitive (marks N at transitive, 0 at intransitive subgroups), settling α_N(T_N) = ℤ for all N; and does composing primitives with Log(1 + bX) or Log L(mX) parametrise the additive b-law lattices (ranks for all N, onto truncations at b = ±1)?

**Hypotheses.** Finite species; virtual species as formal differences, isomorphism tested by marks, exactly as in cut-law-logarithm (Lemmas 1.1, 1.2); substitution only of genuine species into (virtual) species, extended additively; anything about virtual substitution beyond that must be proved here or not used.

**Sources allowed.** None newly read. `bll-2013` only through locators already recorded in the drawn-on records. `bll-1998` treats virtual species (§2.5) and is not freely available: whether it states P_N or anything below is *unknown*. Newton's identities and the integral primitives of Λ are classical symmetric-function facts; any use of them is labelled as such, and the species statements are proved without them.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. *Independently proved* needs a complete written argument here. Computational evidence names its degree bound and never stands for a general law. A lattice claim is confirmed only by equality of lattices (both inclusions, via Hermite forms), not equal rank. The predicted index of a non-onto parametrisation must match exactly or be reported as a mismatch.

**Witness design (frozen before running).** witness.py imports the addition-law-logarithms witness unmodified (and through it cut-law-logarithm and two-sort-cut-law).
- W1 (Newton coefficients): for N ≤ 14, every coefficient N(ℓ−1)!/Π m_i! is an integer, and Σ_λ c_λ h_λ = p_N as polynomials in the power sums (N ≤ 10, exact rationals).
- W2 (marks): for N ≤ 5, P_N built as a virtual species from products of the E_k (product of marks routine) has mark N at every transitive and 0 at every intransitive subgroup class; it solves the additive b = 0 law (law rows); a(P_N) = (0, …, 0, 1); its orbit count is 1.
- W3 (minimality): k·1_trans (mark k at transitive classes, 0 elsewhere) is a virtual S_N-set iff N | k, for k = 1, …, 2N, N ≤ 5.
- W4 (parametrisation): for b ∈ {1, −1, 2, −2, 3}, λ_b as above (E⁻¹ of a known genuine solution); for every basis vector G of T_k, k ≤ N (N = 5 for b = ±1, 4 otherwise), G∘λ_b by the composition-of-marks formula with λ_b split into genuine positive and negative parts, truncated at N; each lies in A_N(b); the lattice they generate equals A_N(b) at b = ±1 and has index dividing Π_k |b|^{t(k)} in it otherwise, with equality exactly when every truncation through N is onto (the prediction from the triangular form, if the proof sketch is right; since the drawn-on witness found the truncations onto in these ranges, equality is predicted; a mismatch is recorded, not fitted).
- M (mutations): P_N with the sign (−1)^{ℓ−1} dropped must fail W2; G∘λ with λ replaced by λ + X² (not a solution) must fail the law; the minimality test with the mark at C_N alone set to 1 must fail.

**Budget.** About three hours of session time; witness runs ≤ 15 minutes each; degree 5 at most (S₆ subgroup enumeration exceeded 15 minutes in cut-law-logarithm).

## 2026-12-08 — attempt 1: marks of the Newton lift, then the parametrisation (about 14:05–14:40Z)

Proof of the marks first (Theorem 1.2 b of the record): rewriting Σ c_λ E_λ as N·log(1 + E₊) in the species product reduces the mark at K to a Stirling–Möbius sum over the orbits of K, which is [K transitive]. Minimality came from the orbit count alone (only N-cycles generate transitive cyclic subgroups), with no need for the full Dress congruences. Newton's identity N·E_N = Σ P_k E_{N−k} then has a one-line mark proof (sum of orbit sizes), so the symmetric-function embedding via unique factorisation, which I had planned to use, was not needed.

For the parametrisation I first wanted to substitute virtual λ into G generally; that needs virtual substitution, which no record proves. Primitivity removes the problem: for primitive G, G∘(λ⁺ − λ⁻) := G∘λ⁺ − G∘λ⁻ is well defined and additive (Lemma 3.1), which is all the b-law argument uses. The leading term of G_k∘λ_b is |b|·G_k, not b^k·G_k as I first wrote in my notes: primitivity makes G_k(mX) = m·G_k.

While writing the frozen W4 prediction I corrected it before any run: the index of the parametrisation equals Π |b|^{t(k)} only if every truncation is onto, otherwise it divides it (log entry above amended before running; nothing had been computed).

Witness run, NMAX = 5: 219 checks, 0 failures, 4.9 s (witness-output.txt). W4 indices: 1 at b = ±1 (degree 5), 512 = 2⁹ at b = ±2 and 19 683 = 3⁹ at b = 3 (degree 4), exactly the predictions. M1, M2, M3 detected.

Rank of zero-cycle-index solutions (0, 0, 1, 5, 9 in cut-law-logarithm (5)) is explained for every N and b by T_k = ℤP_k ⊕ ker α_k (Corollary 4.4); not separately recomputed here.

**Verdict against the frozen rule.** Question part 1 (P_N primitive, α_N(T_N) = ℤ): yes, proved for all N. Part 2: ranks for all N and b, proved; onto truncations at b = ±1, proved for all N; for |b| ≥ 2 reduced to the existence of a virtual solution with degree-1 part X, open, consistent with all computations.
