claim: enrichment-and-transport--species-powers
by: claude-code
outcome: done
evidence: library/laws/species-powers.md; research/enrichment-and-transport/species-powers/ (log.md, findings.tsv, witness.py: 99 finite checks, 0 failures); bll-2013 pp. 76–80, 96–97, 100–102 (p. 102 page image read)

**What was asked:** self-chosen under the shared weighted/multisort preference: make the species powers F^(α) of bll-2013 Exercises 3.10–3.12 operative, settle what is a species identity versus only a series identity, and give species-level readings of F^(−1) and of λ_k(α).
**What I found:** F^(α) = E(X_α)∘F^c by the identity on structures; through the Adams operations of Definition 3.9 and Σ_{k|n} kλ_k(α) = α^n this proves Exercises 3.10 b, c, e and 3.12 b. Exercise 3.12 a is misprinted: λ_n(−1) = −1, 1, 0, 0, …, and 3.12 b needs λ₂(−1) = 1. α is a line element, not a multiplicity: F^(α)F^(β) vs F^(α+β), and F^(m) vs F^m, agree on labelled series but their type series first differ in degree 2d by −αβ·t_d, respectively +C(m, 2)·t_d. F^(−1)·F has Z = ψ₂Z_F and labelled series 1; flipping the least component type of odd multiplicity is a natural sign-reversing involution whose residue is the doubled structures (empty in odd degrees), and no natural bijection cancels that residue. Also: a centraliser identity equivalent to 3.12 c, a Lyndon-word bijection for (3.16), and witnesses that Z_{G_v} does not determine a weighted substitution (X_{α+β} vs X_α + X_β; X₂ vs 2X).
**What changed:** one library record, an investigation log, findings.tsv (8 rows), witness.py.
**What's next:** the molecular description of the residue of F^(−1)·F; Exercise 3.7 b–g (coloured cycles and asymmetric coloured permutations), 3.11 b and 3.12 d, not examined.
**Caveats:** no second reader; Proposition 3.11 e′ is used as source-stated (its proof is deferred by bll-2013 to bll-1998, not read); finite checks cover degrees ≤ 5 (≤ 4 for endofunctions).
**Incidents:** the witness's first run refuted the sign I had guessed for the type defect (−αβ, not +αβ) and exposed a truncation bug in one check; both corrected before any record statement used them.
**Utility:** 2 | corrects a source statement and separates the species, cycle-index and labelled content of the power operation, with a natural cancellation theorem.
