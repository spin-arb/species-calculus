# When does the edge-derivative equation determine its species?

- **id:** `graph-equation-uniqueness`
- **kind:** law (a structure theorem for the solutions of (1 + Y)·∂_Y F ≅ Q × F with F(X, 0) ≅ E(X), a complete answer for prime cyclic symmetry and so for degrees n ≤ 2, an induction principle, counterexamples to [graph-edge-equations](graph-edge-equations.md) Conjecture 5, a counterexample at n = 5 to this record's own Conjecture 7 by twisting at edge-free symmetries, and a proof that it fails in every degree n ≥ 5 by twisting against asymmetric graphs)
- **notation:** as in [graph-edge-equations](graph-edge-equations.md): X the vertex sort (U, |U| = n), Y the edge sort (V, |V| = k); Q a species in X; Q × F the Cartesian product in the vertex sort; Γ = Γ_{1+Y,Q}, so Γ[U, V] is the set of injections V → Q[U]. Fix n and write G = S_n and Q for the S_n-set Q[n], with q = |Q|. For a subgroup L ≤ G, f_L = |Q^L| is the number of points of Q fixed by L. For an L-set A, fix_L(A) is its number of L-fixed points, A + j adds j fixed points, and A is *fixed-point-free* (fpf) if fix_L(A) = 0. (f)_j = f(f − 1)⋯(f − j + 1). C_p is the cyclic group of prime order p; for a C_p-set Q, f counts fixed points and m free orbits, so q = f + mp.
- **standing:** mixed, marked on each assertion. Lemma 2, Theorems 3, 4, 6, 12, Corollaries 5, 13, 14 and Propositions 8, 11, 15 are independently proved. The searches of §5 and the censuses of §8 and §10 are computational evidence. The n = 5 counterexample of §8 is checked on explicit sets. Finite checks in [witness.py](../../research/enrichment-and-transport/graph-equation-uniqueness/witness.py): 1 530 checks, 0 failures, about 30 s; three mutations, all detected. §8 is checked in [graph-equation-n5](../../research/enrichment-and-transport/graph-equation-n5/), §9 in [graph-equation-all-degrees](../../research/enrichment-and-transport/graph-equation-all-degrees/) (full equation at n = 6; hypotheses for 6 ≤ n ≤ 40), and §10 in [graph-equation-n6-count](../../research/enrichment-and-transport/graph-equation-n6-count/). No second reader.
- **statement:** (1) Every solution is determined by finitely many integers, its marks at the pairs (L, A) with A fixed-point-free. The equation propagates them to every other pair and constrains them only through integrality and positivity (Theorem 3). (2) For a prime cyclic group the solutions are counted exactly, and Γ is the only one iff Q has at most one free orbit (Theorem 4). (3) So Conjecture 5 holds in degrees n ≤ 2 iff Q[2] contains at most two structures that the transposition moves (Corollary 5). It is **false** in general: digraphs with loops (Q[U] = U × U) have four solutions at n = 2, and Q = L·L has 64. (4) A non-Γ solution for a subgroup induces one for S_n whenever Γ has enough orbits to absorb it (Theorem 6). Simple digraphs without loops (Q = ordered pairs of distinct points) have 36 solutions at n = 3. (5) Knuth's simple graphs (Q = ℘[2]) are unique for n ≤ 4, and n = 4 is new here. Uniqueness for ℘[2] was restated as Conjecture 7. (6) Conjecture 7 is **false**: at n = 5 there are 26 solutions, and at n = 6 at least 991 298 (§10). A mark at a symmetry that fixes no edge of K_n and no label is never seen by the equation, and can be changed freely subject to positivity (Proposition 8). The smallest counterexample replaces the labelled paths P₅ with four edges by two orbits on which a 4-cycle of vertices rotates the edge labels; its cycle index differs from Γ's by x₁x₄y₄. (7) It fails in **every** degree n ≥ 5, so Conjecture 7 holds exactly for n ≤ 4 (Corollary 13; uniqueness at n = 3, 4 by search). For n ≥ 6 a free orbit (the labellings of an asymmetric graph with k edges) can be traded for p orbits on which a product of p-cycles, p an odd prime, rotates the labels; such a product fixes no edge, so the change is invisible (Proposition 11, Theorem 12). The cycle index changes by (p − 1)·x₁^{n mod p}x_p^{⌊n/p⌋}y_p^{k/p}, and the number of solutions in degree n is unbounded as n grows (Corollary 14). (8) At n = 6 exactly 6 400 solutions differ from Γ only at invisible marks, generated level by level by §9's prime twist, §8's bull twist and three further twists; the exact total is `unknown` (§10).
- **hypotheses:** species of structures (finite sets). Theorems 3, 4 and 6 hold for an arbitrary finite group G acting on a finite set Q. The species statements take G = S_n, and the equation decouples in n because neither side differentiates in X ([graph-edge-equations](graph-edge-equations.md) §2).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), Ex. 3.30, p. 108, which states Knuth's equations and asks for their series. It is used only through [site-pointing](site-pointing.md) and [graph-edge-equations](graph-edge-equations.md); the uniqueness question is raised in this library, not in the source. `bll-1998` and Janson–Knuth–Łuczak–Pittel (bll-2013 bibliography [155]) were not read, so what they say about uniqueness is `unknown`. The Burnside ring, marks and induction of G-sets are standard finite group theory, used without a further source.
- **dependencies:** [graph-edge-equations](graph-edge-equations.md) (the question; Proposition 4 a, b, whose proofs are read here for an arbitrary finite group); [site-pointing](site-pointing.md) (the law that Γ satisfies); [derivative-as-restriction](derivative-as-restriction.md) (∂_Y as restriction along S_k ⊂ S_{k+1}); [derivative-fixed-points](derivative-fixed-points.md) (the one-sort contrast, where ∂G ≅ G with G(0) = 1 forces E).

## 1. The equation as data on graph subgroups

