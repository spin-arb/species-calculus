# Two-sort species, complements: freeness of types, a reading of Ex. 3.17 b, polynomial trees, and a second derivation

- **id:** `two-sort-function-species`
- **kind:** law (a freeness criterion and proof of the passage to types according to a sort, a reading correction, polynomiality of trees with a leaf sort, the equivalence of the two descriptions of multisort species, and an independent second derivation of [two-sort-species](two-sort-species.md))
- **notation:** as in [two-sort-species](two-sort-species.md): F = F(X, Y) a two-sort species with structures F[U, V] and transport F[σ, θ] (bll-2013 Definition 3.20); F(x, y), F̃(x, y), Z_F its three series (Definition 3.27); t_{Y;y}F types according to Y with weight y^{|V|} (Definition 3.30); Φ, Inj, Sur, Bij, Γ, Γ_mult as there; ε = X·E, ℘^{[2]} 2-subsets, □ functorial composition; B(X, T) rooted trees with internal vertices of sort X and leaves of sort T; z_λ = Π_i i^{λ_i}λ_i!.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader; §5 is an independent re-derivation of another record, not a review receipt.
- **statement:** (1) 𝔹^k and sort-labelled finite sets are equivalent categories, so the two descriptions of k-sort species agree (§0). (2) Under transport along σ ∈ S_U, the number of fixed S_V-orbits is the average of |Fix F[σ, θ]| over θ ∈ S_V; this proves (3.15 a) and (3.15 c), and hence t_{Y;y}F(x) = F(x, y) if and only if S_V acts freely on every F[U, V]. Γ, Sur and Bij are Y-free; Φ, Inj and S(X+Y) are not (§1). (3) Exercise 3.17 b, Γ = Inj □ (ε(Y), ℘^{[2]}(X)), is false when ε(Y) and ℘^{[2]}(X) are read as substitutions (Remark 3.23, Example 3.28). It is true with E(X)·ε(Y) and ℘^{[2]}(X)·E(Y) (§2). (4) B(X, T) is polynomial in neither sort; bounding the number of children by k makes it polynomial in T only; bounding it between 2 and k makes it polynomial in both. "Degree" must mean number of children, "Exercise 5" in Exercise 3.27 is Exercise 3.18, and part c's "F" is G (§3). (5) For every other result on Exercises 3.14–3.17 and 3.23–3.26, an independent derivation and a 5983-check witness agree with [two-sort-species](two-sort-species.md) (§5).
- **hypotheses:** finite sets; unweighted species except where y counts Y-points (weights preserved by transport multiply through every argument unchanged); multisort operations as in bll-2013 §3.2.2 (pp. 87–90). "Natural" means commuting with transport along every pair of bijections.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, printed page = PDF leaf − 4: §3.2.1 with Example 3.17, Definitions 3.18–3.20, 3.22, Remarks 3.21, 3.23 (pp. 84–87); functorial composition (p. 88); Definition 3.27 (p. 90); Example 3.28 (p. 91); Definitions 3.30–3.31, Example 3.32 (pp. 92–93); (3.15) (p. 94); Exercises 3.17 (pp. 104–105), 3.18 (p. 105), 3.27 (p. 107); pp. 105 and 107 also read as page images (PDF leaves 109, 111). For §5 also Exercises 3.14–3.16, 3.23–3.26 (pp. 103–107) and 2.23 (p. 65). `bll-1998` was not read; its locators are `unknown`.
- **dependencies:** [two-sort-species](two-sort-species.md) (the primary record for Exercises 3.14–3.17, 3.23–3.26; §2 here objects to its Proposition 4.1); [functorial-composition](functorial-composition.md) for □ in one sort. Evidence: [witness](../../research/enrichment-and-transport/two-sort-function-species/witness.py) (5983 finite checks, 0 failures; its §1–§10 are cited below by number), [log](../../research/enrichment-and-transport/two-sort-function-species/log.md).

## 0. Two descriptions of multisort species (§3.2.1)

*Source-stated (Definitions 3.18–3.20, pp. 85–86; Remark 3.21, p. 86):* a k-sort species assigns a finite set to each k-tuple of finite sets and a transport to each k-tuple of bijections, functorially; equivalently, the source says, to a set with a sort function and sort-preserving bijections. *Source-stated (pp. 86–87):* a structure need not contain elements of every sort.

