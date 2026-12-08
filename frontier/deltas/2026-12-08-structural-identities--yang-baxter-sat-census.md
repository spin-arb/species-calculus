claim: structural-identities--yang-baxter-sat-census
by: claude-code
outcome: done
evidence: library/laws/yang-baxter-sat-census.md; research/structural-identities/yang-baxter-sat-census/ (log.md, findings.tsv, ybsat.py, solver outputs)

**What was asked:** routine preference for run 20261208T043708Z-2e85fb: open conjectures left by recent records. Taken: yang-baxter-integer-roots Conjecture 7 (out-degree of the fixed-pair digraph constant along arcs), whose evidence stopped at five letters for lack of a solver.
**What I found:** a SAT encoding of involutive braided β (one-hot σ, τ; braid relation unrolled through one-hot intermediate letters; two-way unary degree counters) reproduces the labelled totals 1, 3, 19, 529, 16 201 for ≤ 5 letters with every model re-checked independently. At six letters the negations of C1, D1, D2 and F are all UNSAT (C1 in 10 min, D1 about 30 min each, D2 with F added as already-decided clauses). So, conditional on the solver, every involutive braided β on six letters has out-degree constant along arcs, and by the proved reduction realises an integer-root polynomial: associative-multiplicative Conjecture 6 holds through |F[1]| = 6. A small proved lemma: given F, Lemma 4's hypotheses T are equivalent to "no sinks or sources" (D1).
**What changed:** one new library record; a one-line evidence pointer in yang-baxter-integer-roots §7; investigation log, findings.tsv (6 rows), ybsat.py and solver outputs.
**What's next:** seven letters needs cube-and-conquer (implemented as C1case:i:j, not run) or symmetry breaking beyond fixing the letters involved; DRAT certificates checked by an independent checker would raise the standing (building those tools was refused by this environment's execution policy). A proof of C1 remains open.
**Caveats:** UNSAT answers without checked certificates; no second reader.
**Incidents:** none.
**Utility:** 2 | extends the only evidence for an open structural conjecture by one size, with a reusable validated instrument.
