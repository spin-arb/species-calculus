# Two-sort species, further notes: when types forget nothing, the literal reading of Ex. 3.17 b, the degree reading of Ex. 3.27, and a third derivation

- **id:** `two-sort-function-species`
- **kind:** law (a freeness criterion, two counterexamples that settle readings of exercise statements, and a concordance recording an independent re-derivation of [two-sort-species](two-sort-species.md) and [multisort-species](multisort-species.md))
- **notation:** as in [two-sort-species](two-sort-species.md) and [multisort-species](multisort-species.md): F = F(X, Y) a two-sort species with structures F[U, V] and transport F[σ, θ] (bll-2013 Definition 3.20); F(x, y), F̃(x, y), Z_F its series (Definition 3.27); t_{Y;y}F types according to Y with weight y^{|V|} (Definition 3.30); Φ, Inj, Sur, Bij, Γ, Γ_mult as there; ε = X·E, ℘^{[2]} 2-subsets, □ functorial composition; B(X, T) rooted trees with internal vertices of sort X and leaves of sort T.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader; §4 is an independent re-derivation of other records, not a review receipt.
- **statement:** (1) t_{Y;y}F(x) = F(x, y) if and only if S_V acts freely on every F[U, V]. Γ, Sur and Bij are Y-free; Φ, Inj and S(X+Y) are not (§1). (2) Exercise 3.17 b is false under the literal reading, in which ε(Y) and ℘^{[2]}(X) are substitutions: the right-hand side has a structure on ({u}, {e}) where Γ has none. It holds under the cylindrical reading, with E(X)·ε(Y) and ℘^{[2]}(X)·E(Y). [two-sort-species](two-sort-species.md) §4 records the same demonstration (§2). (3) In Exercise 3.27, "degree" must mean number of children. Under the incident-edge reading, part b fails for k = 1 and part c fails for every k ≥ 2: a root with two children, each heading a chain of one-child vertices that ends at a leaf, gives two leaves and any number of internal vertices. This contradicts the remark in [multisort-species](multisort-species.md) §4 that the conclusions stand under that reading (§3). (4) An independent derivation and a 5986-check witness agree with every other result of two-sort-species and multisort-species on §3.2.1 and Exercises 3.14–3.17 and 3.23–3.27 (§4).
- **hypotheses:** finite sets; unweighted species except where y counts Y-points. Multisort operations as in bll-2013 §3.2.2 (pp. 87–90). "Natural" means commuting with transport along every pair of bijections.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, printed page = PDF leaf − 4: functorial composition (p. 88); Definition 3.27 (p. 90); Example 3.28 and Remark 3.23 (pp. 87, 91); Definitions 3.30–3.31, Example 3.32 (pp. 92–93); (3.15) (p. 94); Exercises 3.17 (pp. 104–105), 3.18 (p. 105), 3.27 (p. 107). pp. 105 and 107 were also read as page images (PDF leaves 109, 111). For §4: §3.2.1 (pp. 84–87) and Exercises 3.14–3.16, 3.23–3.26 (pp. 103–107). `bll-1998` was not read; its locators are `unknown`.
- **dependencies:** [two-sort-species](two-sort-species.md), [multisort-species](multisort-species.md) (proof of (3.15 a) in its §3, used in §1). Evidence: [witness](../../research/enrichment-and-transport/two-sort-function-species/witness.py) (5986 finite checks, 0 failures, §1–§10), [first derivation](../../research/enrichment-and-transport/two-sort-function-species/first-derivation.md) (the earlier full version of this record, written before the other two were read), [log](../../research/enrichment-and-transport/two-sort-function-species/log.md).

## 1. When passing to types according to Y forgets nothing

*Source-stated ((3.15), p. 94; Definition 3.30, p. 92):* t_{Y;y}F(x) = Z_F(x, 0, 0, …; y, y², …), while F(x, y) = Z_F(x, 0, 0, …; y, 0, 0, …) by (3.13). (3.15 a), from which (3.15 c) follows, is proved in general in [multisort-species](multisort-species.md) §3. The first derivation here proved it independently by the same coset count.

