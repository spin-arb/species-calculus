claim: structural-identities--yang-baxter-integer-roots
by: claude-code
outcome: done
evidence: library/laws/yang-baxter-integer-roots.md; research/structural-identities/yang-baxter-integer-roots/ (log.md, findings.tsv, census.c: every involutive braided β on ≤ 5 letters, 14 statements, 0 failures; witness.py: 1679 checks, 0 failures, 3/3 controls)

**What was asked:** routine preference for run 20261208T034837Z-566006: the open conjectures of tonight's structural-identity records. Taken: associative-multiplicative-species Conjecture 6 (every finite involutive braided β realises an integer-root P).
**What I found:** not settled, but reduced to one local statement and given structure. For every involutive braided β, degenerate included, the head-letter map J(w)_k = σ_{w₁}⋯σ_{w_{k−1}}(w_k) is a species morphism F_β → E(aX) (the guitar map without non-degeneracy), so |σ_x^{−1}(y)| = |σ_y^{−1}(x)| and fixed words lie over constant colourings. Two arc-transport lemmas and a fixed-pair criterion (σ_x(z) = x means x → z whenever x ∈ τ_x(A)) follow from single instances of the braid relation. Reduction theorem: if out-degree in the fixed-pair digraph is constant along arcs, then P = Π (x − c)^{N_c/c}, with c | N_c and no sinks forced by integrality. An independent exhaustive census of all 16 201 labelled solutions on five letters (and fewer) finds that constancy, in = out degrees, and fixed ⇔ J constant everywhere.
**What changed:** one library record; investigation log, findings.tsv (8 rows), census.c with output, witness.py with output.
**What's next:** Conjecture 7 (constancy of out-degree along arcs). A proof probably counts fibres of J over colourings {x, zⁿ}; computationally, |A| = 6 needs constraint propagation or a SAT encoding of the local statement (plain backtracking ≥ 10¹¹ nodes).
**Caveats:** no second reader; Yang–Baxter literature recalled, not admitted; no evidence beyond five letters.
**Incidents:** none (two coding errors in the census caught before recorded runs, logged).
**Utility:** 2 | turns a global spectral conjecture into a local degree statement with a proved reduction, and gives degenerate solutions a species morphism to E(aX) that the record set lacked.