A solution at fixed n is a family of G × S_k-sets F_k with F_0 = 1 and, for every k,

(E_k) Res F_{k+1} + F_k × [k] ≅ Q × F_k as G × S_k-sets,

where Res restricts along G × S_k ⊂ G × S_{k+1}, the subgroup fixing the new point. This is the degree-(n, k) component of (1 + Y)·∂_Y F ≅ Q × F, as in [graph-edge-equations](graph-edge-equations.md) §2.

**Proposition 1 (sizes and freeness, for any G).** *Independently proved: graph-edge-equations Proposition 4 a, b, whose arguments use nothing about S_n.* For any solution, |F_k| = (q)_k, F_k = ∅ for k > q, and 1 × S_k acts freely on F_k.

A free S_k-action means that every stabiliser meets 1 × S_k trivially. Such a stabiliser is a *graph subgroup* K_{L,A} = {(h, ψ(h)) : h ∈ L}, for a subgroup L ≤ G and a homomorphism ψ : L → S_k. Equivalently, ψ makes [k] into an L-set A. Write N_k(L, A) for the number of points of F_k fixed by K_{L,A}.
- Seen from inside, a point of F_k with stabiliser K_{L,A} is a structure whose symmetries in G move the edge labels exactly as the L-set A does.
- In the embedding into G × S_{k+1}, K_{L,A} becomes K_{L,A+1}: the new edge is a fixed point.

**Lemma 2 (the equation in marks).** *Independently proved.* Let each F_k be free in S_k. Then (E_k) holds iff, for every L ≤ G and every L-set A of size k,

N_{k+1}(L, A + 1) = N_k(L, A)·(f_L − fix_L(A)).

*Proof.*
- G × S_k-sets are isomorphic iff they have equal marks at every subgroup (Burnside).
- At a subgroup K meeting 1 × S_k non-trivially, all four terms of (E_k) have no fixed points. In Res F_{k+1}, K also meets 1 × S_{k+1}. A fixed point of F_k × [k] or of Q × F_k projects to a fixed point of F_k.
- At K = K_{L,A} the marks are, in order: N_{k+1}(L, A + 1); N_k(L, A)·fix_L(A), because K fixes v ∈ [k] iff ψ(L) does; and f_L·N_k(L, A).

## 2. The fixed-point-free data

Every L-set decomposes uniquely as A° + j, with A° fixed-point-free and j = fix_L(A).

**Theorem 3 (solutions are fixed-point-free data).** *Independently proved.*
- (a) For every solution, every L ≤ G, every fpf L-set A° and every j ≥ 0:
  N_{|A°|+j}(L, A° + j) = ν_F(L, A°)·(f_L)_j, where ν_F(L, A°) = N_{|A°|}(L, A°).
- (b) A solution is determined up to isomorphism by ν_F on the pairs (L, A°) with A° fpf and |A°| ≤ q. Also ν_F(L, ∅) = 1 for every L.
- (c) Conversely, take any integer function ν on these pairs with ν(L, ∅) = 1. It comes from a solution iff, for every k ≤ q, the function N_k(L, A° + j) = ν(L, A°)·(f_L)_j, extended by 0 at non-graph subgroups, is the mark function of an actual G × S_k-set.
- (d) For Γ: ν_Γ(L, A°) is the number of L-equivariant injections A° → Q.

*Proof.*
- (a) Iterate Lemma 2 from A° upward, using fix_L(A° + i) = i.
- (b) By (a), the marks of each F_k at every graph subgroup are determined, and the marks at non-graph subgroups are 0 by Proposition 1. Burnside's theorem then determines F_k. The point F_0 has every mark equal to 1.
- (c) A set with zero marks at the subgroups 1 × ⟨θ⟩, θ ≠ 1, is free in S_k. The formula satisfies Lemma 2, because (f_L)_{j+1} = (f_L)_j·(f_L − j). Lemma 2 then gives (E_k). Sizes force F_k = ∅ for k > q.
- (d) Γ_k = Inj([k], Q) with (g, σ)·β = g∘β∘σ⁻¹. The map β is fixed by K_{L,A} iff β∘ψ(h) = h∘β for every h ∈ L, that is, iff β is an L-equivariant injection A → Q.

So the equation fixes, from the initial condition, every mark at a symmetry that fixes at least one edge label. It says nothing directly about the marks of the symmetries that fix none. Those are constrained only by three requirements:
- integrality: the mark function must come from a virtual set;
- positivity: it must come from an actual set;
- the forced end F_{q+1} = ∅.

Uniqueness holds iff these three pin ν down to ν_Γ. In one sort the situation is different. The one-sort analogue ∂G ≅ G with G(0) = 1 is solved only by E ([derivative-fixed-points](derivative-fixed-points.md)), because there the group acting on the sort being differentiated is the only symmetry. Here the vertex symmetries G also act, and they create fpf pairs (L, A°) with L ≠ 1.

## 3. Prime cyclic symmetry

**Theorem 4 (G = C_p).** *Independently proved.* Let G = C_p act on Q with f fixed points and m free orbits, q = f + mp. For 0 ≤ k ≤ q, let

e_k = (C(q, k) − Σ_r C(m, r)·C(f, k − rp)) / p,

which is the number of free G-orbits of k-subsets of Q. The solutions are in bijection with the integer vectors (δ_1, …, δ_R), R = ⌊q/p⌋, satisfying, for every r and every k,
- (i) δ_r ≥ −C(m, r);
- (ii) s_k = Σ_r δ_r·C(f, k − rp) ≡ 0 (mod p);
- (iii) s_k ≤ p·e_k.

The solution for δ has c_k(rC_p + j) = (C(m, r) + δ_r)·C(f, j) orbits of type (G, rC_p + j) and e_k − s_k/p free orbits at level k. Γ is δ = 0. Γ is the only solution iff m ≤ 1.

