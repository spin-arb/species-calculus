# Two-sort species: functions, octopuses, mixed permutations, graphs, cutting cycles and types according to a sort

- **id:** `two-sort-species`
- **kind:** law (natural isomorphisms of two-sort species, their series consequences, a non-representability result, and the passage to types according to one sort), with a definitional reading recorded where the source leaves a species undefined
- **notation:** F = F(X, Y) a two-sort species, F[U, V] its structures on a pair of finite sets (U of sort X, V of sort Y), transported along pairs of bijections (σ, θ) (bll-2013 Definition 3.20); F(x, y), F̃(x, y), Z_F(x₁, x₂, …; y₁, y₂, …) its generating, type generating and cycle index series (Definition 3.27); p_k[·] plethysm (x_i ↦ x_{ik}, y_i ↦ y_{ik}, weights raised to the k-th power); E, E₊, C, L, S the species of sets, nonempty sets, oriented cycles, linear orders and permutations; ε the species of elements; ℘^[2] that of 2-subsets; t_{Y;y}F the species of types according to Y with y counting points of sort Y (Definition 3.30); □ functorial composition; m = C(n, 2) where n is a number of vertices; S(n, k) and B_n Stirling numbers of the second kind and Bell numbers.
- **standing:** mixed and marked on each assertion. Nothing here has had a second reader.
- **statement:** The species of functions and its subspecies are exponentials of a fibre species: Φ = E(E(X)·Y), Inj = E((1+X)·Y), Sur = E(E₊(X)·Y), Bij = E(X·Y), and more generally Φ_R = E(R(X)·Y); every derivative identity of Exercise 3.14 b is a natural bijection that removes or re-points one element, and the six missing series of 3.14 d and the series of 3.14 e follow by plethysm. Alternating octopuses are C(A·B) with A = X·L(YX)·(1+Y), B = Y·L(XY)·(1+X), under the reading that a lone tentacle's head is adjacent to itself; without that reading the equation of Exercise 3.15 a fails by exactly A + B. S(X+Y) = S(X)·S(Y)·S^mix(X, Y). Edge-labelled graphs and multigraphs are functorial composites of Inj and Φ (with the cylindrical extensions of ε(Y) and ℘^[2](X); the literal substitution reading fails), and passing to types according to the edge sort turns Γ into graphs counted by edges and Γ_mult into multigraphs counted by edges. The tri-chromatic graphs are not of the form F(X+Y+Z), not even up to equipotence. Cutting a cycle before each element of one sort gives C(X+Y) = C(X) + C(Y·L(X)). Types according to Y turn surjections into partitions counted by blocks (Stirling, Touchard, Dobinski follow), and turn S(X+Y) into S(X·L) times integer partitions, with Z_{t_{Y;y}S} = Π_n 1/(1 − x_n − y^n).
- **hypotheses:** unweighted two-sort species unless a weight is named; weights in a formal power series ring, raised to the k-th power by p_k (bll-2013 Definition 3.9 and §3.2.2). Series identities are identities of formal power series; numerical evaluation is used once (Dobinski, §7) and justified there.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text: §3.2.1 Multisort species, Example 3.17, Definitions 3.18–3.20, Remark 3.21, Definition 3.22, Remark 3.23 (pp. 84–87); §3.2.2 Definitions 3.24, 3.25 and the functorial composition and partial derivatives following it (pp. 87–89), Definition 3.27 and formulas (3.13), (3.14) (p. 90), Examples 3.28, 3.29 and the equation C(X+Y) = C(X) + C(Y·L(X)) (pp. 91–92), Definitions 3.30, 3.31, Example 3.32 and formulas (3.15) (pp. 92–94); Exercises 3.14 (pp. 103–104), 3.15, 3.16 (p. 104), 3.17 (pp. 104–105), 3.23, 3.24, 3.25 a–b (p. 106), 3.25 c–d, 3.26 (p. 107); Exercises 2.23 (p. 65) and 1.7 (p. 24) for octopuses. `bll-1998` was not read.
- **dependencies:** none among the library records; [species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) for the unisort conventions. Evidence: [witness](../../research/enrichment-and-transport/two-sort-species/witness.py) (64 finite checks, all passing, total degree n + k ≤ 6), [log](../../research/enrichment-and-transport/two-sort-species/log.md), [findings](../../research/enrichment-and-transport/two-sort-species/findings.tsv).

