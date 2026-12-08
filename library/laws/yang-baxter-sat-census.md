# Involutive Yang–Baxter solutions on six letters: a SAT decision of the out-degree conjecture

- **id:** `yang-baxter-sat-census`
- **kind:** law (computational extension of [yang-baxter-integer-roots](yang-baxter-integer-roots.md) Conjecture 7 and of its unproved observations to |A| = 6, by a validated SAT encoding; with Theorem 5 there, the integer-root conjecture through six letters)
- **notation:** as in [yang-baxter-integer-roots](yang-baxter-integer-roots.md): β(x, y) = (σ_x(y), τ_y(x)) involutive and braided on A × A, a = |A|, possibly degenerate; D_β the fixed-pair digraph (x → y iff β(x, y) = (x, y)), d⁺, d⁻ its degrees. The statements are named as in that record's §6: **C1** d⁺ constant along every arc; **D1** d⁺(x) ≥ 1 and d⁻(x) ≥ 1 at every vertex; **D2** d⁺(x) = d⁻(x); **F** σ_x(z) = x ⇔ x → z ⇔ τ_z(x) = z; and **T** (the hypotheses of its Lemma 4) x ∈ τ_x(A) and x ∈ σ_x(A) for every x.
- **standing:** computational evidence, exhaustive within its bound, resting on SAT solvers' UNSAT answers without checked proof certificates (§3); two solvers agree. Nothing here is proved for general a. The encoding is validated by full enumeration for a ≤ 5 (§2). No second reader.
- **statement:** (1) For every involutive braided β with |A| ≤ 6, C1, D1, D2, F and T hold. (2) Hence, by [yang-baxter-integer-roots](yang-baxter-integer-roots.md) Theorem 5 (proved), every such β realises P = Π_c (x − c)^{N_c/c} with integer roots, c | N_c and no sinks; so [associative-multiplicative-species](associative-multiplicative-species.md) Conjecture 6 holds for |F[1]| ≤ 6. (3) The encoding reproduces the labelled totals 1, 3, 19, 529, 16 201 for a ≤ 5 that two independent backtracking censuses found.
- **hypotheses:** finite A; β involutive and braided in braid form; no non-degeneracy. The SAT verdicts are only as good as the encoding (validated in §2) and the solvers (CaDiCaL and Glucose 4 agree on every negation at a = 5 and a = 6 except ¬D1 in at a = 6, which only CaDiCaL ran; §3).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) states none of this; it enters only through the dependencies' operations, not re-read. `bll-1998`: no freely available copy; *unknown*. Instruments, not sources: python-sat 1.9.dev26 with CaDiCaL 1.9.5 (`cadical195`) and Glucose 4 (`glucose4`).
- **dependencies:** [yang-baxter-integer-roots](yang-baxter-integer-roots.md) (the statements, Theorem 5 and the census it extends); [associative-multiplicative-species](associative-multiplicative-species.md) (Conjecture 6). Attempts, frozen rules and outputs: [log.md](../../research/structural-identities/yang-baxter-sat-census/log.md); encoder: [ybsat.py](../../research/structural-identities/yang-baxter-sat-census/ybsat.py); findings: [findings.tsv](../../research/structural-identities/yang-baxter-sat-census/findings.tsv).

## 1. The encoding

*Construction (checked in §2).* For each x, y ∈ A there are one-hot variables for the values σ_x(y) and τ_y(x), so a model is exactly a map β : A × A → A × A.
- **Involution.** For every x, y, u, v: if β(x, y) = (u, v) then β(u, v) = (x, y), as 2a⁴ clauses.
- **Braid.** For every triple (x, y, z) both sides, (β × 1)(1 × β)(β × 1) and (1 × β)(β × 1)(1 × β), are unrolled. Each application of β to a pair of letters that are not both constants introduces two fresh one-hot letters and the clauses "if the inputs are (i, j) and σ_i(j) = k then the first output is k" (likewise for τ). The three final letters of the two sides are equated.
- **Degrees.** An arc literal is the conjunction σ_x(y) = x ∧ τ_y(x) = y. A degree is a unary counter (a sequential sum with both implications, so its k-th output is true exactly when at least k arcs are present).
- **Negations, with relabelling symmetry only.** Relabelling A by a permutation carries solutions to solutions, arcs to arcs and degrees to degrees, so each negation may fix the letters involved:
  - ¬C1: 0 → 1 is an arc and d⁺(0) ≠ d⁺(1) (a loop cannot violate C1);
  - ¬D1: vertex 0 has no out-arc; separately, no in-arc;
  - ¬D2: d⁺(0) ≠ d⁻(0);
  - ¬F: σ_0(z) = 0 but τ_z(0) ≠ z, or τ_z(0) = z but σ_0(z) ≠ 0, for some z ∈ {0, 1} (a violation at z ≠ 0 can be relabelled to z = 1);
  - ¬T: no z with τ_0(z) = 0; separately, no z with σ_0(z) = 0.