*Proof.*
- **Orbit types.** The subgroups are 1 and G. Level k has two kinds of orbit type: free G × S_k-orbits, counted by e^F_k, and (G, A) for the G-sets A = rC_p + j of size k, counted by c_k(A).
- **Marks.** An orbit of type (G, A′) has mark |Aut_G(A)| at K_{G,A} if A′ ≅ A and 0 otherwise. Free orbits have mark 0 there. So N_k(G, A) = |Aut_G(A)|·c_k(A), with |Aut_G(rC_p + j)| = r!·p^r·j!.
- **Propagation.** Theorem 3 a gives c_{rp+j}(rC_p + j) = c_{rp}(rC_p)·(f)_j/j! = c_{rp}(rC_p)·C(f, j).
- **Sizes.** At L = 1, |F_k| = (q)_k = k!·(Σ_A c_k(A) + p·e^F_k).
- **Γ.** Its orbits are the G-orbits of k-subsets. A fixed subset is a union of r orbits and j fixed points, so c^Γ_k(rC_p + j) = C(m, r)·C(f, j) and e^Γ_k = e_k.
- **Parametrisation.** Put δ_r = c_{rp}(rC_p) − C(m, r). The size condition gives e^F_k = e_k − s_k/p. So the data are actual counts iff (i), (ii) and (iii) hold. Conversely, these counts define free G × S_k-sets whose marks satisfy Theorem 3 c. The marks at K_{G, rC_p + j} are r!p^r·(C(m, r) + δ_r)·(f)_j, and the mark at the trivial subgroup is (q)_k. Since ν(G, ∅) = 1 forces δ_0 = 0, the correspondence is a bijection.
- **m ≤ 1 implies uniqueness.** Suppose δ ≠ 0, and let r* be the least r with δ_r ≠ 0.
  - At level r*p, s = δ_{r*}, so p divides δ_{r*}. Since δ_{r*} ≥ −C(m, r*) ≥ −1, this forces δ_{r*} ≥ p.
  - Every δ_r with r > r* ≥ 1 has r ≥ 2 > m, so δ_r ≥ 0.
  - At the top level, e_q = 0, because the only q-subset is Q and it is fixed. Since r* ≥ m, q − r*p ≤ f, so C(f, q − r*p) ≥ 1, and s_q ≥ δ_{r*}·C(f, q − r*p) ≥ p > 0. This violates (iii).
- **m ≥ 2 gives a second solution.** Take δ = (p, 0, …, 0).
  - (i) and (ii) hold, because s_k = p·C(f, k − p).
  - For (iii) we need e_{p+j} ≥ C(f, j) for 0 ≤ j ≤ f. Each set J ∪ P, with J a j-set of fixed points and P a p-subset of the mp moved points that is not an orbit, is a non-fixed (p + j)-subset. Every non-fixed orbit has p elements, so e_{p+j} ≥ C(f, j)·(C(mp, p) − m)/p.
  - Finally, C(mp, p) ≥ C(mp, 2) ≥ mp ≥ m + p, because 2 ≤ p ≤ mp − 2 and (m − 1)(p − 1) ≥ 1.

*Computational evidence (witness §C):* the count of Theorem 4, computed from (i)–(iii), equals the number of solutions found by the orbit-type search of §B in all 24 cases. Those are C_2 with f ≤ 4, m ≤ 3, q ≤ 7, and C_3 with f ≤ 2, m ≤ 2, q ≤ 7. For example, C_2 with m = 2, f = 0 has 4 solutions; m = 3, f = 0 has 64; m = 3, f = 1 has 121; and C_3 with m = 2, f = 0 has 7. Dropping condition (ii) changes the count for (C_2, f = 0, m = 2) from 4 to 14, which the witness detects as a mutation.

**Corollary 5 (degrees n ≤ 2; counterexamples to Conjecture 5).** *Independently proved.* In degrees n = 0 and 1 the solution is unique for every Q: G is trivial, and free S_k-sets of a given size are isomorphic. In degree 2, S_2 = C_2, and Q[2] has f structures fixed by the transposition and 2m moved by it. So:
- The equation determines F in degrees n ≤ 2 iff Q[2] has at most two structures that the transposition moves.
- The solutions at n = 2 depend only on Q[2] as an S_2-set.

Three natural species fail:
- **Directed graphs with loops**, Q[U] = U × U (Q = X·E + X²·E). Here Q[2] = {(a, a), (b, b)} ⊔ {(a, b), (b, a)}, two free orbits, so f = 0 and m = 2: **four solutions** (δ_1 ∈ {−2, 0, 2, 4}). They differ only at (n, k) = (2, 2), where Γ_{2,2} = 2·Bij + 2·(L₂ × L₂).
  - Bij is the S_2 × S_2-set of the two bijections V → U. It is the orbit of an injection onto {(a, a), (b, b)} or onto {(a, b), (b, a)}.
  - L₂ × L₂ is the free set of pairs (ordering of U, ordering of V).
  - The four solutions have F_{2,2} = (2 + δ)·Bij + (2 − δ/2)·(L₂ × L₂): that is, 3·(L₂ × L₂), Γ, 4·Bij + (L₂ × L₂), or 6·Bij. With F = Γ in every other degree, each is a species with (1 + Y)·∂_Y F ≅ Q × F and F(X, 0) ≅ E(X).
- **Q = 2X²**, which has the same S_2-set Q[2]: the same four solutions.
- **Q = L·L = L′** (pairs of lists): Q[2] has three free orbits, so **64 solutions**.

*Computational evidence (witness §A):* for Q = 2X², the solution with F_{2,2} = 3·(L₂ × L₂) was built as explicit sets, together with Γ. Both sides of (E_k) were compared by fixed-point counts at every subgroup of S_2 × S_k (2, 2, 5, 16 and 98 subgroups for k = 0, …, 4), with F_{2,5} = ∅. All marks agree for both families. The diagonal swap fixes 0 points of F_{2,2} and 4 of Γ_{2,2}, so F ≇ Γ. A replacement of the same size with vertex relabelling ignored fails the equation and is detected. The search of §B finds exactly 4, 4 and 64 solutions for U × U, 2X² and L·L at n = 2.

