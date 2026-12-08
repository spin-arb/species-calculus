# bivariate-seq-cyc: Seq, Cyc and E restated on the grade lattice

Investigation `computational-realisation--bivariate-seq-cyc`, mechanism `bivariate-seq-cyc`. Append-only. Draws on [graded-restriction](../graded-restriction/) and [lyndon-row-inversion](../lyndon-row-inversion/) (and their library records) at 65b448f5.

## Question, plan and rule (2026-12-08, 10:25Z; rule frozen 10:52Z, after a profile, a prototype and the defect below, before any witness run)

**Question.** [lyndon-row-inversion](../../../library/realisations/lyndon-row-inversion.md) left the counts of C_odd∘A past n ≈ 160 dominated by graded.py's memoised node overhead (about n³ candidate terms) and suggested "a bivariate restatement of Seq and Cyc on the grade lattice". Can Seq and Cyc (and, as a variant by the same method, E) below an inflation be computed as whole bivariate tables, with every count and every rank unchanged, and how far does that move the reachable n?

**Plan.** Profile the counts first. Restate each node's series in (x, y) = (W-order, pieces) with a y-derivative instead of the z-derivative of the encoded order; compute tables by rows in y with Kronecker-packed big-integer products (the arithmetic lyndon-row-inversion found is the one that pays here); serve the memoised coefficient calls from the tables. Prove the identities, the slot width and that the bijection is untouched. Guard guarded recursion (reading the argument ahead of a request can meet a coefficient in progress).

**Frozen accuracy and completeness rule.** Oracle: lri.py as integrated (`biv.ON = False`), checked there and upstream against lb.py, graded.py, optypes.py and typegen.py; lb.py's cone counter (`lri.ON = False`) for G; typegen's definitional types for species not checked upstream.
- (Q1) counts: for graded-restriction's twelve species, lyndon-row-inversion's C_≥2(E₂ + X), and three species that put Seq, Cyc and E at a context deeper than a direct inflation ((L∘C)_odd∘A, (C∘(X·L))_even∘A, S_odd∘C_≥2 is already among the twelve), biv's counts equal the oracle's to n = 30 (or as far as the oracle gets in 60 s), and equal typegen's types to n = 6 for the new species.
- (Q2) every coefficient served from a table while counting to n = 24 satisfies the earlier code's one-step recurrence (polya's Seq._coef, Cyc._coef with lri's divisors, Set.e, run on the same node, context and order, reading lower orders through the memo): zero differences, and at least 10 000 entries checked in all. With the base cases this is an induction that the served values are the earlier code's.
- (Q3) same bijection: biv's unrank equals the oracle's (inflation parameter erased) at every rank for n ≤ 9 where t_n ≤ 20 000, and at 100 random ranks at n = 12, 16, 20; C_odd∘A also at 10 random ranks at n = 60; rank ∘ unrank = id on all of them.
- (Q4) the repair of lri.py's T₀ route: with the repair, lri's G equals lb.py's G on every call made during Q3's exhaustive ranks for the two new Cyc-bearing species; with the repair off, at least one such call differs or raises; on lyndon-row-inversion's five cyclic species the repair never triggers.
- (Q5) wrong rules each detected by a count differing from the oracle (n ≤ 20 over the species of Q1) or a raised assertion: slot width halved, each row cut one slot short, ρ without the factor j, φ ≡ 1, division by q instead of r, H without the factor r, H without the l ≥ 2 terms, only the first row of the argument gathered, tables built inside a recursion.
- (Q6) cost (observation, one machine): C_odd∘A counts at n = 80, 160, 240 for lri and biv, biv further; E_even∘C counts at n = 40, 120 for both, biv further; one unrank of C_odd∘A at n = 120 for both.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Sources.** No new source reading. The bivariate series are polya-sampling's Pólya operators read through graded-restriction's encoding; the log-derivative identities and Kronecker substitution are standard and proved in the record.

**Budget.** About two and a half hours of session time (hold to 14:24Z); witness under 10 minutes.

## Attempts

### Attempt 1 (10:25–10:40Z): profile and the tables

