# When does the edge-derivative equation determine its species?

- **id:** `graph-equation-uniqueness`
- **kind:** law (a structure theorem for the solutions of (1 + Y)·∂_Y F ≅ Q × F with F(X, 0) ≅ E(X), a complete answer for prime cyclic symmetry and so for degrees n ≤ 2, an induction principle, and counterexamples to [graph-edge-equations](graph-edge-equations.md) Conjecture 5)
- **notation:** as in [graph-edge-equations](graph-edge-equations.md): X the vertex sort (U, |U| = n), Y the edge sort (V, |V| = k); Q a species in X; Q × F the Cartesian product in the vertex sort; Γ = Γ_{1+Y,Q}, so Γ[U, V] is the set of injections V → Q[U]. Fix n and write G = S_n and Q for the S_n-set Q[n], with q = |Q|. For a subgroup L ≤ G, f_L = |Q^L| is the number of points of Q fixed by L. For an L-set A, fix_L(A) is its number of L-fixed points, A + j adds j fixed points, and A is *fixed-point-free* (fpf) if fix_L(A) = 0. (f)_j = f(f − 1)⋯(f − j + 1). C_p is the cyclic group of prime order p; for a C_p-set Q, f counts fixed points and m free orbits, so q = f + mp.
- **standing:** mixed, marked on each assertion. Lemma 2, Theorems 3, 4, 6 and Corollary 5 are independently proved. The searches of §5 are computational evidence. Finite checks in [witness.py](../../research/enrichment-and-transport/graph-equation-uniqueness/witness.py): 1 530 checks, 0 failures, about 30 s; three mutations, all detected. No second reader.
- **statement:** (1) Every solution is determined by finitely many integers, its marks at the pairs (L, A) with A fixed-point-free. The equation propagates them to every other pair and constrains them only through integrality and positivity (Theorem 3). (2) For a prime cyclic group the solutions are counted exactly, and Γ is the only one iff Q has at most one free orbit (Theorem 4). (3) So Conjecture 5 holds in degrees n ≤ 2 iff Q[2] contains at most two structures that the transposition moves (Corollary 5). It is **false** in general: digraphs with loops (Q[U] = U × U) have four solutions at n = 2, and Q = L·L has 64. (4) A non-Γ solution for a subgroup induces one for S_n whenever Γ has enough orbits to absorb it (Theorem 6). Simple digraphs without loops (Q = ordered pairs of distinct points) have 36 solutions at n = 3. (5) Knuth's simple graphs (Q = ℘[2]) remain unique for n ≤ 4, and n = 4 is new here. Uniqueness for ℘[2] is restated as Conjecture 7.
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

**Conjecture 7.** For Q = ℘[2], and for every n, Γ_{1+Y,℘[2]} is the only species F with (1 + Y)·∂_Y F ≅ ℘[2] × F and F(X, 0) ≅ E(X). In other words, Knuth's equation i characterises the species of simple graphs with labelled edges. Evidence: n ≤ 4 by exhaustive search. Corollary 5 and the digraph example show that the statement fails for general Q, so any proof must use the shape of ℘[2]. *Not run:* n = 5 (q = 10) exceeds this search's budget.

## 6. What is preserved and forgotten

- The non-Γ solutions agree with Γ at every symmetry that fixes an edge label (Theorem 3). In particular they have the same sizes and the same labelled series (Proposition 1).
- They differ only in how vertex symmetries permute the edge labels when no label is fixed. For digraphs with loops at n = 2, Γ_{2,2} has two orbits on which the vertex swap and the edge swap act together, and F_{2,2} = 3·(L₂ × L₂) has none.
- The difference is visible in the associated series. *Independently proved:* at (n, k) = (2, 2) the pair (swap, swap) fixes 0 points of F_{2,2} and 4 of Γ_{2,2}, so the cycle indices differ at the monomial x₂y₂. The type counts also differ: F_{2,2} has 3 orbits and Γ_{2,2} has 4. Both cycle indices satisfy the cycle-index form of the equation, (1 + y₁)·∂Z/∂y₁ = Z_Q ⊙ Z (Hadamard product in the x-variables), with the same initial condition. So that equation does not determine Z either.

## 7. Open

- Conjecture 7 (℘[2]) for n ≥ 5, and a structural reason for it.
- A criterion for general G = S_n in terms of the action on Q[n], extending Theorem 4. Theorem 6 gives a sufficient condition for non-uniqueness. Whether every non-Γ solution is induced from a cyclic subgroup, as in the examples here, is `unknown`.
- The same analysis for (1 + Y) replaced by L, C or S, and for the multigraph equation (E), whose solutions need not be free in S_k ([graph-edge-equations](graph-edge-equations.md) Theorem 3).
- What Janson–Knuth–Łuczak–Pittel and bll-1998 say about uniqueness: `unknown`.