## 4. Inducing from a subgroup

**Theorem 6 (induction).** *Independently proved.* Let H ≤ G, and let F^H be a solution for (H, Res_H Q). Define, in the Burnside ring of G × S_k,

X_k = Γ_k + Ind^{G×S_k}_{H×S_k}(F^H_k − Res Γ_k).

If every X_k is the class of an actual G × S_k-set, then (X_k) is a solution for (G, Q).

*Proof.*
- Γ solves the equation, and D_k = Ind(F^H_k − Res Γ_k) satisfies the homogeneous equation Res D_{k+1} = D_k·(Q − [k]) with D_0 = 0:
  - Ind^{G×S_{k+1}}_{H×S_{k+1}} Y ≅ G ×_H Y, with S_{k+1} acting on Y. Restricting to S_k gives G ×_H Res Y (Mackey with one double coset, since (H × S_{k+1})(G × S_k) = G × S_{k+1}).
  - (G ×_H Y) × Z ≅ G ×_H (Y × Res Z) via ([g, y], z) ↦ [g, (y, g⁻¹z)] (Frobenius).
- The equation is linear in the Burnside ring. So X satisfies it as virtual sets, and therefore as sets whenever the X_k are sets.

**Example (simple digraphs, n = 3).** *Independently proved.* Take Q[U] = ordered pairs of distinct points (arcs) and n = 3. S_3 acts freely on the 6 arcs.
- **The subgroup.** For H = ⟨(ab)⟩, the arcs form three free H-orbits, so f = 0 and m = 3. Theorem 4 gives the H-solution δ_1 = −2, allowed since C(3, 1) = 3 ≥ 2. It replaces two orbits of type (H, regular) at k = 2 by one free orbit.
- **Γ at k = 2.** Γ_{3,2} has three orbits of type (H, regular) and one free orbit (6 points each and 12 points; total 30 = 6·5):
  - labelled 2-cycles {ab, ba};
  - out-stars {ab, ac};
  - in-stars {ba, ca};
  - and, as the free orbit, the paths {ab, bc}.
- **The induced solution.** The induced X_2 is one (H, regular) orbit plus two free orbits, an actual set. So the species of simple digraphs with labelled arcs is not determined by Knuth's equation and E(X) at n = 3.
- **The other direction.** δ_1 = +2 gives X_2 = five (H, regular) orbits and no free orbit.

*Computational evidence (witness §B):* the search finds 36 solutions for arcs at n = 3, and the induced X of this example is among them. The non-Γ solutions differ from Γ at levels 2, 3 and 4. At level 3 they trade orbits of type (C_3, regular) against free orbits, as Theorem 4 does for C_3, where the arcs form two free orbits.

Theorem 6 needs room in Γ. Each induced orbit (G × S_k)/K_{H,A} that D_k removes must occur in Γ_k: a G-orbit of k-subsets of Q whose stabiliser is exactly a conjugate of H. *Observed, not proved:* for Q = ℘[2] and n ≥ 4, the subsets that the C_2-alternatives need are small edge sets, and their stabilisers in S_n are larger than an involution, since vertices outside them can be permuted. This is one reason the graph case resists the construction. The §5 search shows that no other mechanism produces a second solution at n = 4.

## 5. Knuth's simple graphs

*Computational evidence (witness §B):* the orbit-type search uses free S_k-sets only, which Proposition 1 justifies. Its marks come from double cosets, not from the formulas of Theorem 3. It finds exactly one solution, Γ, in each of these cases:
- Q = ℘[2] for n = 2, 3 and **4** (q = 6; partial families 1, 2, 1, 10, 1, 1, 1 at k = 1, …, 7; about 10 s);
- X·E for n = 2, 3, E for n = 3, ℘ for n = 2, and ordered pairs for n = 2.

This reproduces every uniqueness verdict of the drawn-on search for these cases and adds n = 4 for graphs. Every solution found has the forced sizes and an empty top level.

The n = 4 search shows non-Γ families at intermediate levels: 2 at k = 2 and 10 at k = 4. All of them die before k = 7. *By Theorem 4:* restricted to H = ⟨(12)(34)⟩ or to H = ⟨(12)⟩, ℘[2][4] has f = 2 and m = 2, so each such H alone admits 6 solutions. The full S_4 admits only Γ.

**Conjecture 7.** For Q = ℘[2], and for every n, Γ_{1+Y,℘[2]} is the only species F with (1 + Y)·∂_Y F ≅ ℘[2] × F and F(X, 0) ≅ E(X). In other words, Knuth's equation i characterises the species of simple graphs with labelled edges. Evidence: n ≤ 4 by exhaustive search. Corollary 5 and the digraph example show that the statement fails for general Q, so any proof must use the shape of ℘[2]. *Not run:* n = 5 (q = 10) exceeds this search's budget. **Refuted at n = 5: see §8.**

## 6. What is preserved and forgotten

- The non-Γ solutions agree with Γ at every symmetry that fixes an edge label (Theorem 3). In particular they have the same sizes and the same labelled series (Proposition 1).
- They differ only in how vertex symmetries permute the edge labels when no label is fixed. For digraphs with loops at n = 2, Γ_{2,2} has two orbits on which the vertex swap and the edge swap act together, and F_{2,2} = 3·(L₂ × L₂) has none.
- The difference is visible in the associated series. *Independently proved:* at (n, k) = (2, 2) the pair (swap, swap) fixes 0 points of F_{2,2} and 4 of Γ_{2,2}, so the cycle indices differ at the monomial x₂y₂. The type counts also differ: F_{2,2} has 3 orbits and Γ_{2,2} has 4. Both cycle indices satisfy the cycle-index form of the equation, (1 + y₁)·∂Z/∂y₁ = Z_Q ⊙ Z (Hadamard product in the x-variables), with the same initial condition. So that equation does not determine Z either.

## 7. Open