- *Profile* (lri.py, counts of C_odd∘A to n = 160, cProfile 20 s): graded.py's `_coef` wrapper, `infl_of`, `graded`, `reachable` and `_seq_terms` over 4.3 million memoised calls; arithmetic is negligible. Confirms lyndon-row-inversion's diagnosis.
- *Restatement.* At a context below an inflation the argument is the table w(q, r) (W-order sum q, r letters), read once at the candidate orders. Seq: L_r = Σ_j W_j L_{r−j}. Cyc: y∂_y C = Σ_d φ(d) ρ(x^d, y^d) with ρ = (y W_y)·L, so r c(q, r) = Σ_{d | (q, r)} φ(d) ρ(q/d, r/d). E: y∂_y E = H·E with H = Σ_l (y W_y)(x^l, y^l). Directly at an inflation W = y·A(x): one product per row and ρ = L − 1.
- *First prototype* (rows of full length, slot width from a univariate bound at y = 1): C_odd∘A counts n = 160 0.41 s, n = 240 1.07 s; E_even∘C n = 120 0.29 s; all counts equal to lri's on eight species to n = 60.
- *Recursion.* B = X·E_even(B) raised "unguarded recursion": reading the argument ahead (to the table's extent) asked for B at an order in progress. Remedy: a table is built only when no Rec evaluation is on the stack (otherwise the earlier code runs); argued in the record (no Rec on the stack means the expression graph above the request is acyclic, so the argument's evaluation cannot meet an ancestor's key).
- *Valuation shift.* Every coefficient with r letters has q ≥ r, so rows are stored from their valuation and each product is cut to the Q − r + 1 slots row r can use. n = 240 1.07 → 0.90 s, n = 320 6.8 → 3.7 s (about half of that is polya's own univariate count of A at x, which this investigation does not touch); E_even∘C n = 120 0.29 → 0.08 s.

### Attempt 1, a defect upstream (10:41–10:50Z)

- Exhaustive unrank comparison at n ≤ 8 raised "necklace count not integral" for (C∘(X·L))_even∘A at n = 7 **with biv switched off**: the defect is in lri.py (integrated in #122). lb.py's G (lri.ON = False) gives 91, 145, 161 on the first three failing words (order 60 = grade (q, r) = (7, 4) at M = 8), where lri raises.
- Diagnosis: lri.py's Lemma 1.3 route (T_c S = T₀ S − E_c S) adds T₀·ΣS only for the rows `at` that E_c has; a row of T₀ that E_c lacks (letters with more pieces, all above c) loses its term. Directly at an inflation every letter has one piece, T₀ and E_c both have the single row a = 1, and nothing is lost, which is why lri's witness (five species, all with the cyclic code directly at an inflation) did not see it. With lri's T₀ route switched off (its `OFF = {"E"}`) the same calls agree with lb.py.
- Remedy here (lri.py is outside this investigation's paths and stays unchanged): biv.py wraps the cone counter and switches the T₀ route off for codes whose context is not a direct inflation. Recorded in the record's §3 and findings.

### Attempt 1, witness and cost (10:55–11:15Z)

- *Quick run* (`--quick`, 66 checks, 0 failures, 21 s) before the full run; nothing changed between them.
- *Full run* (`witness-output.txt`): 66 checks, **1 failure**, 200 s. The failure is Q2's frozen size threshold: every coefficient served while counting to n = 24 satisfies the earlier one-step recurrence (0 differences), but there are 4074 of them, not the ≥ 10 000 the rule asked for. The threshold was set without counting how many distinct coefficients those counts serve (each is served once and then memoised). Recorded as failed; not re-run with a changed threshold.
- *Q2b* (added after the miss, a separately labelled check, `q2b.py`, `q2b-output.txt`): the identical check while counting to n = 40: 13 906 entries, 0 differences, 6 s.
- *Q4* without the repair raises at n = 7, before any G call differs; the frozen rule accepts a raise.
- *Cost* (`cost-output.txt`; the full witness ran on another core during the first lines): see the record §4. The C_odd∘A unrank is unchanged (lri's cone counter), as expected.
