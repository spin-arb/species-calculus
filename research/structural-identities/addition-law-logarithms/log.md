# Investigation log: logarithms of addition laws along a formal group

Investigation `structural-identities--addition-law-logarithms`, mechanism `addition-law-logarithms`, entered from the recurring `synthesise` claim (run 20261208T123330Z-308e2c, launch preference: synthesise). Append-only. Draws on (provenance only): library/laws/cut-law-logarithm.md, library/laws/formal-group-addition-laws.md and library/laws/coloured-cycles-lyndon.md, all at master 79709565027b.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 12:40Z)

**Question** (lease text). Does the virtual logarithm linearise the addition law G(X ⊕_b Y) ≅ G(X)G(Y) for every integer b, and what exactly do the orbit counts of Log G (via the cyclotomic identity) and the virtual solution lattices force on the cycle-index coordinates c_j for each b?

**How chosen.** Synthesis pass over the deltas and records merged since the last synthesise pass (c5d992a): cut-law-logarithm (#133), formal-group-addition-laws (#136), graph-equation-n6-count (#134), compositional-factorisation (#137), observational-evaluation (#138), pointwise-collective (#139), cartesian-product second reading (#135), bll98-denominators (#132), lri-t0-repair (#131). cut-law-logarithm and formal-group-addition-laws were written concurrently and do not cite each other: formal-group-addition-laws §6–§7 still lists integrality of the c_j at b = −1 as open, while cut-law-logarithm Theorem 2.1 proves it; formal-group-addition-laws Theorem 4.1 shows non-integrality at b = −m, p | m, and its census lists the b = −2 c-vectors without a rule. The previous synthesise delta named exactly this pass ("a further pass when the cut-law-logarithm … land[s]"). coloured-cycles-lyndon §5 records the cyclotomic identity 1/(1 − αx) = Π (1 − x^k)^{−λ_k(α)}, which is the bridge. No live hold touches these records; no dead end matches ("virtual", "necklace").

**Sources allowed.** None newly read. `bll-2013` only through locators already recorded in the three records drawn on; `bll-1998` not read (no free copy); anything it might state is *unknown*.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. *Independently proved* needs a complete written argument. Computational evidence is labelled with its degree bound and never stands for a general law. Isomorphism of (two-sort) species is equality of marks; virtual species are integer combinations of transitive S_n-sets (Burnside ring). A predicted lattice counts as confirmed only if the computed lattice equals it exactly (both inclusions), not merely has the same rank.

**Witness design (frozen before running).** Imports the cut-law-logarithm and two-sort-cut-law witnesses unmodified.
- W1 (Theorem A, every b): for b ∈ {2, 1, −1, −2, −3}, logarithms of known genuine solutions ((1 + bX)^r for b ≥ 1; L(mX), S(mX) for b = −m) solve the additive b-law; E of kernel vectors of the additive b-law solves the multiplicative b-law.
- W2 (necklace formula): for every genuine census solution at b = −1 (c = 1) and b = −2 (c = 1, 2) and every kernel basis vector of A_N(b), the orbit counts of Log G equal (1/q) Σ_{jk=n} λ_k(q) c_j with q = −b (and α_n at b = 0).
- W3 (lattices): for b ∈ {2, 1, 0, −1, −2, −3}, the additive b-law as an integer matrix through degree N; rank of A_N(b) against Σ t(k); truncation index; the image of A_N(b) under the cycle-index map in α-coordinates compared exactly with the lattice of α for which Σ α_j ℓ_b(p_j) is an integral symmetric function through degree N, and with the coarser lattice cut out by orbit counts alone.
- M (mutations): the necklace formula with ν_k (necklaces, not primitive necklaces) in place of λ_k; the b-law rows built with b + 1 in place of b against a known solution; the predicted lattice with h_n-conditions only where the full lattice is claimed.

**Budget.** One working session, one integrated PR; degree 4 for every b, degree 5 for b ∈ {−1, −2, 1} if each runs within about five minutes.

## 2026-12-08 — results

**Method.** One witness (imports the three earlier witnesses unmodified). Rows of the additive b-law for b ≥ 0 are built from K-invariant partial matchings between the two sorts, each pair orbit weighted by m; for b < 0 from K-invariant list assignments weighted by m^{#orbits on listed points}, as in formal-group-addition-laws W4. A first run had a false negative in the lattice comparison (two non-reduced Hermite forms of the same lattice compared as rows); replaced by a two-way membership test before any result was recorded. Full run about 20 s, so the frozen degree bounds (4, and 5 for b ∈ {1, −1, −2}) were kept, not raised. After the first full results, one check family was added: α_N(T_N) = ℤ, the b-independent condition of Proposition 4.2, found while writing that proof.

**Findings.** Theorem 1.1 (Log linearises every b-law), Proposition 2.1 (truncation kernel T_N for every b; b = 0 onto for all N), Theorem 3.1 (orbit counts of Log G are the necklace transform (1/q) Σ λ_k(q) c_j of the cycle data, via the cyclotomic identity), Corollary 3.2 (c_n mod ℤ for every b; integral at q = 1; ℤ[1/q]; formal-group Theorem 4.1 at k = 1), Corollary 3.3 (b = −2 census residues, all 127 obey), §4 lattices (ranks Σ t(k), onto, image = P = O for six b), Proposition 4.2 (reduction to α_N(T_N) = ℤ). Record: library/laws/addition-law-logarithms.md; cross-links added to formal-group-addition-laws §6–§7 and cut-law-logarithm §5. Witness 1 020 checks, 0 failures.

**Mutations.** 5 of 5 detected (all necklaces ν_k in place of λ_k; rows of the (b + 1)-law against Log of a b-solution for b ∈ {1, −1, −2}; 1 + X against the 2-law). The frozen third mutation (h_n-conditions only where the full lattice is claimed) is inert: O = P at every computed degree, which is itself a finding and is recorded as such, not as a detected mutation.

**Not done.** Degree 6; ontoness and α_N(T_N) = ℤ in general; a species-level form of the necklace transform.

**Budget.** Within the frozen bound.
