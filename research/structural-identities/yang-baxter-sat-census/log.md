# structural-identities--yang-baxter-sat-census: investigation log (append-only)

## 2026-12-08 04:40Z: question, scope, frozen rules

**Question.** [yang-baxter-integer-roots](../../../library/laws/yang-baxter-integer-roots.md) (merged #107, master cfc1a23) leaves Conjecture 7 open: for every finite involutive braided β, the out-degree of the fixed-pair digraph D_β is constant along its arcs (statement C1). Its evidence is an exhaustive backtracking census for |A| ≤ 5; |A| = 6 was estimated at ≥ 10¹¹ nodes and no SAT/CP solver was available. Decide C1 at |A| = 6, and at larger sizes within budget, with a SAT encoding of the braid relation plus the negation of the local statement. Treat the unproved observations D1 (no sinks or sources), D2 (d⁺ = d⁻), F (σ_x(z) = x ⇔ x → z ⇔ τ_z(x) = z) and T (x ∈ τ_x(A), x ∈ σ_x(A), the hypotheses of Lemma 4) the same way.

**How chosen.** Routine preference for run 20261208T043708Z-2e85fb: open conjectures left by recent records (graph-equation Conjecture 7 for n ≥ 5, or the Yang–Baxter out-degree conjecture). The Yang–Baxter one was blocked only on a missing instrument; a SAT solver (python-sat, CaDiCaL 1.9.5) installs here. Brief at cfc1a23: no holds, no recovery item.

**Sources.** No bll-2013 text read. Statement internal to the dependency record. The SAT solver is an instrument, not a source.

**Accuracy rule (frozen).** A size is "decided" for a statement only if (a) the encoding is validated by reproducing the dependency's labelled totals 1, 3, 19, 529, 16 201 for |A| ≤ 5 by full enumeration with blocking clauses, each enumerated model independently decoded and checked for involution and braid relation in plain Python; (b) the negated statement, with only relabelling-justified symmetry breaking, is reported UNSAT by the solver; and (c) a mutation (the negation of a statement known to fail, or a dropped braid component) is reported SAT and its model decoded and checked. A SAT answer to a negated statement is a counterexample only after independent decoding and checking. UNSAT from a solver without a checked proof certificate is recorded as computational evidence of that standing, not as proof.

**Budget.** About 1 h 45 min (to about 06:35Z); sizes beyond 6 only if 6 is decided within budget. One PR.

## 2026-12-08 04:40–05:00Z: encoding, validation, six letters

**Encoder.** ybsat.py written independently of the dependency's census.c and witness.py (σ/τ one-hot, involution clauses, braid unrolled with one-hot intermediate letters, two-way unary degree counters, relabelling-only negations).

**Validation (rule (a)).** Enumeration with blocking clauses: 1, 3, 19, 529, 16 201 labelled solutions for a = 1..5 (a = 5 in 119 s; count5.txt); every model decoded and re-checked in plain Python, 0 failures. Matches the dependency's totals.

**Controls (rule (c)).** ¬C1 with braid clauses dropped at a = 4: SAT; decoded model is involutive, not braided, and fails every statement. MUT-noarc01 and MUT-d2 at a = 4: SAT with genuine braided models.

**a = 5.** Every negation (C1, D1out, D1in, D2, Fsig, Ftau, Ttau, Tsig) UNSAT with CaDiCaL and with Glucose 4 (cross5-glucose.txt).

**Instrument refused.** An attempt to build CaDiCaL's command-line binary and drat-trim from upstream sources, to obtain checked DRAT certificates, was refused by this session's execution policy; not pursued. UNSAT answers therefore stand as solver evidence (rule as frozen).

**a = 6 (CaDiCaL).** ¬C1 UNSAT in 590 s; ¬Fsig UNSAT 123 s; ¬Ftau UNSAT 179 s. Remaining negations running.

## 2026-12-08 05:00–05:25Z: six letters decided

- ¬D1 (in) UNSAT 1 819 s; ¬D1 (out) UNSAT 1 910 s (plain encoding).
- assume=F option added: F as clauses (σ_x(z) = x ⇔ τ_z(x) = z). Sound at a = 6 only because ¬Fsig and ¬Ftau are UNSAT there. Checked at a = 5 (¬D2 UNSAT, 11.6 s) and with the satisfiable control MUT-d2 at a = 4 (SAT, genuine model). ¬D2 with F: UNSAT 729 s; ¬D1 (out) with F: UNSAT 161 s (agrees with the plain run).
- Stopped unfinished, to free cores once superseded: plain ¬D2 (≈34 min), ¬Ttau (≈19 min), ¬D1 (in) with F (≈2 min). No verdict is drawn from them.
- Proved: given F, x ∈ σ_x(A) ⇔ d⁺(x) ≥ 1 and x ∈ τ_x(A) ⇔ d⁻(x) ≥ 1, so T ⇔ D1; T at a = 6 follows from D1 and F.

**Verdict (frozen).** At a = 6: C1, D1, D2, F, T hold for every involutive braided β, with standing "solver UNSAT, no checked certificate"; integer roots through a = 6 via the dependency's Theorem 5. a = 7 not attempted (C1 time factor ≈ 85 from a = 5 to 6). Glucose 4 cross-checks at a = 6 started 05:25Z; recorded below if they finish within budget.

## 2026-12-08 05:25–05:42Z: second solver at six letters

Glucose 4 on the same CNFs: ¬C1 UNSAT 464 s; ¬Fsig UNSAT 93 s; ¬Ftau UNSAT 170 s; ¬D2 with F UNSAT 726 s; ¬D1 out with F UNSAT 284 s. ¬D1 in not repeated with Glucose. All agree with CaDiCaL. Controls re-run and kept in controls.txt.