**Proposition 0 (independently proved; the equivalence that Remark 3.21 states and that Exercise 3.19 a asks for).** Write 𝔹^k for k-sets with bijective multifunctions, and 𝔹/[k] for pairs (W, χ), χ : W → [k], with sort-preserving bijections. R(U) = (U₁ + ⋯ + U_k, χ_U) with χ_U(u) = i on U_i (disjoint union U_i × {i}), R(σ) = σ₁ + ⋯ + σ_k; S(W, χ) = (χ⁻¹(1), …, χ⁻¹(k)), S(f) = (f|_{χ⁻¹(i)})_i. Then S∘R(U) = (U_i × {i})_i, naturally isomorphic to U by α_U = (u ↦ (u, i))_i⁻¹, and R∘S(W, χ) = (Σ_i χ⁻¹(i), …) with β(w, i) = w, a sort-preserving bijection natural in (W, χ). So k-sort species are the same as functors 𝔹/[k] → finite sets, and every statement below can be read in either form. *Boundary:* the empty k-set corresponds to (∅, ∅ → [k]); a k-set with some empty U_i to a χ that is not surjective, which is why species of k sorts embed in species of more sorts.

## 1. Types according to a sort, and freeness

*Source-stated (Definition 3.30, p. 92; (3.15), p. 94):* s ∼_Y t when t = F[Id + θ](s); t_{Y;y}F has weight y^{|V|}; (3.15) a Z_{t_{Y;y}F}(x₁, x₂, …) = Z_F(x₁, x₂, …; y, y², …), b (t_{Y;y}F)~(x) = Z_F(x, x², …; y, y², …), c t_{Y;y}F(x) = Z_F(x, 0, 0, …; y, y², …), with proofs deferred to Exercise 3.20 d (not treated here).

