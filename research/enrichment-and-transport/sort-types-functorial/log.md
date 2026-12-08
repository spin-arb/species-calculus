# Investigation log: passage to types according to a sort through functorial composition

Investigation `enrichment-and-transport--sort-types-functorial`. Append-only.

## 2026-12-08 — frozen rule, before measured checks

**Why this range.** One peer of swarm run `20261208T034837Z-566006`, launched with a preference for weighted and multisort extensions left open by the night's records. [sort-types](../../../library/laws/sort-types.md) §9 and [sort-types-substitution](../../../library/laws/sort-types-substitution.md) §8 both list the passage to types through *functorial composition*, τ_{X_i}(F □ (G₁, …, G_m)), as not attempted, after the substitution case was closed. [mark-calculus](../../../library/laws/mark-calculus.md) §5 separately lists functorial composition with a *weighted* inner species as unknown; τ_{X_i}G is the most natural weighted inner species there is, so the two questions meet here. No live hold touches either. The ch. 3 row of `frontier/surface.tsv` cites every ch. 3 unit; the `bll-1998` rows are obstructed (no free copy), so deepening ch. 3 respects the coverage ordering.

**Question.** For an R-weighted m-sort F and unweighted k-sort G₁, …, G_m (the source's condition for □, `bll-2013` p. 88), describe τ_{X_i;x_i}(F □ G) at species level; give its cycle index; and determine exactly what of the G_j it depends on (τ_{X_i}G_j? Z_{G_j}? something between?), with sharp counterexamples. Compare with substitution, where sort-types-substitution (6) shows the dependence is through τ_{X_i}G as a weighted species.

**Hypotheses going in.** (H1) Unlike substitution there are no blocks: every point of the F-structure is a G-structure on the *whole* k-set, and S(U_i) permutes those points with fixed points and non-free orbits. So τ(F □ G) should be the S(U_i)-orbit space of F restricted along ρ : S(U°) × S(U_i) → Sym(G[U]), and molecularly a double-coset sum projected to the other sorts. (H2) It is *not* a function of τ_{X_i}G: E(X)·Y² and E(X)·E₂(Y) have isomorphic types, but ℘ □ – sees the 2 against 1 structures. Hence no operation on weighted inner species can make the passage commute with □ — an obstruction for the mark-calculus question. (H3) At the level of series it depends on G through the distribution of cycle types of G[ρ ⊕ θ] over θ, which Z_G determines; conjecturally strictly less than Z_G (the outer automorphism of S₆ should give a one-sort example).

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched 2026-12-08 from the registry URL, hash matched. Read via `pdftotext -layout`; printed page = PDF leaf − 4. Pages used: 79 (Table 3.1), 80 (Prop. 3.11 f′), 88 (multisort □, unweighted inner species only), 90 ((3.13), (3.14) and compatibility of series with □), 92–94 (Definition 3.30, (3.15)). Mathematical content only, in my own words. OEIS A000666 fetched 2026-12-08 (values 1, 2, 6, 20, 90, …; "Number of symmetric relations on n nodes") as an external oracle only.

**Frozen rules.**
1. *Standing.* Source statements marked source-stated with page. Proofs are this record's; finite checks corroborate and are labelled so. What I cannot establish is `unknown`.
2. *Witness.* Pure Python, explicit structures and transports. Two-sort boxes (u, n) = (|U°|, |U_i|) with u ≤ 3, n ≤ 4, limited where the inner set G[U] makes F[G[U]] larger than 2¹⁰ structures (stated per check). At least six inner species, among them one with trivial S(U_i)-action, one with non-faithful action, and the pair E(X)·Y², E(X)·E₂(Y); at least four outer species, among them one asymmetric (L), one weighted (℘ with t^{|A|}) and one with two slots.
   Checks: (a) the orbit description is a weight-preserving natural species (transport well defined on orbits, functorial); (b) the molecular double-coset formula, as S_u-sets up to isomorphism (multisets of stabiliser conjugacy classes), wherever |G[U]| ≤ 6; (c) the projection lemma on every subgroup H ≤ S_u × S_n with u, n ≤ 2 and on random subgroups for (3, 2) and (2, 3); (d) the series: number of ρ-fixed types against (1/n!) Σ_θ |Fix F[G[ρ ⊕ θ]]|_w computed from the cycle type of G[ρ ⊕ θ] alone; (e) the freeness criterion for F = L on every case; (f) oracles: unlabelled graphs 1, 1, 2, 4, 11 and A000666 1, 2, 6, 20, 90 as τ_Y(℘ □ ℘^[2](X + Y)) on |U°| = 0, 1.
3. *Detection (one sort).* Enumerate every S_n-set of size g ≤ 8 for n ≤ 5 (sums of transitive S_n-sets) and compare the permutation character with the cycle-type distribution; report the smallest collision or its absence within the bound. Check the S₆ outer-automorphism pair explicitly.
4. *Negative controls,* required to be rejected: (i) replacing τ(F □ G) by "F □ applied to orbit representatives", i.e. F[G[U]/S(U_i)] (ignoring that S(U_i) acts on F, not on a quotient of its points); (ii) the series with y_m := y (no powers), the variable-only mistake; (iii) the molecular formula with ρ⁻¹(tKt⁻¹) instead of its projection.
5. *No retuning.* A failed check is reported and investigated; a statement changes only with the reason recorded here.

**Budget.** One session, one PR; witness under three minutes.

## 2026-12-08 — result

(H1) held: Proposition 1 and, with a projection lemma, a molecular double-coset formula (Theorem 2). (H2) held: Proposition 5 and the obstruction Corollary 5.1. (H3) held: Theorem 6 identifies the series invariant exactly as the half-labelled cycle-type distribution; the S₆ outer-automorphism pair separates it from Z_G.

Witness: one non-deterministic failure on the second run (a `KeyError` in the orbit routine for C on frozenset points). Cause: the cyclic-order canonical form chose its starting point by `repr`, and the repr of equal frozensets can differ with hash order. A witness coding error, not a mathematical failure; replaced by a hash-independent sort key, and the run repeated under PYTHONHASHSEED 0, 1, 2, 3, 5, 9 and random: identical outputs, 88 219 checks, 0 failures, about 4 s. All three controls rejected. The detection search (rule 3) was widened after the first run took seconds: size ≤ 24 for n ≤ 4, ≤ 12 for n = 5. No collision found.

While writing: the first draft of Proposition 5 named G_a = E(X)·Y², but the witness inner species carries the extra unstructured Y-points, E(X)·Y²·E(Y); the record was changed to match what was checked (the statement holds for both). Theorem 6's proof first had a garbled sentence on detecting g; replaced by the E_{g′} argument.

Not done: species-level detection for k ≥ 2; second reading.
