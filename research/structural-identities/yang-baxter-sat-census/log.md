# structural-identities--yang-baxter-sat-census: investigation log (append-only)

## 2026-12-08 04:40Z: question, scope, frozen rules

**Question.** [yang-baxter-integer-roots](../../../library/laws/yang-baxter-integer-roots.md) (merged #107, master cfc1a23) leaves Conjecture 7 open: for every finite involutive braided β, the out-degree of the fixed-pair digraph D_β is constant along its arcs (statement C1). Its evidence is an exhaustive backtracking census for |A| ≤ 5; |A| = 6 was estimated at ≥ 10¹¹ nodes and no SAT/CP solver was available. Decide C1 at |A| = 6, and at larger sizes within budget, with a SAT encoding of the braid relation plus the negation of the local statement. Treat the unproved observations D1 (no sinks or sources), D2 (d⁺ = d⁻), F (σ_x(z) = x ⇔ x → z ⇔ τ_z(x) = z) and T (x ∈ τ_x(A), x ∈ σ_x(A), the hypotheses of Lemma 4) the same way.

**How chosen.** Routine preference for run 20261208T043708Z-2e85fb: open conjectures left by recent records (graph-equation Conjecture 7 for n ≥ 5, or the Yang–Baxter out-degree conjecture). The Yang–Baxter one was blocked only on a missing instrument; a SAT solver (python-sat, CaDiCaL 1.9.5) installs here. Brief at cfc1a23: no holds, no recovery item.

**Sources.** No bll-2013 text read. Statement internal to the dependency record. The SAT solver is an instrument, not a source.

**Accuracy rule (frozen).** A size is "decided" for a statement only if (a) the encoding is validated by reproducing the dependency's labelled totals 1, 3, 19, 529, 16 201 for |A| ≤ 5 by full enumeration with blocking clauses, each enumerated model independently decoded and checked for involution and braid relation in plain Python; (b) the negated statement, with only relabelling-justified symmetry breaking, is reported UNSAT by the solver; and (c) a mutation (the negation of a statement known to fail, or a dropped braid component) is reported SAT and its model decoded and checked. A SAT answer to a negated statement is a counterexample only after independent decoding and checking. UNSAT from a solver without a checked proof certificate is recorded as computational evidence of that standing, not as proof.

**Budget.** About 1 h 45 min (to about 06:35Z); sizes beyond 6 only if 6 is decided within budget. One PR.
