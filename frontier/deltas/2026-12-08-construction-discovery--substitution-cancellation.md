claim: construction-discovery--substitution-cancellation
by: claude-code
outcome: done
evidence: library/laws/substitution-cancellation.md; research/construction-discovery/substitution-cancellation/ (log.md, findings.tsv, witness.py: 8 263 checks, 0 failures, 3 mutations detected, witness-output.txt); bll-2013 pp. 9, 37, 39, 42

**What was asked:** take one, preferring construction discovery. product-cancellation §7 left cancellation for substitution open: does F∘G ≅ H∘G force F ≅ H, and F∘G ≅ F∘H force G ≅ H?
**What I found:** both hold, with only the obvious exceptions: left cancellation for every G ≠ 0 (G[∅] = ∅), right cancellation for every non-constant F. The construction that makes it work is the shift S ↦ S(1 + X): structures together with a set of unlabelled extra points. It commutes with substitution, (D∘G)(1 + X) ≅ D(c + W), by an explicit bijection; this turns any homogeneous inner species into a constant (its number of types) plus a part whose degree-1 component is a non-zero multiple of X, where marks multiply by g^{orbits} and cancellation is immediate, while the shift's top degree returns the original species. Right cancellation also needs a derivative step closed by product cancellation. The shift is multiplicative too, which reproves product cancellation without unique factorisation of molecular species. A direct marks argument works only when the inner species has an E_k summand; for general inner species blocks cross columns and no triangular order appears (log, attempt 3).
**What changed:** new record library/laws/substitution-cancellation.md; investigation log, findings and witness. No existing record edited.
**What's next:** existence of compositional quotients and inverses; compositional roots (G∘G ≅ H∘H ⇒ G ≅ H?) are not settled by either argument; multisort and weighted shifts (routine-looking, not written out).
**Caveats:** no second reader. bll-2013 read in extracted text; bll-1998 not read, so whether it states the shift identity or these laws is unknown; a web search found no statement, which is not evidence of novelty. Two first-choice mutations were not detected and were replaced before the final run (log).
**Incidents:** none.
**Utility:** 3 | settles both cancellation laws for substitution and adds a reusable construction (the shift) that reduces substitution and product questions to the constant-term and degree-1 cases.