## 0. Setting (§3.2.1–3.2.2)

*Source-stated (Definitions 3.18–3.20, pp. 85–86).* A k-sort species assigns a finite set F[U₁, …, U_k] to each k-tuple of finite sets and a transport F[σ₁, …, σ_k] to each k-tuple of bijections, functorially. Transport preserves sorts (Remark 3.21: equivalently, sort-preserving bijections of U₁ + … + U_k). X_i is the singleton species of sort i (Definition 3.22). Sum and product use k-set dissections; partitional substitution F(G₁, …, G_m) inflates each element of sort Y_j into a G_j-structure (Definition 3.25, p. 88); functorial composition F□(G₁, …, G_m)[U] = F[G₁[U], …, G_m[U]] requires unweighted G_j (p. 88); ∂/∂X_i adds one element ∗_i of sort i (p. 89).

*Source-stated (Definition 3.27, (3.13), (3.14), p. 90).* Z_F = Σ_{n,k} (1/(n!k!)) Σ_{σ∈S_n, τ∈S_k} |Fix F[σ, τ]| x^σ y^τ, with F(x, y) = Z_F(x, 0, 0, …; y, 0, 0, …) and F̃(x, y) = Z_F(x, x², …; y, y², …), compatible with the operations; substitution is plethystic in each sort.

*Source-stated (Definition 3.30, pp. 92–93; (3.15), p. 94).* s ∼_Y t when t is obtained from s by transport along Id_U + θ; the class t_Y s has weight v(s)·y^{|V|}; t_{Y;y}F is the resulting R[[y]]-weighted species on one sort, with Z_{t_{Y;y}F}(x₁, x₂, …) = Z_F(x₁, x₂, …; y, y², y³, …).

*Computational evidence (witness, final group).* For Φ, Inj, Sur, Bij, S^mix, Oct^alt and Γ with n + k ≤ 5, the labelled and type series read off the brute-force Z_F by (3.13) and (3.14) equal the direct counts |F[n, k]|/(n!k!) and the number of S_n × S_k orbits. For Γ, Γ_mult, Sur and S(X+Y) the types according to Y computed directly from Definition 3.30 (orbits of Id × S_V, fixed classes under each σ ∈ S_U) have the cycle index Z_F(x; y, y², …) of (3.15 a). These are instances of the general statement (left to the reader by the source), not a proof of it.

## 1. Functions and their fibres (Exercise 3.14)

Φ[U, V] = {f : U → V}, Φ[σ, θ](f) = θ∘f∘σ⁻¹; Inj, Sur, Bij the injective, surjective and bijective ones (source-stated, p. 103).

**Proposition 1.1 (independently proved; Exercise 3.14 a).** The map f ↦ {(f⁻¹(v), v) : v ∈ V} is a natural isomorphism Φ ≅ E(E(X)·Y), restricting to Inj ≅ E((1+X)·Y), Sur ≅ E(E₊(X)·Y), Bij ≅ E(X·Y). More generally, for a unisort species R, Φ_R := E(R(X)·Y) is the species of functions with an R-structure on each fibre.

*Proof.* An E(G)-structure on (U, V) is a partition of U + V into blocks each carrying a G-structure; for G = E(X)·Y a block carries one exactly when it contains exactly one element of V, and the structure is then unique. So E(E(X)·Y)[U, V] is the set of partitions of U + V each of whose blocks contains exactly one v ∈ V, and the inverse map sends such a partition to the function sending every u to the unique v in its block. Both composites are identities. Naturality: θ∘f∘σ⁻¹ has fibre σ(f⁻¹(v)) over θ(v), which is the transported block. Fibres of size ≤ 1, ≥ 1, = 1 characterise injections, surjections and bijections, giving the factors 1 + X, E₊(X), X. For Φ_R the same argument with an R-structure on each fibre (and on an empty fibre exactly when R[∅] ≠ ∅). Empty cases: Φ[∅, V] has one element (empty function), matching the partition of V into singletons; Φ[U, ∅] = ∅ for U ≠ ∅, matching the absence of blocks without a V-element. ∎