At a = 6 the instances have about 16 000 variables and 272 000 clauses.

## 2. Validation

*Computational evidence.*
- **Totals.** Enumerating every model with blocking clauses on the σ, τ variables gives 1, 3, 19, 529 and 16 201 labelled solutions for a = 1, …, 5 (a = 5 in 119 s). These are the totals of the census in [yang-baxter-integer-roots](yang-baxter-integer-roots.md) §6 and of the independently written census of its dependency. Every enumerated model was decoded and re-checked in plain Python for β² = 1 and the braid relation on all a³ triples, with no failure.
- **The negations at a ≤ 5.** Every negation of §1 is UNSAT at a = 5 (and C1 at a = 4), agreeing with the exhaustive census there.
- **Controls.** With the braid clauses dropped, ¬C1 at a = 4 is SAT, and the decoded model is an involution that fails the braid check and C1, D1, D2, F and T. Two satisfiable controls with braiding (an a = 4 solution without the arc 0 → 1, and one with an arc 0 → 1 and d⁺(0) = 2) are SAT and their decoded models pass the independent check. So the negation and degree machinery can return SAT and its models are genuine.

## 3. Six letters

*Computational evidence (solver UNSAT, no proof certificate).*

| statement | negation at a = 6 | time (CaDiCaL 1.9.5, one core) |
|---|---|---|
| C1 | UNSAT | 590 s |
| F (σ half) | UNSAT | 123 s |
| F (τ half) | UNSAT | 179 s |
| D1 (no out-arc at a vertex) | UNSAT | 1 910 s |
| D1 (no in-arc at a vertex) | UNSAT | 1 819 s |
| D2 | UNSAT, with F added as clauses | 729 s |

The D2 run, and a repeat of the D1 out-arc run (UNSAT, 161 s), add F as clauses (σ_x(z) = x ⇔ τ_z(x) = z for all x, z). This removes no solution at a = 6, because the F rows decide that every solution there satisfies F; it only shortens the search. A plain D2 run was stopped unfinished after about 34 minutes once the F-assisted run had finished. T is not run separately at a = 6: it follows from D1 and F by the lemma below.

At a = 5, Glucose 4 returns UNSAT on every negation as CaDiCaL does (cross-check in [cross5-glucose.txt](../../research/structural-identities/yang-baxter-sat-census/cross5-glucose.txt)). At a = 6, Glucose 4 also returns UNSAT on ¬C1 (464 s), on both halves of ¬F (93 s, 170 s), and, with F added, on ¬D2 (726 s) and ¬D1 out (284 s) (outputs g6-*.txt, g6F-*.txt). Agreement of two independently implemented solvers on the same CNF guards against a solver bug, not against an encoding error; §2 guards against the latter.

**Lemma (T from D1, given F).** *Independently proved.* Suppose β satisfies F. Then x ∈ σ_x(A) iff d⁺(x) ≥ 1, and x ∈ τ_x(A) iff d⁻(x) ≥ 1.
- x ∈ σ_x(A) means σ_x(z) = x for some z, which by F means x → z for some z.
- x ∈ τ_x(A) means τ_x(z) = x for some z. F applied to the pair (z, x) reads σ_z(x) = z ⇔ z → x ⇔ τ_x(z) = x, so this means z → x for some z. ∎

So wherever F holds, T and D1 are the same statement, and the D1 verdict below covers T.

So, conditional on the solver, every involutive braided β on six letters satisfies C1, D1, D2, F and T, and by Theorem 5 of [yang-baxter-integer-roots](yang-baxter-integer-roots.md) realises an integer-root P.

**Why not seven letters.** C1 took 7 s at a = 5 and 590 s at a = 6, a factor of about 85. The same factor at a = 7 predicts many hours, beyond this investigation's budget. A cube-and-conquer split over the pair (d⁺(0), d⁺(1)) is implemented (`C1case:i:j`) but was not run at a = 7. A DRAT proof certificate checked by an independent proof checker would raise the standing of §3 from "solver says UNSAT" to a checked refutation; building those tools was not done here.

## 4. Open

- Conjecture 7 of [yang-baxter-integer-roots](yang-baxter-integer-roots.md) for all finite A, and a proof of D1, D2, F or T in general. The six-letter results give the conjecture's evidence one more size but no mechanism.
- Checked certificates for §3; the labelled count and isomorphism-class count of solutions at a = 6 (*unknown*; enumeration by blocking clauses was not attempted there).