- Conjecture 7 is refuted at n = 5 (§8) and in every degree n ≥ 6 (§9, Theorem 12), so uniqueness holds exactly for n ≤ 4. Still open: the number of solutions for n ≥ 6 (at least 991 298 at n = 6, §10; Corollary 14 gives a lower bound), and a classification of the solutions that change visible marks (§10 classifies the invisible ones at n = 6).
- A criterion for general G = S_n in terms of the action on Q[n], extending Theorem 4. Theorem 6 gives a sufficient condition for non-uniqueness. Whether every non-Γ solution is induced from a cyclic subgroup, as in the examples here, is `unknown`.
- The same analysis for (1 + Y) replaced by L, C or S, and for the multigraph equation (E), whose solutions need not be free in S_k ([graph-edge-equations](graph-edge-equations.md) Theorem 3).
- What Janson–Knuth–Łuczak–Pittel and bll-1998 say about uniqueness: `unknown`.

## 8. Twists at edge-free symmetry: Conjecture 7 fails at n = 5

Call a mark of F_k at a graph subgroup K_{L,A} *invisible* if f_L = 0 (L fixes no structure of Q) and fix_L(A) = 0 (no label is fixed). By Theorem 3 a, the equation passes ν(L, A) upward multiplied by (f_L)_j, which is 0 for j ≥ 1. So it never sees an invisible mark.

**Proposition 8 (twisting).** *Independently proved.* Let F be a solution, k ≥ 1, and D a virtual G × S_k-set whose marks vanish at every subgroup of G × S_k except invisible graph subgroups. If F_k + D is an actual set, then F′, equal to F except F′_k = F_k + D, is a solution.

*Proof.*
- F′_k has the marks of F_k at every subgroup meeting 1 × S_k non-trivially, namely 0, so it is free in S_k.
- Lemma 2 at level k − 1 reads N_k(L, A + 1) = N_{k−1}(L, A)·(f_L − fix_L(A)). The pair (L, A + 1) has a fixed label, so D's mark there is 0 and both sides are unchanged.
- Lemma 2 at level k reads N_{k+1}(L, A + 1) = N_k(L, A)·(f_L − fix_L(A)). If (L, A) is invisible the factor is 0 − 0 = 0, so the right side is 0 for F and for F′. Otherwise D's mark at (L, A) is 0. Either way the equation is unchanged.
- No other equation involves F_k.

For Q = ℘[2], f_L = 0 means that L fixes no 2-subset of [n]: L has at most one fixed vertex and no orbit of size 2. In S₄ such subgroups exist (⟨(1234)⟩, the normal Klein group, ⟨(123)⟩), but the n = 4 search of §5 shows that positivity leaves no room there.

**Theorem 9 (a counterexample at n = 5).** *Independently proved.* Let G = S₅ act on the ten edges of K₅. Put
- t = (23)(45) and P = the graph subgroup of ⟨t⟩ acting freely on [4];
- c = (2345) and K = the graph subgroup of ⟨c⟩ acting regularly on [4], generated by (c, ρ) with ρ a 4-cycle.

Then F_{5,4} = Γ_{5,4} − (G × S₄)/P + 2·(G × S₄)/K, with F = Γ in every other degree (n, k), is a species satisfying (1 + Y)·∂_Y F ≅ ℘[2] × F and F(X, 0) ≅ E(X), and F ≇ Γ.

*Proof.*
- **Room.** The path 4–2–1–3–5 has edges 24, 12, 13, 35, and its stabiliser in S₅ is ⟨t⟩, which swaps 24 ↔ 35 and 12 ↔ 13 and so fixes no edge of the path. Its labelled copies form one orbit (G × S₄)/P of 60·24 = 1 440 points in Γ_{5,4}. So F_{5,4} is an actual set.
- **The marks of D = 2·(G × S₄)/K − (G × S₄)/P.** A transitive set (G × S₄)/J has non-zero marks only at subgroups conjugate into J. The subgroups of K are 1, its subgroup of order 2, and K. The subgroup of order 2 is generated by (c², ρ²): c² = (24)(35) is conjugate to t, and ρ² acts freely on [4], so it is conjugate to P.
  - At 1: 2·(120·24/4) − 120·24/2 = 0.
  - At P: (g, σ) normalises P iff g centralises t and σ centralises τ, the fixed-point-free involution by which t acts on the labels. So |N(P)| = |C_{S₅}(t)|·|C_{S₄}(τ)| = 8·8 = 64. The mark of (G × S₄)/P at P is |N(P)|/|P| = 32. The mark of (G × S₄)/K at P counts the x with x⁻¹Px ≤ K, divided by |K|. Such an x conjugates P onto the order-2 subgroup of K, so there are |N(P)| = 64 of them and the mark is 64/4 = 16. Hence D's mark at P is 2·16 − 32 = 0.
  - At K: |N(K)| = |N_{S₅}(⟨c⟩)|·|C_{S₄}(ρ)| = 8·4 = 32, so D's mark there is 2·32/4 = 16.
- **Invisibility.** ⟨c⟩ fixes vertex 1 only. Its orbits on edges are the star {12, 13, 14, 15}, the 4-cycle {23, 34, 45, 25} and the diagonals {24, 35}, so it fixes no edge: f = 0. It acts regularly on the labels, so fix(A) = 0.
- Proposition 8 applies with k = 4. F_{5,4} has mark 16 more than Γ_{5,4} at K, so F ≇ Γ.

**Corollary 10 (what the series see).** *Independently proved.* F and Γ have the same labelled series. In degree (5, 4) F has one more type than Γ. Their cycle indices differ by exactly x₁x₄y₄.

*Proof.* Sizes are unchanged and the orbit count goes up by 2 − 1. K is cyclic, so a pair (g, σ) fixes as many points as the subgroup it generates. A pair generates a conjugate of K iff g is a 4-cycle of [5] and σ a 4-cycle of [4]: 30·6 = 180 pairs. All other cyclic subgroups have D-mark 0. So Z_F − Z_Γ = 180·16/(5!·4!)·x₁x₄y₄ = x₁x₄y₄.

