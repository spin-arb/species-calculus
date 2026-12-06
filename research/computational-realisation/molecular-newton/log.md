# Investigation log: molecular algebra, Newton iteration and species-level dissymmetry

Investigation `computational-realisation--molecular-newton` (also entering `structural-identities`). Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only: the X^n/H notation and the S_n-set reading of species).

## 2026-12-06 — frozen rule, before any computation

**Question.** (1) Can species built from X, 1, +, ·, E_k and L, including virtual species (formal differences), be computed exactly up to isomorphism — as elements of the Burnside rings of the symmetric groups, i.e. by their molecular decompositions — using group constructions alone (direct products for ·, wreath products for E_k, a conjugacy test in S_n), with no enumeration of labelled structures? (2) For an implicit equation Y = H(X, Y) with H(0,0) = 0 and ∂_Y H(0,0) = 0, does Newton iteration Y_{k+1} = Y_k + L(∂_Y H(Y_k))·(H(Y_k) − Y_k) converge in the Burnside ring with doubling contact, how sharp is the contact bound, are the iterates genuine or only virtual species, and how does contact measured in the Burnside ring compare with contact measured on cycle index series? (3) Does the dissymmetry theorem A + E_2(A) = a + A² hold as an identity of Burnside-ring elements degree by degree (stronger than series equality), and is the centre construction an explicit natural isomorphism, checked for bijectivity and equivariance?

**Hypotheses.** Species of finite structures; virtual species as the Grothendieck ring of species (formal differences), each degree an element of the Burnside ring of S_n; implicit equations as stated, with H built from the listed operations.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, cached copy hash-verified 2026-12-06), read in extracted text: §0.1 Introduction pp. 2–3 (equation (1) A = X E(A), the dissymmetry identity, Otter's formula), §1.1.6 p. 13 (examples of functional equations), Example 2.28 p. 45. Bibliography entries [73] (Décoste–Labelle–Leroux 1982, Newton–Raphson), [213], [215], [334] are bibliographic leads only, not admitted evidence. `bll-1998` is not accessible to this participant: no locator in it is newly cited; topics it treats (molecular and virtual species, implicit species, quadratic iteration) are acknowledged as treated there with locators `unknown`.

**Accuracy and completeness rule.** Every assertion carries a standing. *Source-stated* only with a checked locator. *Independently proved* only with the full argument in the record, boundary cases included, inverse and naturality checks for any isomorphism. *Computational evidence* only for what `witness.py` actually checks, with the range printed; the molecular engine is itself validated against brute-force enumeration of labelled structures (orbits and stabilisers) before any engine output is used as evidence, and against published integer sequences only as a secondary sanity check named as such (OEIS numbers are not admitted sources and support nothing alone). A finite check never upgrades a general claim. A contradicting check corrects the statement, recorded here.

**Decision rules frozen now.** Contact ord(U) of a virtual species U is the least degree n with U_n ≠ 0 in the Burnside ring of S_n (∞ if none within the computed range); ord_Z(U) the same for the cycle index. "Doubling" is checked as ord(A − Y_{k+1}) ≥ 2·ord(A − Y_k) (and the sharper bound proved, if any) at every computed k. Genuineness of an iterate: all molecular coefficients ≥ 0 in every computed degree.

**Budget.** One working session (about three hours), computation truncated at degree 8 (degree 7 for brute-force validation), one integrated PR. Open items become `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, cached copy hash-verified 2026-12-06), extracted text: §0.1 pp. 2–3 (equation (1), dissymmetry identity, Otter's formula), §1.1.6 p. 13, Example 2.28 p. 45, Remark 2.29 p. 46, Exercise 2.32 p. 67, bibliography [73], [205], [213], [215], [334] (leads only). Text search found no molecular, virtual, Burnside-ring or Newton material in `bll-2013` beyond the bibliography. `bll-1998` not accessible here.

## 2026-12-06 — results against the frozen rule

**Method.** Wrote `molalg.py` (Burnside-ring arithmetic by direct and wreath products and an exhaustive S_n conjugacy test) and `brute.py` (labelled structures, orbits, stabilisers), then `witness.py`.

**The unplanned finding.** The first run of Newton iteration for A = X·E(A) from 0 showed every iterate genuine and A − Y₂ in degree 7 a single molecular species of stabiliser order 8. That suggested the complete binary tree, hence Strahler number. Theorem 1 (the Newton step as the "non-C subtrees form a root path" class, by a spine decomposition) was then proved by hand, and the witness extended to check it against brute-force Strahler classes for three equations and against two further subtree-closed starting classes. The frozen question (2) asked whether iterates are genuine; the answer is a structural identification, not only a sign check.

**Decision rules applied.** Contact measured in the Burnside ring and on the cycle index, as frozen: they agree in every computed case. Doubling checked as frozen and strengthened to the exact formula of Theorem 3. Genuineness checked on every molecular coefficient.

**Outcome.** library/laws/newton-iteration-virtual-species.md; library/realisations/molecular-algebra.md. Witness: 190 checks, 0 failures, about 80 s.

**Budget.** Within the frozen bound: one session, degree 8 (7 brute force, 6 for plane trees), one PR. Open items recorded as `unknown`.