**Proposition 1.2 (independently proved; Exercise 3.14 b).** Each identity of 3.14 b i–v is witnessed by a natural bijection. Write ∗ for the added point.

- (i) ∂Φ/∂X ≅ Y·∂Φ/∂Y: g : U + {∗} → V ↦ (g|_U, g(∗)); Y·∂Φ/∂Y = Φ^{•Y} is a function U → V with a pointed element of V. Inverse: extend by ∗ ↦ v.
- (ii) (1+X)·∂Inj/∂X ≅ Y·∂Inj/∂Y: an injection f : U ↪ V with a pointed v ∈ V goes to the injection f ∪ {∗ ↦ v} on U + {∗} if v ∉ f(U), and, if v = f(u), to the pair ({u}, f with u renamed ∗), an element of X·∂Inj/∂X. The two cases partition the right side, are preserved by transport, and invert by forgetting ∗ (first case) or renaming ∗ back to u (second).
- (iii) ∂Sur/∂X ≅ Y·(1 + ∂/∂Y)Sur: for g : U + {∗} ↠ V let v = g(∗). If g⁻¹(v) = {∗}, then g|_U is a surjection onto V ∖ {v}: an element of Y·Sur. Otherwise g|_U is a surjection onto V with v pointed, an element of Y·∂Sur/∂Y after renaming v as the added point of sort Y. Inverses: extend by ∗ ↦ v.
- (iv) ∂Bij/∂X ≅ Y·Bij by g ↦ (g(∗), g|_U : U → V ∖ {g(∗)}), and ∂Bij/∂Y ≅ X·Bij symmetrically.
- (v) Bij(X, Y) ≅ Bij(Y, X) by f ↦ f⁻¹, natural since (θ f σ⁻¹)⁻¹ = σ f⁻¹ θ⁻¹.

In each case transport commutes with the construction because it only uses the sorts, the added point and the function. ∎

**Proposition 1.3 (independently proved; Exercise 3.14 c, d, e).** With E∘G given by Z_{E(G)} = exp(Σ_n p_n[Z_G]/n) and G̃ by (3.14):

| species | Z | labelled | types |
|---|---|---|---|
| Φ | exp(Σ_n (y_n/n)·exp(Σ_m x_{mn}/m)) | exp(y e^x) | Π_{k≥0} 1/(1 − x^k y) |
| Inj | exp(Σ_n y_n(1 + x_n)/n) | exp(y(1 + x)) | 1/((1 − y)(1 − xy)) |
| Sur | exp(Σ_n (y_n/n)·(exp(Σ_m x_{mn}/m) − 1)) | exp(y(e^x − 1)) | Π_{k≥1} 1/(1 − x^k y) |
| Bij | exp(Σ_n x_n y_n/n) | exp(xy) | 1/(1 − xy) |
| Φ_R | exp(Σ_n (y_n/n)·Z_R(x_n, x_{2n}, …)) | exp(y R(x)) | Π_k (1 − x^k y)^{−r̃_k} |

where r̃_k is the number of R-types on k points. The Φ row is 3.14 c (source-stated there); the rest answer 3.14 d, e.

*Proof.* Proposition 1.1, plethysm in each sort, and Ẽ(G)(x, y) = exp(Σ_n G̃(x^n, y^n)/n) with G̃ = R̃(x)·y (R̃ = 1/(1−x), 1 + x, x/(1−x), x for E, 1+X, E₊, X); exp(Σ_n Σ_k r̃_k x^{kn}y^n/n) = Π_k (1 − x^k y)^{−r̃_k}. ∎ *Computational evidence:* every entry for Φ, Inj, Sur, Bij, and Φ_R for R = L and R = C, against brute-force fixed-point counts, n + k ≤ 6; derivative identities (i)–(v) as identities of brute-force cycle indices, total degree ≤ 5 (witness, 3.14 group).

## 2. Alternating octopuses (Exercise 3.15)

*Source-stated.* Oct = C(L₊) (Exercise 2.23 a, p. 65; the octopus itself is introduced only by a figure in Exercise 1.7, p. 24): a cyclic arrangement of nonempty lists (tentacles), each read from its head. Oct^alt is "the octopuses on X and Y in which the adjacent elements are of different sort" (Exercise 3.15, p. 104).

