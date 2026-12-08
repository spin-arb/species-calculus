# type-ranking: a bijective ranking of isomorphism types from type-series data

Investigation `computational-realisation--type-ranking`, mechanism `bll2013:thm1.13:type-ranking`. Append-only.

## Frozen before substantive work (2026-12-08, 02:35Z)

**Question.** [polya-sampling](../../../library/realisations/polya-sampling.md) §7 records as *unknown* "a ranking of types (a bijection [0, t_n) → types) for C(W) and E(W) with the same complexity"; [fixed-structures](../../../library/realisations/fixed-structures.md) and [type-generation](../../../library/realisations/type-generation.md) name the same gap (their rankings are labelled, or n!-to-one on types). Is there, for every non-Cartesian species expression of the library (1, X, E, E_k, L, C, S; +, ·, ∘ with G[∅] = ∅, ′, •, guarded recursion), an explicit pair unrank : [0, t_F(n)) → canonical terms and rank its inverse, computed from type-series data alone (no partition of n enumerated), and at what cost?

**Plan (each item needs a written proof in the record).**
1. +, ·, L, ∘, ′, •, recursion: mixed-radix codes over the recurrences of polya-sampling §2 that have exactly one choice path per type.
2. E, E_k: replace the logarithmic-derivative recurrence (several paths per type) by the product form Φ_E(w) = Π_m (1 − x^m)^{−a_m}: f(n, m) = Σ_k C(a_m + k − 1, k)·f(n − km, m − 1), one path per type (the multiplicity k of each order m), the k-multiset of [0, a_m) coded by the combinatorial number system. Same for E_k with a second index.
3. C: a necklace of order n is a primitive necklace of order n/d repeated d times, and primitive necklaces are Lyndon words (in an order on argument types by (order, rank)); words of order s are, by the Chen–Fox–Lyndon factorisation, multisets of Lyndon words, so the non-Lyndon words of order s are ranked by (2) applied to Lyndon words of smaller order. The Lyndon words are then ranked by the Garsia–Milne involution principle between the two rankings. The bijection is to be proved; the length of the involution chains is *not* known to be bounded polynomially and will be measured, not assumed.
4. ×: no ranking from type series exists, by polya-sampling §6 (cited, not re-proved).

**Sources.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), only through the records drawn on: Def. 1.8 p. 15, Thm 1.13 b p. 18, (1.13) d p. 18 (Z_E), (2.20) p. 41 (Z_C), Thm 2.15 b p. 39. `bll-1998` not accessible to this participant: whether it ranks types is `unknown`. Combinatorial number system, Chen–Fox–Lyndon factorisation, Duval's algorithm and the Garsia–Milne involution principle are standard combinatorics not located in an admitted source; each step used is proved in the record. Necklace/Lyndon ranking in lexicographic order (Kociumaka–Radoszewski–Rytter; Sawada–Williams) is related literature neither admitted nor read: the method here is different and claims no priority.

