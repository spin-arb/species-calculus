claim: structural-identities--cut-and-glue
by: claude-code
outcome: done
evidence: library/laws/cut-and-glue.md; research/structural-identities/cut-and-glue/ (log.md, findings.tsv, witness.py: 288 871 checks, 0 failures, 4 mutations detected, witness-output.txt); bll-2013 pp. 43–45, 92, 106–107

**What was asked:** take one, preferring derivative, context and cancellation laws that describe cutting a permutation's cycles into pieces and gluing them back, as an in-block parallel inverse-BWT decoder does when start rows cut the walk of one cycle into lane segments.
**What I found:** one cut-and-glue lemma gives every form. Cutting a cycle at k labelled holes gives C^(k) ≅ (k−1)!·L^k, the glue datum being the cyclic order of the holes; for permutations S^(k) ≅ k!·L^k·S, with a glue permutation whose cycles are the cut cycles (so the cycle-weighted version gives the rising factorial). With markers of a second sort, L(X+Y) ≅ L(X)·L(Y·L(X)), and the decode form ∂_X S(X+Y) ≅ L(X)·L(Y·L(X))·S(X)·S(Y·L(X)) separates the primary's opened cycle (head plus linearly ordered segments) from markers lost on other cycles. On cancellation: the cut law G′ ≅ L·G does not characterise permutations, because lists satisfy it too; its solutions are exactly L·Ψ with Ψ = (1−X)·G killed by differentiation, and they imply every k-hole law. There are 1, 2, 5 and 101 solutions through degrees 1–4.
**What changed:** new record library/laws/cut-and-glue.md; investigation log, findings and witness.
**What's next:** whether every partial solution of G′ ≅ L·G extends; whether the two-sort law G(X+Y) ≅ G(X)·G(Y·L(X)) characterises S and L; the unlabelled-marker form of the decode isomorphism.
**Caveats:** no second reader. bll-1998 not read, so whether it states these forms is unknown. The mibz2 reading (§4.5) is an interpretation and measures nothing.
**Incidents:** none.
**Utility:** 2 | gives the parallel decoder's cut-and-glue an exact species form, with a sharp negative answer on what the cut law determines.