So Knuth's equation i, with the initial condition, does not characterise the species of simple graphs with labelled edges, nor its cycle index.

*Computational evidence ([explicit.py](../../research/enrichment-and-transport/graph-equation-n5/explicit.py), standard library, independent of the theory and of the search).* F_{5,3}, F_{5,4}, F_{5,5} were built as explicit sets of 720, 5 040 and 30 240 points. Every set is free in S_k. Both sides of E_3 and E_4 have equal fixed-point counts at every homomorphism L → S_k up to conjugacy in S_k, for each of the 19 subgroup classes L of S₅ (48 and 92 tests). F_{5,4} has 24 points fixed by K against Γ_{5,4}'s 8. Z_F − Z_Γ = x₁x₄y₄, computed by fixed points over every pair of cycle types. Γ passes the same checks at E_2, E_3, E_4. Two mutations fail as they should: one copy of (G × S₄)/K with the paths kept fails E_3, and two copies with the paths kept fail E_4.

**Census at n = 5.** *Computational evidence ([solve.py](../../research/enrichment-and-transport/graph-equation-n5/solve.py), [classify.py](../../research/enrichment-and-transport/graph-equation-n5/classify.py)).* The equations (E_k) are written directly in orbit-type counts. Res of (L, A′) is the sum, over the L-orbits a of A′, of (L_a, Res A′ − a); (L, A) × [k] and Q × (L, A) are the same sums over the L-orbits of A and of Q, with nothing removed. An exact integer solver (CP-SAT) enumerates the solutions. The search reproduces every count of §§3–5: 1 for ℘[2] at n ≤ 4, 4 for U × U and 2X², 64 for L·L, 36 for arcs at n = 3. For ℘[2] at n = 5 it finds **26 solutions**:
- 8 of them, Γ included, differ from Γ only at invisible marks. They are generated by three independent twists, at k = 4 (Theorem 9), at k = 5 (the bull, stabiliser ⟨t⟩, traded for one more pentagon orbit with D₁₀ symmetry and two orbits on which ⟨(12345)⟩ rotates the labels), and at k = 6 (the house, the complement of P₅, traded for two orbits on which ⟨(2345)⟩ moves the six labels in orbits of sizes 4 and 2). The 2 × 2 × 2 combinations all occur.
- The other 18 also change ν at ⟨t⟩ acting freely on four labels, by +32 or +64. The change passes to k = 5 and 6 through the factors (2)₁ and (2)₂, since t fixes the two edges 23 and 45, and vanishes from k = 7 on. These are the cyclic alternatives of Theorem 4 for ⟨t⟩ (f = 2, m = 4). At n = 4 they died; at n = 5 invisible changes at k = 4, 5, 6 absorb them.

**n = 6.** *Computational evidence ([twist.py](../../research/enrichment-and-transport/graph-equation-n5/twist.py), [n6.py](../../research/enrichment-and-transport/graph-equation-n5/n6.py)).* Uniqueness fails again. The k = 5 twist carries over unchanged: the bull on {1, …, 5} with vertex 6 isolated is traded for one more pentagon orbit and two orbits on which ⟨(12345)⟩ rotates the labels. ⟨(12345)⟩ fixes only vertex 6, so it still fixes no edge. Its two sides of (E_4) and (E_5) agree in orbit-type counts. The k = 4 and k = 6 twists do not carry over, as Proposition 8 predicts: ⟨(2345)⟩ now fixes vertices 1 and 6 and so the edge 16, and (E_k) fails in two orbit types. The exact search over all 15 levels (56 subgroup classes; up to 41 285 orbit types per level) also finds a solution other than Γ, and its enumeration found 9 558 solutions before its 25-minute budget ran out, so the count at n = 6 is at least 9 558 and is otherwise `unknown`. *Raised to at least 991 298 in §10.* The pattern suggests that a twist with a fixed-edge-free symmetry exists for every n ≥ 5, but this is not proved: with more isolated vertices the symmetric group on them enters the stabilisers, and with exactly two it fixes their edge. *Settled in §9* by a different twist, which removes a free orbit instead of carrying §8's twists over.

## 9. Every degree n ≥ 5: twisting against an asymmetric graph

§8's twists remove an orbit with a non-trivial stabiliser and need a symmetry containing it. A simpler twist removes a **free** orbit, if there is one.

**Proposition 11 (prime twist).** *Independently proved.* Let G act on Q, and let F be a solution. Let L = ⟨c⟩ ≤ G have prime order p with f_L = 0. Let p divide k, let A be the free L-set of size k, and K = K_{L,A}. Suppose F_k contains at least m free orbits (G × S_k)/1. Then F′, equal to F except

F′_k = F_k + m·(p·(G × S_k)/K − (G × S_k)/1),

is a solution, and F′ ≇ F when m ≥ 1.

*Proof.*
- The mark of a transitive set (G × S_k)/J at a subgroup J′ is the number of x with x⁻¹J′x ≤ J, divided by |J|.
- Let D = p·(G × S_k)/K − (G × S_k)/1. At J′ = 1 its mark is p·|G × S_k|/p − |G × S_k| = 0.
- At J′ ≠ 1 the free orbit has mark 0, and (G × S_k)/K has a non-zero mark only if J′ is conjugate into K. K has prime order, so J′ is a conjugate of K. There D has mark p·|N(K)|/p = |N(K)|.
- K is an invisible graph subgroup: f_L = 0 and L fixes no label, because it acts freely on A. Invisibility is invariant under conjugation.
- F_k + m·D is an actual set, because m free orbits are removed from a set that contains them.
- Proposition 8 applies. The mark of F′_k at K exceeds that of F_k by m·|N(K)|, so F′ ≇ F.

