# polya-recursive-sampling: exactly uniform isomorphism types from type-series recurrences

Investigation `computational-realisation--polya-recursive-sampling`, mechanism `bll2013:thm1.13:type-series-recursive-sampling`. Append-only.

## Frozen before substantive work (2026-12-08, 02:20Z)

**Question.** [fixed-structures](../../../library/realisations/fixed-structures.md) samples exactly uniform isomorphism types of order n for every species expression of the library, but its preprocessing sums over all partitions λ ⊢ n (practical to n ≈ 30); its §"Unknown" names avoiding that sum. Can every species expression over 1, X, E, E_k, L, C, S with +, ·, ∘ (G[∅] = ∅), ′, • and guarded recursion be sampled *exactly uniformly over isomorphism types of order n* from recurrences on type-generating series alone (`bll-2013` Thm 1.13 b, p. 18; Thm 2.15 b, p. 39), with polynomially many big-integer operations in n and no partition sum; and exactly where does this fail (×, Prop. 2.38, p. 52)?

**Plan (hypotheses to settle, each needing a written proof).**
1. *Pólya operator.* For a species F put Φ_F(w) = Z_F(w(x), w(x²), w(x³), …) for a power series w with w(0) = 0. Then Φ_{F∘G}(w) = Φ_F(Φ_G(w)) (from Thm 2.15 c), F̃ = Φ_F(x) (Thm 1.13 b), and for E, E_k, L, C the operators have recurrences with nonnegative integer weights (Nijenhuis–Wilf style) whose terms correspond to choices of a sub-type.
2. *Sampler.* Choosing each term with probability proportional to its weight, recursively, produces each isomorphism type of order n with probability exactly 1/t_n (t_n = [xⁿ]F̃): proof per operator by summing the probabilities of the choice paths that produce a given canonical term.
3. *Derivative and pointing* by explicit derivative views: F′ realised through the product rule, chain rule and E′ = E, E_k′ = E_{k−1}, L′ = L², C′ = L, S′ = S·L, A′ for guarded A (Prop. 2.25 p. 44; Ex. 2.27 p. 45; derivative-calculus.md), each with an explicit structure map back to F-structures on U + {∗}, so samples are genuine F′-structures.
4. *Cartesian product* is expected to be outside the method: F̃×G is not a function of F̃ and G̃ (to be shown by a counterexample), and (F×G)∘W ≠ (F∘W)×(G∘W).

**Sources.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and hash-verified 2026-12-08), extracted text: Def. 1.8 p. 15; Thm 1.13 p. 18; Example 1.14 p. 19 and series (1.15) pp. 20–21; Thm 2.15 p. 39; Prop. 2.25 p. 44; Ex. 2.27 p. 45; Prop. 2.33 p. 48; Prop. 2.38 p. 52. Printed page = PDF leaf − 4. `bll-1998` is not accessible to this participant: whether it states any of this is `unknown`. Recursive-method random generation (Nijenhuis–Wilf; Flajolet–Zimmermann–Van Cutsem) is related literature that is neither admitted nor read here: priority and overlap are `unknown`, and nothing below relies on it.

**Frozen accuracy and completeness rule.** On the 44 non-× species of type-generation's zoo (shared oracle, loaded unchanged):
- (W1) the sampler's counts t_n equal type-generation's independent cycle-index calculus to degree 10 (degree 8 where that calculus is slow) and len(F.types(n)) through n = 6;
- (W2) *exact distribution*: the sampler's actual code, run under a choice-tree explorer with exact rational probabilities, gives every brute-force S_n-orbit of F[[n]] probability exactly 1/t_n, no other outcome, each output a valid F-structure (member of the definitional enumeration after normalisation), for n up to the brute-force limits of the fixed-structures witness (6, lower for the heavy species); distinct canonical terms biject with orbits;
- (W3) beyond brute force: counts equal fixed-structures' Burnside totals (type_total/n!) to n = 12 on at least 10 species, and an independent Otter-style recurrence for rooted trees to n = 200;
- (W4) at least six deliberately wrong rules (mutations) each detected by W2;
- (W5) the × obstruction: a pair of species with equal type series whose Cartesian squares have different type series, computed exactly;
- (W6) scale (observation, one machine): samples for rooted trees at n = 100 and 1000, with preprocessing times, compared with fixed-structures at n = 25.
Finite checks are evidence; the proofs in the library record establish. A failure is recorded, not retried unchanged.

**Budget.** About 3 hours of session time; witness under 5 minutes.

## Attempts

### Attempt 1 (2026-12-08): Pólya operators evaluated at argument chains; recursive sampler; derivative views

`polya.py` evaluates every node at an *argument* (a chain of substitution inner operands, ending in x), memoising coefficients per (node, argument, n), and samples canonical terms by choosing recurrence terms in proportion to their weights. ′ and • are compiled into derivative views with explicit structure maps back to F-structures on U + {∗}; S is E∘C with the cycles-to-permutation map; × is refused.

- First run of the count check: every zoo species agreed with the cycle-index calculus to degree 8 except P = X + E₂(P), which raised "unguarded recursion": the check G[∅] = ∅ inside Comp asked for P at 0 while P at 0 was being computed. Moved the check to n ≥ 1 (P at 0 is known by then). Recorded, not hidden.
- First quick witness: two failures, neither a wrong rule. (i) The count check expected 42 realised species; the zoo has 8 × species, not 7, so 41 are realised; the check now compares the refused set with the names containing ×. (ii) Mutation `cyc-no-point` was aimed at C(X+X), whose argument has only order-1 types, so the mutated weight m·a_m equals a_m and the mutation is inert there; re-aimed at C(A). As in type-generation, the mutation minimum was met only after re-aiming.
- Added two sampler-only mutations (`cyc-sample-no-point`, `set-sample-no-m`) that leave every count intact, so that W2's distribution test, not only its count test, is shown to catch errors: both caught by "every orbit has probability exactly 1/t_n".
- Full run: 3 063 checks, 0 failures, 14 s (`witness-output.txt`). W1: 41 species, counts equal the cycle-index calculus to degree 10 (7–8 for the heavy ones) and len(typegen types). W2: exact distributions uniform for all 41 species at every n ≤ the brute-force limits (6; 5 for S(C), E(C)′, L(C)•, C′(A), C•(A), A′, S(E2+X), C(C); 4 for S(C)′). W3: 16 species equal fixed-structures' Burnside totals to n = 12; rooted trees equal an Otter recurrence to n = 200. W4: 10 mutations, each detected. W5: P̃ar = S̃ to n = 5 while (Par×Par)~ and (S×S)~ differ from n = 3 (10 vs 11).
- Scale (`scale-output.txt`): A to n = 1000 in 1.8 s counts plus 0.14 s per sample; fixed-structures needs 4.3 s at n = 25.

Verdict under the frozen rule: W1–W6 met. Deviation stated: W1's degree is 10 for most species, 7–8 for S(C), S(C)′, E(C)′, C′(A), C•(A), L(C)•, A′ (the oracle's cycle-index calculus is the slow part). Proofs in library/realisations/polya-sampling.md §§1–4, 6.