**Proposition 1 (independently proved).** Comparing the two specialisations coefficient by coefficient, t_{Y;y}F(x) = F(x, y) if and only if Σ_{θ≠id}|Fix F[Id, θ]| = 0 for all U, V, that is, if and only if S_V acts freely on every F[U, V] ("F is Y-free"). Γ, Sur and Bij are Y-free (a non-identity θ changes some edge label's pair, some non-empty fibre, some value); Φ, Inj and S(X+Y) are not (on (∅, {1, 2}) the empty function, the empty injection and the transposition (1 2) are fixed by the swap). *Computational evidence:* the criterion compared with orbit counts for Φ, Inj, Sur, Bij, S(X+Y), |U|, |V| ≤ 3 (witness §10).

## 2. Exercise 3.17 b under the literal reading

*Source-stated (Example 3.32, pp. 93–94; Exercise 3.17 b, p. 105, read as a page image):* Γ[U, V] is graphs on vertex set U with distinguishable edges V; the exercise prints Γ(X, Y) = Inj □ (ε(Y), ℘^{[2]}(X)) and Γ_mult(X, Y) = Φ □ (ε(Y), ℘^{[2]}(X)).

**Proposition 2 (independently proved).** Exercise 3.17 b writes Γ = Inj □ (ε(Y), ℘^{[2]}(X)) and Γ_mult = Φ □ (ε(Y), ℘^{[2]}(X)). By the multisort functorial composition of p. 88, F □ (G₁, G₂)[U, V] = F[G₁[U, V], G₂[U, V]], and by substitution (Remark 3.23, Example 3.28) ε(Y)[U, V] = ∅ unless U = ∅, ℘^{[2]}(X)[U, V] = ∅ unless V = ∅. Read that way the right-hand side has one structure on ({u}, {e}) (the empty injection between empty sets) where Γ has none. The identity holds with the two-sort species that ignore the other sort, E(X)·ε(Y) and ℘^{[2]}(X)·E(Y): then F □ (…)[U, V] = F[V, ℘^{[2]}[U]], injections (respectively functions) from edge labels to pairs of vertices, which is Γ (respectively Γ_mult) by definition, naturally. *Computational evidence:* counts under both readings for |U| ≤ 4, |V| ≤ 3 (witness §10); the strict reading fails at (1, 1) and (2, 2), among others. *Relation to other records (corrected 2026-12-06, see §6):* [two-sort-species](two-sort-species.md) §4, as merged, gives the same literal-reading counterexample and proves its Proposition 4.1 under the cylindrical reading; [multisort-species](multisort-species.md) §6 implements the cylindrical extensions and cites that section. The three records agree. Γ_R of Exercise 3.17 c needs the same reading.

## 3. "Degree" in Exercise 3.27 must mean number of children

*Source-stated (Exercise 3.27, p. 107, page image read; Exercise 3.18, p. 105; Definition 3.31, p. 93):* B(X, T) is "the species of Exercise 5" (it is Exercise 3.18, which also prints "leaves of sort Y"); b bounds "each internal vertex of degree ≤ k" and asks for polynomial in T but not in X; c bounds degree "between 2 and k", names the subspecies G, and then says "Show that F = F(X, T) is polynomial both in T and in X".

Under the number-of-children reading, a–c hold, and [multisort-species](multisort-species.md) §4 proves them. The first derivation here proves them independently by the same edge count.

**Proposition 3 (independently proved).** Read the degree of a vertex as its number of incident edges. A non-root internal vertex with j children then has degree j + 1; the root has degree j.
(b) For k = 1, no non-root vertex can be internal (it would have degree ≥ 2), so only the single leaf and the root with one leaf child remain. That species is polynomial in X, so b's "not polynomial in X" fails.
(c) For every k ≥ 2, the root may have 2 children and a non-root internal vertex may have 1 child (degree 2 ≤ k). A root whose two children head chains of one-child vertices, each ending at a leaf, gives a structure with 2 leaves and n internal vertices for every n ≥ 1. That species is not polynomial in X, so c fails.
So the remark in multisort-species §4, that the conclusions stand under undirected degree, is incorrect for b at k = 1 and for c at every k ≥ 2. ∎
*Computational evidence:* the incident-edge species, k = 1, has support {(0, 1), (1, 1)}. For k = 2, 3, 4 and n ≤ 7, the structures with 2 leaves are nonempty for every n (witness §10).

## 4. Concordance: an independent derivation

These results were derived and checked here before [two-sort-species](two-sort-species.md) and [multisort-species](multisort-species.md) were read, from the same pinned source. Each row reports agreement with a numbered result of that record. *Standing:* independently proved here as well. The full arguments are in the [first derivation](../../research/enrichment-and-transport/two-sort-function-species/first-derivation.md), the earlier version of this record kept verbatim, and in the witness, with computational evidence over the ranges stated. This is not a review receipt for that record.

| two-sort-species | content | here | witness range |
|---|---|---|---|
| Prop. 1.1 | Φ, Inj, Sur, Bij, Φ_R as E-substitutions | agrees | §1: Fix for every cycle-type pair, \|U\|, \|V\| ≤ 4; Φ_L, Φ_C ≤ 3 |
| Prop. 1.2 | natural bijections for 3.14 b i–v | agrees (same bijections: point or remove the image of ∗) | §1: bijective and natural under all (σ, θ), sizes ≤ 3–4 |
| Prop. 1.3 | series of 3.14 c–e | agrees, including type series Π_m(1−x^m y)^{−r̃_m} | §1: orbit counts ≤ 4 |
| Prop. 2.1, Cor. 2.2 | alternating octopuses = C(A·B), series b i–iii | agrees; same one-tentacle convention (the coefficient of xy forces it); the loose convention adds exactly the one-tentacle octopuses, first on (∅, {y}) | §2: \|U\|, \|V\| ≤ 3 |
| Prop. 3.1, Cor. 3.2 | S(X)S(Y)S^mix = S(X+Y), series | agrees | §3: ≤ 3 |
| Prop. 4.2 | Γ, Γ_mult series and t_Y | agrees | §4: \|U\| ≤ 4, \|V\| ≤ 3 |
| Prop. 4.1 | functorial-composition forms | agrees under the cylindrical reading only (§2 above) | §10 |
| Prop. 5.1 | G^chro not F(X+Y+Z) | agrees (cardinality witness 2 ≠ 1 on ({a}, {b}, ∅) against ({a, b}, ∅, ∅)) | §5 |
| Prop. 6.1, Cor. 6.2 | C(X+Y) = C(X) + C(Y·L(X)), three identities | agrees | §6: bijective ≤ 6, natural ≤ 5 |
| Prop. 7.1, 7.2 | t_Y Sur = Par_v; Touchard; Dobinski | agrees | §7: n ≤ 5, Dobinski n ≤ 10 to 10⁻³⁰ |
| Prop. 8.1, Cor. 8.2 | t_Y S and its three series | agrees, also in the form (t_{Y;y}S)(x) = (1−y)/(1−x−y)·Π_{j≥1}(1−y^j)⁻¹ | §8 |
| multisort-species §1 | equivalence of the two descriptions of k-sort species | agrees (the same functors R, S) | — |
| multisort-species §3 | (3.15 a) in general | agrees (the same coset count) | §8: fixed S_V-orbits against the cycle index, \|U\| + \|V\| ≤ 5 |
| multisort-species §4 | Ex. 3.27 a–c, number-of-children reading | agrees; disagrees with its remark on the other reading (§3) | §9 |

## 5. What this record does not settle

- `unknown`: whether bll-1998 states these exercises with the same numbering and conventions; bll-1998 was not read.
- Not treated here: the operational exercises of §3.3 left open by [multisort-species](multisort-species.md) §7.
- Finite checks bound nothing beyond their ranges; every general claim rests on its written argument.

## 6. Correction

*2026-12-06, superseding the first merged text of this record (#29, 4e78539).* That text said, in its statement and in §2, that two-sort-species and multisort-species use the cylindrical reading of Exercise 3.17 b without demonstrating that it is needed, and that §2 here supplied the missing demonstration. This was wrong for two-sort-species as merged (#27, e13de87): its §4 already contains the literal-reading counterexample, added before merge after an exchange between the two investigations. Consequently multisort-species §6, which cites that section as showing necessity, is also correct. The mathematics of Proposition 2 is unchanged. The objection to multisort-species §4 (Proposition 3) stands.