For Γ, the free orbits of Γ_k are the orbits of labellings of the k-subsets S of Q with trivial setwise stabiliser in G: (g, σ) fixes an injection β iff g stabilises S = β([k]) and σ = β⁻¹gβ, so Stab(β) ≅ Stab_G(S). For Q = ℘[2], f_L = 0 means that c fixes no 2-subset of [n], and a k-subset with trivial stabiliser is an **asymmetric graph** with k edges: a graph on [n] whose only automorphism, as a permutation of all n vertices, is the identity. In particular it has at most one isolated vertex.

**Theorem 12 (uniqueness fails in every degree n ≥ 6).** *Independently proved.* For Q = ℘[2] and every n ≥ 6 there is a species F ≇ Γ, equal to Γ outside degree n, with (1 + Y)·∂_Y F ≅ ℘[2] × F and F(X, 0) ≅ E(X). Explicitly:
- **(A) n has an odd prime factor p.** Let c be a product of n/p disjoint p-cycles, k = n, and T_n the triangle abc with a pendant edge at a and a pendant path of n − 4 edges at b.
- **(B) n = 2^a ≥ 8.** Let p be an odd prime factor of n − 1, c a product of (n − 1)/p disjoint p-cycles fixing one vertex, k = n − 1, and S_n the spider (a tree with one vertex of degree 3) with legs of 1, 2 and n − 4 edges.

Then F_{n,k} = Γ_{n,k} − [labelled copies of the graph] + p·(S_n × S_k)/K, with K the graph of ⟨c⟩ acting freely on the k labels.

*Proof.*
- **c fixes no edge.** A permutation fixes the 2-subset {u, v} iff it fixes u and v or swaps them. c has at most one fixed vertex and no 2-cycle, since p is odd. So f_{⟨c⟩} = 0, and ⟨c⟩ has prime order p, with p | k.
- **T_n is asymmetric (n ≥ 6).** T_n is connected with n vertices and n edges, so the triangle is its only cycle, and every automorphism permutes {a, b, c}. c has degree 2 and a, b degree 3, so c is fixed. Removing the triangle's edges leaves a path of 1 edge at a and of n − 4 ≥ 2 edges at b, so a and b are not exchanged. An automorphism fixing a vertex of a pendant path fixes the path pointwise. T_n has no isolated vertex.
- **S_n is asymmetric (n ≥ 7).** Its centre is its only vertex of degree 3 and is fixed. The legs have distinct lengths 1, 2 and n − 4 ≥ 3, so each is mapped to itself, and then fixed pointwise. S_n has n − 1 edges and no isolated vertex.
- Every n ≥ 6 is covered: if n has no odd prime factor it is a power of 2, at least 8, and n − 1 is odd and at least 7.
- So Γ_{n,k} contains a free orbit, and Proposition 11 with F = Γ and m = 1 gives F.

**Corollary 13 (the exact range of Conjecture 7, and what the series see).** *Independently proved, except where marked.*
- With Theorem 9 and §5: Γ_{1+Y,℘[2]} is the only solution in degree n iff n ≤ 4. The failure for n ≥ 5 is proved. Uniqueness is proved for n ≤ 2 (Corollary 5: the transposition moves no structure of ℘[2][2]) and is *computational evidence* for n = 3, 4 (§5's search, reproduced by §8's solver). The degree-n component is determined by the equation for n ≤ 4 and not for any n ≥ 5. Since the equation decouples in n, the species solutions are exactly the families choosing, independently in each degree n ≥ 5, one of the degree-n solutions.
- F of Theorem 12 has the labelled series of Γ, (p − 1) more types in degree (n, k), and cycle index Z_F = Z_Γ + (p − 1)·x₁^{n mod p}·x_p^{⌊n/p⌋}·y_p^{k/p}. *Proof.* A transitive set with stabiliser J has cycle index (1/|J|)·Σ_{h∈J} of the monomial of h. So Z(p·(S_n × S_k)/K) − Z(free) = p·(1/p)·(x₁^n y₁^k + (p − 1)·x₁^{n mod p} x_p^{⌊n/p⌋} y_p^{k/p}) − x₁^n y₁^k. For n = 5 there is no asymmetric graph at all (T₅ has the swap of a and b), which is why §8's twists are of another kind.

**Corollary 14 (many solutions).** *Independently proved.* Let a_{n,k} be the number of unlabelled asymmetric graphs on n vertices with k edges, and call k *admissible* if some odd prime p with n ≡ 0 or 1 (mod p) divides k. Then the number of solutions in degree n is at least ∏ over admissible k of (1 + a_{n,k}).
- *Proof.* At each admissible k, Proposition 11 with m = 0, 1, …, a_{n,k} gives solutions distinguished by their mark at K. Proposition 8 applies to any solution, so changes at different levels combine.
- In case A the triangles with pendant paths of i and n − 3 − i edges at a and b, 1 ≤ i < (n − 3)/2, are asymmetric (the argument for T_n) and pairwise non-isomorphic (the pair of path lengths is an invariant), so a_{n,n} ≥ ⌊(n − 4)/2⌋. In case B the spiders with three distinct leg lengths summing to n − 1 are asymmetric and pairwise non-isomorphic. So the number of solutions in degree n is unbounded as n → ∞.
- At n = 6, admissible k are multiples of 3 (p = 3) or 5 (p = 5, 6 ≡ 1). Asymmetric graphs on 6 vertices exist with 6 and 9 edges (T₆ and its complement), one each by the search below. So prime twists give at least 4 solutions; with §8's independent bull twist at k = 5, at least 8. The search of §8 found at least 9 558. Which mechanisms produce the rest (presumably cyclic alternatives, as at n = 5) is `unknown`. *§10: 6 400 solutions are invisible-only, at least 991 298 in all.*

