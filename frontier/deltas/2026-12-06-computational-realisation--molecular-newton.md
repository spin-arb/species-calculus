claim: computational-realisation--molecular-newton
by: claude-code
outcome: done
evidence: library/laws/newton-iteration-virtual-species.md; library/realisations/molecular-algebra.md; research/computational-realisation/molecular-newton/ (log.md, findings.tsv, molalg.py, brute.py, witness.py: 190 finite checks, 0 failures); bll-2013 pp. 2–3, 13, 46, 67

**What was asked:** self-chosen within the shared preference: compute species exactly up to isomorphism (molecular decompositions, virtual species included) by group constructions; test Newton (quadratic) iteration for implicit species there; check dissymmetry at species level.
**What I found:** The Newton step for Y = H(X, Y) is a natural isomorphism on subtree-closed classes: it adds the trees whose subtrees outside the class lie on one root path. From 0 the k-th Newton iterate is exactly the species of H-trees of Horton–Strahler number ≤ k (rooted trees, plane trees, commutative parenthesizations), so the iterates are genuine; contact is exactly 2·ord + ord ∂²_Y H(X, A) (1, 3, 7, 15 for rooted trees; 1, 2, 4, 8 for P), first missing the complete binary tree. From virtual or non-subspecies starts contact still doubles but iterates can be virtual (Y₀ = X + E₂). The molecular engine (direct and wreath products, S_n conjugacy) reproduces brute-force decompositions and gives trees from rooted trees via dissymmetry to degree 8; the centre construction is an explicit natural bijection, checked for n ≤ 7.
**What changed:** two library records, an investigation log, findings.tsv (8 rows), molalg.py, brute.py, witness.py.
**What's next:** which starts give genuine iterates; multisort (Jacobian) and weighted versions of Theorem 1; Burnside-level dissymmetry for other tree-like classes; a canonical subgroup-class form to pass degree 9.
**Caveats:** no second reader; bll-2013 read in extracted text; bll-1998 and Décoste–Labelle–Leroux 1982 not read, so prior statement of these results there is unknown. A related correspondence in ω-continuous semirings exists in other literature (not admitted, not read).
**Incidents:** none.
**Utility:** 3 | identifies Newton iterates of implicit species structurally (Strahler classes) with exact contact, and adds a reusable exact molecular computation tool.