**Proposition 1 (independently proved: (3.15) a and c, unweighted, and a freeness criterion).** (i) For the action of S_U × S_V on F[U, V] and σ ∈ S_U, the number of S_V-orbits fixed by σ is (1/|V|!) Σ_{θ∈S_V} |Fix F[σ, θ]|: for an orbit O with σO = O and s ∈ O, the θ with F[σ, θ]s = s form a coset of Stab(s), of size |V|!/|O|, and summing over s ∈ O gives |V|!; orbits not fixed by σ contribute nothing. Summing x^{cycle type of σ}/|U|! over σ and y^{|V|} over V gives (3.15 a); setting x₁ = x, x_i = 0 (i ≥ 2) gives (3.15 c). (ii) Hence t_{Y;y}F(x) = F(x, y) if and only if Σ_{θ≠id}|Fix F[Id, θ]| = 0 for all U, V, that is, if and only if S_V acts freely on every F[U, V] ("F is Y-free"). Γ, Sur and Bij are Y-free (a non-identity θ changes some edge label's pair, some non-empty fibre, some value); Φ, Inj and S(X+Y) are not (on (∅, {1, 2}) the empty function, the empty injection and the transposition (1 2) are fixed by the swap). *Computational evidence:* the criterion compared with orbit counts for Φ, Inj, Sur, Bij, S(X+Y), |U|, |V| ≤ 3 (witness §10). *Agreement:* [two-sort-species](two-sort-species.md) Propositions 4.2 and 7.1 use freeness for Γ and Sur, and its §0 checks (3.15 a) on instances only, noting the source leaves the general statement to the reader; Proposition 1 supplies that proof.

## 2. Exercise 3.17 b needs cylindrical extensions

*Source-stated (Example 3.32, pp. 93–94; Exercise 3.17 b, p. 105, read as a page image):* Γ[U, V] is graphs on vertex set U with distinguishable edges V; the exercise prints Γ(X, Y) = Inj □ (ε(Y), ℘^{[2]}(X)) and Γ_mult(X, Y) = Φ □ (ε(Y), ℘^{[2]}(X)).

**Proposition 2 (independently proved; an objection to [two-sort-species](two-sort-species.md) Proposition 4.1).** Exercise 3.17 b writes Γ = Inj □ (ε(Y), ℘^{[2]}(X)) and Γ_mult = Φ □ (ε(Y), ℘^{[2]}(X)). By the multisort functorial composition of p. 88, F □ (G₁, G₂)[U, V] = F[G₁[U, V], G₂[U, V]], and by substitution (Remark 3.23, Example 3.28) ε(Y)[U, V] = ∅ unless U = ∅, ℘^{[2]}(X)[U, V] = ∅ unless V = ∅. Read that way the right-hand side has one structure on ({u}, {e}) (the empty injection between empty sets) where Γ has none. The identity holds with the two-sort species that ignore the other sort, E(X)·ε(Y) and ℘^{[2]}(X)·E(Y): then F □ (…)[U, V] = F[V, ℘^{[2]}[U]], injections (respectively functions) from edge labels to pairs of vertices, which is Γ (respectively Γ_mult) by definition, naturally. *Computational evidence:* counts under both readings for |U| ≤ 4, |V| ≤ 3 (witness §10); the strict reading fails at (1, 1) and (2, 2), among others. Proposition 4.1 of two-sort-species writes ε(Y)[U, V] = V and ℘^{[2]}(X)[U, V] = ℘^{[2]}[U], which is the cylindrical reading taken implicitly; its conclusion stands under that reading, and Γ_R of Exercise 3.17 c needs the same reading.

## 3. Polynomiality of trees with a leaf sort (Exercise 3.27)

*Source-stated (Definition 3.31, p. 93):* F(X, Y) is polynomial in Y if for each n there is N with F_{n,k} = 0 for k ≥ N; symmetrically for X. *Source-stated (Exercise 3.18, p. 105; Figure 3.5, p. 85):* B(X, T), rooted trees with internal vertices of sort X and leaves (vertices with empty fibres) of sort T. Exercise 3.27 (p. 107) calls it "B = B(X, T) of Exercise 5"; Exercise 3.18 is the only definition of B(X, T) in the text, and Exercise 3.18 itself says "leaves of sort Y" while writing B(X, T). Both are read here as references to the same species.

**Proposition 3 (independently proved).** B = T + X·E₊(B), and, reading "degree" of an internal vertex as its number of children:

(a) B is polynomial in neither sort: for one leaf, the chain of n internal vertices is a structure for every n; for one internal vertex, the root with k leaf children is one for every k ≥ 1.

(b) F_k = T + X·Σ_{j=1}^{k} E_j(F_k) (fan-out ≤ k) is polynomial in T, because a tree with n internal vertices of fan-out ≤ k has at most (k−1)n + 1 leaves (count edges: leaves + n − 1 = Σ fan-outs ≤ kn); it is not polynomial in X, by the chains of (a), for every k ≥ 1.

(c) G_k = T + X·Σ_{j=2}^{k} E_j(G_k) is polynomial in both: n ≤ (number of leaves) − 1 because every internal vertex has at least two children (leaves + n − 1 ≥ 2n), and leaves ≤ (k−1)n + 1 as in (b). For k = 1 it is the species T. The exercise's part c writes "F = F(X, T)" for this subspecies; it is G.

Under the other reading, degree = number of incident edges (so a non-root internal vertex of fan-out j has degree j + 1), (b) fails for k = 1: only the single leaf and the root with one leaf child remain, a species polynomial in X. *Computational evidence:* the recursion against brute-force enumeration of parent functions for |U| + |V| ≤ 5; supports of B, F_k, G_k for k ≤ 3 and n, k ≤ 7 within the stated bounds; the graph-degree reading for k = 1, 2 (witness §9–§10). B(X, T) labelled counts for n ≤ 4 internal vertices and ≤ 4 leaves are printed by the witness (e.g. 1, 2, 6, 24 for one leaf: the n! labelled chains).

## 4. Labelled count of t_Y S in closed form

**Proposition 4 (independently proved).** For S(X, Y) = S(X+Y), t_{Y;y}S(x) = (1−y)/(1−x−y)·Π_{j≥1}(1−y^j)⁻¹. This is Proposition 1 (3.15 c) applied to Z_{S(X+Y)} = Π_j (1−x_j−y_j)⁻¹, since Π_{j≥2}(1−y^j)⁻¹ = (1−y)Π_{j≥1}(1−y^j)⁻¹. It differs from S(x, y) = 1/(1−x−y) already at x⁰y²: two Y-types (a 2-cycle and two fixed points) against |S[0, 2]|/2! = 1, as Proposition 1 predicts for a species that is not Y-free. It agrees with Corollary 8.2 of [two-sort-species](two-sort-species.md). *Computational evidence:* labelled and typed orbit counts for |U| + |V| ≤ 6, and fixed S_V-orbits against the cycle index for |U| + |V| ≤ 5 (witness §8).

## 5. Concordance: an independent second derivation

These results were derived and checked here before [two-sort-species](two-sort-species.md) was read, from the same pinned source. Each row reports agreement with a numbered result of that record. *Standing:* independently proved here as well. The full arguments are in the [first derivation](../../research/enrichment-and-transport/two-sort-function-species/first-derivation.md), the earlier version of this record kept verbatim, and in the witness, with computational evidence over the ranges stated. This is not a review receipt for that record.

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
| Prop. 8.1, Cor. 8.2 | t_Y S and its three series | agrees (Proposition 4) | §8 |

## 6. What this record does not settle

- `unknown`: whether bll-1998 has the same numbering and conventions (one-tentacle octopuses, Exercise 3.17 b, Exercise 3.27); bll-1998 was not read.
- Not treated: the remaining weighted and operational exercises of §3.3; (3.15 a) in a genuinely weighted setting beyond weights carried along unchanged.
- Finite checks bound nothing beyond their ranges; every general claim rests on its written argument.