*Computational evidence ([check_n6.py](../../research/enrichment-and-transport/graph-equation-all-degrees/check_n6.py)), independent of Propositions 8 and 11.* At n = 6 the twist of Theorem 12, with c = (123)(456), is tested in the orbit-type calculus of §8 over all 56 subgroup classes of S₆: removing the one free orbit of Γ_{6,6} (T₆) or of Γ_{6,9} (its complement) and adding three orbits of type (⟨c⟩, free) leaves no residual in (E_{k−1}) or (E_k) and gives an actual set: two solutions. The same trade at k = 3, 12, 15, and with c = (12345) at k = 5, 10, also leaves no residual, as Proposition 8 predicts, but is not an actual set, because Γ has no free orbit there; trading two free orbits fails for the same reason. Two controls fail the equation: two copies instead of three (residuals in both equations), and c = (123), which fixes the edges 45, 46, 56 (residual in (E_k)). 11 cases, PASS, about 4.5 minutes. *Hypotheses up to n = 40 ([construct.py](../../research/enrichment-and-transport/graph-equation-all-degrees/construct.py), standard library):* for every 6 ≤ n ≤ 40, c has order p and fixes no 2-subset, the graph uses every vertex, has k ≡ 0 (mod p) edges and exactly one automorphism (exhaustive search); the cycle-index coefficient p − 1 is recounted over pairs; the families of Corollary 14 are asymmetric and pairwise non-isomorphic for n ≤ 20. Two mutations (T₅, and the spider with legs 1, 2, 2) are found symmetric. For n ≥ 7 the conclusion rests on the proof; no full computation of the equation was run there, since the orbit-type calculus needs every subgroup of S_n.

**Relation to §4.** The twist of Theorem 12 is Ind_K of the virtual K-set p·K/K − K/1. Whether it, or §8's twists, are induced in the sense of Theorem 6 from a proper subgroup H × S_k is not settled here; the question of §7 whether every non-Γ solution is induced from a cyclic subgroup stays `unknown`.

## 10. The census at n = 6

Write t_k = (P − D)F_k for the right side of (E_k) in orbit-type counts, as in §8's census, so that (E_k) reads R·F_{k+1} = t_k, with R the restriction. Call (t_0, …, t_q) the *state path* of a solution.

**Proposition 15 (solutions by state path).** *Independently proved.* The solutions with a given state path are exactly the families with F_k ∈ Φ_k = {free G × S_k-sets X : R·X = t_{k−1}, (P − D)X = t_k} for each k ≥ 1, chosen independently, so their number is ∏_k |Φ_k|. Two solutions have the same state path iff their marks agree at every pair (L, A) with f_L ≠ fix_L(A); in particular the solutions with Γ's state path are those that differ from Γ only at invisible marks.
- *Proof.* (E_k) involves F_{k+1} only through R·F_{k+1} and F_k only through t_k, so once the t_k are fixed the conditions on different F_k are separate, which gives the product.
- The mark of Q × F_k at K_{L,A} is f_L·N_k(L, A) and that of F_k × [k] is fix_L(A)·N_k(L, A), so t_k has mark (f_L − fix_L(A))·N_k(L, A) there. A virtual set free in S_k is determined by its marks at graph subgroups. Hence two solutions have the same state path iff their marks agree wherever f_L ≠ fix_L(A).
- If they do, they agree at every pair except the invisible ones. A fixed-point-free pair with f_L ≠ 0 is covered directly. For A = A₀ + j with A₀ fixed-point-free and j ≥ 1, Lemma 2 applied j times gives N_k(L, A) = N_{k−j}(L, A₀)·(f_L)_j: if f_L ≠ 0 the right side is already equal, and if f_L = 0 it is 0 for both. Conversely, agreement outside the invisible pairs gives equal states, since invisible pairs enter t_k with the factor 0.

**Census.** *Computational evidence ([graph-equation-n6-count](../../research/enrichment-and-transport/graph-equation-n6-count/); orbit-type calculus of §8; exhaustive single-level enumerations).*
- **Invisible-only solutions: exactly 6 400 = 5 · 16 · 16 · 5**, with Γ's state path, at k = 5, 6, 9, 10 and Γ elsewhere. Per-level counts by an exact integer solver; levels other than 6 reproduced by an independent standard-library search. The same method gives 8 at n = 5, §8's 2 × 2 × 2.
  - k = 6: the solutions are Γ + aα + bβ + pπ with −1 ≤ a ≤ 2, 0 ≤ b ≤ 1, p ≤ 1 and a + b + 3p ≥ 0, sixteen points. π is Theorem 12's prime twist (T₆'s free orbit for three orbits of ⟨(123)(456)⟩). α trades one orbit with stabiliser of the class of ⟨(12)(45)⟩ (f = 3; two fixed labels and two label pairs) for one orbit with stabiliser the diagonal S₃ ⟨(123)(456), (12)(45)⟩ (f = 0; two label orbits of size 3) and one of ⟨(123)(456)⟩. β is the same with ⟨(14)(26)(35)⟩ and ⟨(123)(456), (14)(26)(35)⟩. The bounds are Γ's orbit counts of these types.
  - k = 9: the same shape, sixteen points, with π against the complement of T₆.
  - k = 5 and k = 10: five points each, {0, γ, 2γ, τ, τ + γ}. γ is §8's bull twist. τ removes the orbit of the star K_{1,5} (stabiliser S₅ fixing a vertex, f = 0) and changes eight further orbit types; it is a twist of none of the kinds in §8 or §9, and the graphs it involves beyond the star were not identified.
- **Other state paths.** An integer solver on all 16 levels at once, with a nogood per found state path, found 49 distinct paths in about six minutes before it was stopped; each was counted exactly by Proposition 15. **So there are at least 991 298 solutions at n = 6.** Every path found differs from Γ's on a contiguous block of levels inside 3–11, the n = 6 analogue of §8's cyclic alternatives. At least 316 distinct states occur at level 4 alone, and their enumeration was still rising, so the exact total is **`unknown`**. At n = 5 the same method finds 3 paths, Γ's (8 solutions) and two of 9 each, which is §8's 8 + 18.
- A direct transfer along the levels, standard library, reproduces every earlier count (26 at n = 5) but at n = 6 cannot pass level 6: one input state already has over 445 000 distinct next states, most of which die at level 7.