*Reading (interpretation, not source-stated).* Adjacent means consecutive in a tentacle, or heads of cyclically consecutive tentacles; when there is a single tentacle its head is cyclically consecutive to itself, so a one-tentacle octopus is never alternating. *Computational evidence:* under the alternative reading, where a lone head has no neighbour, the brute-force cycle index is Z_C∘(Z_A Z_B) + Z_A + Z_B, so the equation of 3.15 a would fail by exactly the one-tentacle octopuses A + B (witness, "3.15 note"). The reading adopted is the one under which the exercise holds.

**Proposition 2.1 (independently proved under the reading; Exercise 3.15 a).** Oct^alt(X, Y) ≅ C^alt(A, B) = C(A·B) with A = X·L(Y·X)·(1+Y), B = Y·L(X·Y)·(1+X).

*Proof.* A tentacle with alternating sorts starting with an X-element is x, then a list of (y, x) pairs, then possibly one final y: an A-structure, and conversely, by reading the word. Likewise B for tentacles starting with Y. The heads alternate in sort around the body cycle, so the number of tentacles is even and at least 2 (a lone head is self-adjacent). Pair each A-tentacle with the B-tentacle following it in the cyclic order: the result is a cycle of A·B-structures, i.e. a C(A·B)-structure; conversely, a cycle of pairs unpairs into an alternating cyclic sequence of tentacles. The pairing uses only the cyclic order and the sorts, so it commutes with transport. ∎

**Corollary 2.2 (independently proved; 3.15 b i–iii as printed).** A(x, y) = x(1+y)/(1 − xy), B(x, y) = y(1+x)/(1 − xy), and (1 − xy)² − xy(1+x)(1+y) = 1 − xy(3 + x + y), so Oct^alt(x, y) = log((1 − xy)²/(1 − xy(3+x+y))). A and B are rigid (each structure is a word, with trivial automorphism group), so Z_A = A(x₁, y₁), Z_B = B(x₁, y₁), and Z_{C(AB)} = Σ_n (φ(n)/n) log 1/(1 − p_n[Z_A Z_B]) gives iii; ii is iii under (3.14). *Computational evidence:* a, b i–iii against brute-force alternating octopuses, n + k ≤ 6.

## 3. Mixed permutations (Exercise 3.16)

**Proposition 3.1 (independently proved; 3.16 a).** S(X)·S(Y)·S^mix(X, Y) ≅ S(X+Y), by splitting a permutation of U + V into its cycles lying in U, those lying in V, and the mixed ones; transport preserves each class of cycle. ∎

**Corollary 3.2 (independently proved; 3.16 b i–iii as printed).** Z_{S(X+Y)} = Π_n 1/(1 − x_n − y_n) and Z_S = Π_n 1/(1 − x_n) are invertible series, so Z_{S^mix} = Π_n (1 − x_n)(1 − y_n)/(1 − x_n − y_n); i and ii are its specialisations (3.13), (3.14). *Computational evidence:* both sides of a built by brute force, and i–iii, n + k ≤ 6.

## 4. Graphs and multigraphs with labelled edges (Exercise 3.17, Example 3.32)

Γ[U, V]: graphs on vertex set U whose edge set is V (distinct endpoints, no parallel edges); Γ_mult: parallel edges allowed (source-stated, p. 93 and p. 104).

**Reading of 3.17 b (correction of an implicit step).** Taken literally as two-sort species obtained by substitution (Remark 3.23, Example 3.28), ε(Y)[U, V] = ∅ unless U = ∅, and ℘^[2](X)[U, V] = ∅ unless V = ∅. With that reading Inj□(ε(Y), ℘^[2](X)) has one structure on ({u}, {e}) (Inj[∅, ∅]) where Γ has none, and the printed identities fail. They hold with the cylindrical extensions ε̂(Y) := E(X)·ε(Y), ε̂(Y)[U, V] = V, and ℘̂^[2](X) := ℘^[2](X)·E(Y), ℘̂^[2](X)[U, V] = ℘^[2](U). *Computational evidence:* witness "3.17 b" group (both readings at n + k ≤ 4). The objection was raised by the holder of `enrichment-and-transport--two-sort-function-species`; the first draft of this record took the cylindrical reading without saying so.