**Frozen accuracy and completeness rule.** On the 41 non-× species of type-generation's zoo (shared oracle, loaded unchanged), with polya-sampling's polya.py (loaded unchanged) as the canonical-term and structure builder:
- (R1) counts: the ranking's own totals equal polya's t_n to degree 12 (8 for the heavy species of polya's SERIES list);
- (R2) bijection: for every n up to the brute-force limits of polya's witness, unrank on [0, t_n) is injective, rank ∘ unrank = id, every output is a canonical term whose built structure lies in the definitional enumeration, and the outputs hit every brute-force S_n-orbit exactly once;
- (R3) beyond brute force: rank ∘ unrank = id and term canonicity (term = polya-canonical normal form) on all r < t_n to n = 10 where t_n ≤ 20 000, and on 200 random r at n = 30 and 60 for at least 8 species including A, C(A), S(A), S, E(C);
- (R4) at least six deliberately wrong rules, each detected by R2;
- (R5) cost (observation): maximum and mean Garsia–Milne chain length over all Lyndon words of order s, for C and C(A) and C(X+X), as far as exhaustive enumeration allows; per-rank times at n = 100, 300, 1000 for A, E(C), S(A).
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Budget.** About 3 hours of session time; witness under 5 minutes.

## Attempts

### Attempt 1 (2026-12-08): mixed-radix codes, product-form set code, Garsia–Milne for cycles

`rank.py` adds unrank/rank to polya.py's compiled nodes (loaded unchanged): mixed radix for +, ·, L, ∘, ′, •, recursion; E and E_k by the product form f(n, m, j) = Σ_k C(a_m + k − 1, k) f(n − km, m − 1, j − k) with the k-multiset coded by the combinatorial number system; C by Lyndon words (necklace = λ^d), Lyndon words ranked by the Garsia–Milne involution principle between the word code φ and the code ψ of non-Lyndon words as multisets of smaller Lyndon words (Chen–Fox–Lyndon).

- First run raised on `comb(-1, 0)` (an argument with no types of some order, M(0, 0)); fixed M(0, k) = [k = 0].
- Then every one of the 41 non-× zoo species was bijective with rank ∘ unrank = id to n = 6 (t_n ≤ 3000).
- Cost of the cyclic step, measured: C(A) fine (0.13–0.32 s per unrank at n = 60–80, chains short because tree letters make Lyndon words dense), but over two letters (C(X+X)) 0.003 s at n = 10, 0.053 s at 20, 1.13 s at 30 per unrank (311 033 chain steps for 5 ranks), and S(A) took 4.7 s per unrank at n = 100 and did not finish n = 200 within minutes. Mean chain length over all binary Lyndon words of order s ≈ s − 1 (2.0, 3.7, 5.9, …, 17.0 at s = 18); maximum 184 at s = 18. Proved afterwards: mean ≤ |B_s|/lyn_s (chains are disjoint and lie in B_s after their start); the observed mean is within 0.2% of that bound. Verdict: a proved bijection, not a polynomial one; the nested recursion (each chain step unranks smaller Lyndon words by their own chains) is the cost. Kept as an independent cross-check (`CYCLIC = "gm"`).

### Attempt 2 (2026-12-08): lexicographic Lyndon ranking by counting pattern-avoiding periodic words

Changed method (not a retry): rank Lyndon words in lexicographic order. count_le(v) = lyn_s − G(v) with G(v) the number of primitive necklaces all of whose rotations exceed v; a periodic word has that property iff it avoids the patterns v[:j]c (c < v[j]) and v; words y with y^∞ avoiding them ↔ closed walks of the Aho–Corasick/KMP automaton of the patterns (one each); first-letter-order-weighted closed walks = x d/dx(−log det(I − M)); det factorises through state 0 because every non-reset edge is a single deterministic 'advance' edge; Möbius over periods and the first-letter weighting divide out the rotations. O(s²) per count.

- First implementation: all 41 species bijective, Lyndon words listed in strictly increasing order, count_le(max word) = CFL count; C(X+X) unranks in 0.023 s at n = 30, 0.53 s at 100, 4.0 s at 200; C(A), S(A) at 200 in 1.7 s, 1.2 s. Roughly cubic growth per doubling, as the O(s⁴) bound allows.
- Mutation `lex-longest-only` (compare a letter only with v[j], not every border) was inert on every rank and unrank to n = 12, and `lex-no-cycles` (drop the advance-cycle term) likewise. Added a check of count_le(v) against brute force for *every* word v (not only those the ranking queries): `lex-longest-only` is caught there; `lex-no-cycles` is not, because a cycle of order w contributes w·Σ_{d | s/w} μ(d) = 0 unless w = s, and no cycle of order exactly s occurred (2 300 automata with cycles in the full run). So `lex-no-cycles` is not a valid mutation for the present checks and was withdrawn; whether a cycle of order s can occur is recorded as unknown. Two further mutations (`lex-no-mobius`, re-aimed `set-k-cap` on E₃(X·E) and `prod-radix` on A•, which were inert on E₂·C and C·C where every count is 1) replaced them.

Full run (`witness-output.txt`): 6 355 checks, 0 failures, 136 s. R1: 41 species, own totals = polya t_n to degree 12 (8 for the heavy seven). R2: both cyclic codes bijective onto brute-force orbits at polya's limits for all 41. R3: rank ∘ unrank = id on every r for n ≤ 10 with t_n ≤ 20 000; 200 random ranks at n = 30 and 60 for 12 species (50 for the three heaviest); polya's own canonical samples are ranked and recovered exactly; count_le equals brute force for all words to order 10 (two letters; one letter per order) and 7 (tree letters). R4: 9 mutations caught by R2, one more by the all-words check. R5: chain statistics and timings as in the record.

Verdict under the frozen rule: R1–R5 met. Deviations stated: R4's set is not the one first written (two re-aimed, two withdrawn as inert, reasons above); R3 was strengthened (polya samples, all-words count check). Times in the freeze heading are approximate (the claim was acquired at 02:27Z, the freeze written shortly after).