**Proposition 4.1 (independently proved; 3.17 b, c, cylindrical reading).** Γ = Inj□(ε̂(Y), ℘̂^[2](X)) and Γ_mult = Φ□(ε̂(Y), ℘̂^[2](X)), by the definition of multisort functorial composition (p. 88): Inj[ε̂(Y)[U, V], ℘̂^[2](X)[U, V]] = Inj[V, ℘^[2](U)], the injections assigning a pair of endpoints to each edge, with the induced transport. Γ_R := Φ_R□(ε̂(Y), ℘̂^[2](X)) puts an R-structure on the set of edges joining each pair, and Γ_R(x, y) = Σ_n R(y)^{C(n,2)} x^n/n!, since a Γ_R-structure on ([n], [k]) is a choice, for each of the m = C(n, 2) pairs, of a set of edges with an R-structure, i.e. an R^m-structure on [k] with sort Y. ∎

**Proposition 4.2 (independently proved; 3.17 a i–iii).** Γ(x, y) = Σ_n (1 + y)^m x^n/n!, because |Γ[n, k]| = m(m−1)⋯(m−k+1); and t_{Y;y}Γ = G_v (graphs weighted by y^{#edges}, Example 3.32, source-stated) has the same series, because S_V acts freely on edge labellings. Γ_mult(x, y) = Σ_n e^{my} x^n/n! since |Γ_mult[n, k]| = m^k. Types according to Y of Γ_mult are multigraphs (edge multiplicities N^{pairs}), so t_{Y;y}Γ_mult(x) = Σ_n (1 − y)^{−m} x^n/n!; here the action is not free, and the labelled series of Γ_mult and of t_{Y;y}Γ_mult differ. ∎ *Computational evidence:* a i–iii and c (R = L) against brute force, n + k ≤ 6; types according to Y computed directly from Definition 3.30.

## 5. Tri-chromatic graphs are not a substitution into one sort (Exercise 3.23)

**Proposition 5.1 (independently proved).** There is no unisort species F, and not even a generating series, with G^chro(X, Y, Z) equipotent to F(X+Y+Z).

*Proof.* Setting Y = Z = 0 is compatible with equipotence (it specialises the labelled series). G^chro(X, 0, 0) is the species of graphs on one colour with no edge between equal colours: one structure on every set, so F(x) = e^x. Then [xy/1!1!] F(x + y + z) = F″(0) = 1, while G^chro has two structures on ({a}, {b}, ∅) (the edge ab present or absent). ∎ This is the argument of Example 3.29 (p. 91) for C^alt, applied at the first degree where colours interact. *Computational evidence:* the coefficients, degree ≤ 4.

## 6. Cutting a cycle before each element of one sort (Exercise 3.24)

**Proposition 6.1 (independently proved; equation stated without proof on p. 92).** C(X+Y) ≅ C(X) + C(Y·L(X)). A cycle on U + V with V = ∅ is a C(X)-structure; otherwise cut it immediately before each element of V, giving a cyclic sequence of segments y x₁ ⋯ x_j (j ≥ 0), each a Y·L(X)-structure. Concatenating inverts it, and cutting uses only sorts and the cyclic order, so it is natural. Exchanging the sorts gives C(X+Y) ≅ C(Y) + C(X·L(Y)). ∎

**Corollary 6.2 (independently proved; the three identities asked in 3.24).**
- labelled: log 1/(1 − x − y) = log 1/(1 − x) + log 1/(1 − y/(1 − x));
- types: Σ_k (φ(k)/k) log 1/(1 − x^k − y^k) = Σ_k (φ(k)/k) [log 1/(1 − x^k) + log 1/(1 − y^k/(1 − x^k))];
- cycle index: Σ_k (φ(k)/k) log 1/(1 − x_k − y_k) = Σ_k (φ(k)/k) [log 1/(1 − x_k) + log 1/(1 − y_k/(1 − x_k))].

Each is also the elementary identity 1 − a − b = (1 − a)(1 − b/(1 − a)) applied termwise; Y·L(X) is rigid, so p_k[Z_{YL(X)}] = y_k/(1 − x_k). *Computational evidence:* all three against brute-force C(X+Y), n + k ≤ 6.

## 7. Surjections by types: Stirling, Touchard, Dobinski (Exercise 3.25)

**Proposition 7.1 (independently proved; 3.25 a, b).** S_V acts freely on Sur[U, V] (θ∘f = f with f onto forces θ = Id), and f ∼_Y g iff f and g have the same fibres. So t_Y f is the partition {f⁻¹(v)} of U, of weight y^{#blocks}: t_{Y;y}Sur = Par_v with v(π) = y^{b(π)}, naturally in U. Freeness gives |Sur[n, k]| = k!·S(n, k). ∎

**Proposition 7.2 (independently proved; 3.25 c, d).** Φ ≅ Sur·E(Y) by f ↦ (f : U ↠ f(U), V ∖ f(U)), inverse by inclusion. In labelled series this is Touchard's formula Σ_{n,k} k^n x^n y^k/(n!k!) = (Σ_{n,k} S(n, k) y^k x^n/n!)·e^y. Extracting x^n/n!: Σ_k k^n y^k/k! = (Σ_j S(n, j) y^j)·e^y. For fixed n both sides are power series in y with infinite radius of convergence (the left has coefficients k^n/k!), so the formal identity is an identity of entire functions; at y = 1 it gives Dobinski's formula B_n = (1/e) Σ_k k^n/k!. ∎ *Computational evidence:* Z_{t_{Y;y}Sur} computed directly from Definition 3.30 equals Z_{E(y·E₊(X))}; |Sur[n, k]| = k!S(n, k) for n ≤ 6; Z_Φ = Z_Sur·Z_{E(Y)}; Touchard coefficientwise for n + k ≤ 6; Dobinski to 10⁻⁶⁰ for n ≤ 12.

## 8. Permutations on two sorts by types according to Y (Exercise 3.26)

**Proposition 8.1 (independently proved; 3.26 a).** S(X+Y) ≅ S(Y)·S(X·L(Y)) (apply E to C(X+Y) ≅ C(Y) + C(X·L(Y)) of §6). In the second factor each element u ∈ U carries the list of Y-elements that follow it in its cycle up to the next X-element; θ ∈ S_V only relabels inside these lists, so the S_V-orbits are given by the permutation of U together with the lengths of the lists; in the first factor they are the cycle types of permutations of V. Hence a typical t_Y S-structure on U is a permutation of U in which each element is followed, in its cycle, by a string of indistinguishable Y-beads (possibly none), together with a separate collection of cycles made only of indistinguishable beads (an integer partition):

t_{Y;y}S ≅ S(X·L_y)·P(y),  X·L_y := Σ_{j≥0} X weighted y^j,  P(y) = Π_n 1/(1 − y^n). ∎

**Corollary 8.2 (independently proved; 3.26 b).** Z_{t_{Y;y}S}(x₁, x₂, …) = Π_n 1/(1 − x_n/(1 − y^n))·1/(1 − y^n) = Π_n 1/(1 − x_n − y^n), agreeing with (3.15 a) applied to Z_{S(X+Y)}; (t_{Y;y}S)(x) = (1/(1 − x − y))·Π_{n≥2} 1/(1 − y^n) and (t_{Y;y}S)~(x) = Π_n 1/(1 − x^n − y^n). *Computational evidence:* the cycle index of the types computed directly from Definition 3.30 against both product forms, and the two specialisations, n + k ≤ 6.

## 9. Limits and open items

- *Unknown:* whether the authors intended the self-adjacent reading of alternating octopuses; only the figure of Exercise 1.7 defines an octopus, and it was not read as an image.
- *Not examined here:* the other §3.3 exercises on §3.2 (functorial point of view, general weighted multisort operations, partial derivatives and chain rule, polynomiality, types according to X_i, generalised pointing). The general compatibility statements of p. 90 and (3.15) are used as source-stated and checked only on the instances above.
- *Negative controls* (witness): omitting plethysm, dropping empty fibres, dropping mixed cycles and replacing A·B by A + B each change the cycle index, so the comparisons discriminate.
