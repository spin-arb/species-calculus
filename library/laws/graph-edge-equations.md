# Do Knuth's graph equations characterise the graph species?

- **id:** `graph-edge-equations`
- **kind:** law (a uniqueness question for the edge-derivative equations of [site-pointing](site-pointing.md): a counterexample for multigraphs, forced structure and a conjecture for simple graphs, and two small consequences of the law)
- **notation:** as in [site-pointing](site-pointing.md): two-sort species in X (vertices, U) and Y (edges, V); Γ_{R,Q}[U, V] the functions f : V → Q[U] with an R-structure on every fibre, empty fibres included; Q × G the Cartesian product in the vertex sort, a structure (p, g) with p ∈ Q[U] and g ∈ G[U, V] (site-pointing's Q ×_X G); ℘[2] = E₂·E; q_n = |Q[n]|. For a fixed n, F_{n,k} is the S_n × S_k-set F[[n], [k]], and a subgroup K ≤ S_n × S_k is embedded in S_n × S_{k+1} fixing the new point. fix_Q(K) and fix_V(K) count the points of Q[n] and of [k] fixed by every element of K. Q^{×k} is the k-fold Cartesian power of Q, with Q^{×0} = E.
- **standing:** mixed, marked on each assertion. Theorem 3 and Proposition 4 are independently proved; uniqueness for simple graphs is computational evidence and a conjecture. Finite checks in [witness.py](../../research/structural-identities/graph-edge-equations/witness.py): 390 236 checks, 0 failures, about 50 s; four named mutations, all detected. No second reader.
- **statement:** The law R(Y)·∂_YΓ_{R,Q} ≅ R′(Y)·(Q × Γ_{R,Q}) is [site-pointing](site-pointing.md) Theorem 1; with Q = ℘[2] it is `bll-2013` Ex. 3.30 a, and site-pointing Corollary 6 gives Ex. 3.30 b. This record asks whether the equations, with the initial condition F(X, 0) ≅ E(X) (no edges, one structure), determine their solution. (1) **Multigraphs: no.** ∂_Y F ≅ Q × F with F(X, 0) ≅ E(X) has the solution Σ_k Q^{×k}(X)·E_k(Y) besides Γmult-type Γ_{E,Q}; the two coincide iff q_n ≤ 1 for all n, so for Q = ℘[2] (Knuth's ii) they differ from n = 3. (2) **Simple graphs: forced structure.** Any solution of (1 + Y)·∂_Y F ≅ Q × F with F(X, 0) ≅ E(X) has the sizes of Γ_{1+Y,Q}, a free action of the edge relabellings, the top component Inj([q_n], Q[n]), and Γ's marks wherever fix_Q − fix_V ∉ [0, q_n − k − 1]. (3) **Conjecture:** Γ_{1+Y,Q} is the only solution; an exhaustive Burnside search agrees for ℘[2] with n ≤ 3 and four other Q. *Refuted for general Q* in [graph-equation-uniqueness](graph-equation-uniqueness.md) (directed graphs with loops at n = 2, simple digraphs at n = 3); for ℘[2] it holds exactly in degrees n ≤ 4 (search) and fails in every degree n ≥ 5 (graph-equation-uniqueness §8, §9). (4) Two consequences of the law: if R′ ≅ K·R then ∂_YΓ_{R,Q} ≅ K(Y)·(Q × Γ_{R,Q}); and with Q = X·E the law gives Ex. 3.14 b iv's consequence X·∂_X Bij ≅ Y·∂_Y Bij as well as b i, ii (the last two noted in site-pointing §2).
- **hypotheses:** species of structures (finite sets F[U, V]). No hypothesis on R[∅] or on Q. The equations decouple in n because neither side differentiates in X.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 8 December 2026), read in extracted text, not image-checked; printed page = PDF leaf − 4: Example 3.32 (pp. 93–94); Ex. 3.14 a, b, e (pp. 103–104); Ex. 3.17 (pp. 104–105); Ex. 3.29 (pp. 107–108); Ex. 3.30 (p. 108). The source states the equations and asks for the series; it asks nothing about uniqueness, so §§1–3 answer a question raised here. Bibliography [155] (Janson, Knuth, Łuczak and Pittel, *The Birth of the Giant Component*, 1993) is not admitted and was not read; whether it discusses uniqueness is `unknown`. `bll-1998` was not read (no freely available copy): `unknown`.
- **dependencies:** [site-pointing](site-pointing.md) (Theorem 1, Proposition 5, Corollary 6: the law, the cycle index and Ex. 3.30 b; this investigation's witness re-derived and re-checked all three independently and agrees, §4); [two-sort-species](two-sort-species.md) and [two-sort-function-species](two-sort-function-species.md) (Γ, Φ, Inj, Bij; Ex. 3.14, 3.17); [cartesian-product](cartesian-product.md) (marks; the Cartesian product has marks fix_Q·m); [derivative-fixed-points](derivative-fixed-points.md) (the one-sort analogue ∂G ≅ G, where the initial condition does force E); [derivative-as-restriction](derivative-as-restriction.md) (∂_Y is restriction along S_k ⊂ S_{k+1}).

## 1. Two consequences of the law

**Corollary 1 (the factor R).** *Independently proved, from [site-pointing](site-pointing.md) Theorem 1.* If R′ ≅ K·R for a species K(Y), then ∂_Y Γ_{R,Q} ≅ K(Y)·(Q × Γ_{R,Q}). The direct map takes the hole's fibre structure, an R′-structure, to its K·R decomposition, and the R-part stays on the slot.
- R = E gives K = 1, which is Ex. 3.30 a ii without the factor E(Y), as site-pointing Corollary 2 ii also obtains directly.
- R = L gives ∂Γ_L ≅ L(Y)·(Q × Γ_L), since L′ ≅ L².
- R = S gives ∂Γ_S ≅ L(Y)·(Q × Γ_S), since S′ ≅ L·S.

When no such K exists, the factor R(Y) on the left cannot be dropped. For R = 1 + Y, a K with 1 ≅ K·(1 + Y) would need K = 1 − Y + Y² − …, which is not a species. Equation i is therefore the natural form. *Computational evidence (witness §D):* dropping R(Y) for R = L is detected.

**Corollary 2 (function species).** *Independently proved.* With Q = X·E, Q × G is X-pointing, X·∂_X G, and Γ_{E,Q}, Γ_{1+Y,Q}, Γ_{X,Q} are Φ(Y, X), Inj(Y, X), Bij(Y, X) (domain V, codomain U). The law gives ∂_YΦ(Y, X) ≅ X·∂_XΦ(Y, X) and (1 + Y)·∂_Y Inj(Y, X) ≅ X·∂_X Inj(Y, X), which after renaming X ↔ Y are `bll-2013` Ex. 3.14 b i, ii (p. 103; site-pointing §2 runs this the other way, transporting 3.14 b to 3.30). With R = X (R′ = 1) it gives Y·∂_Y Bij ≅ X·∂_X Bij, a consequence of Ex. 3.14 b iv (∂Bij/∂X = Y·Bij and ∂Bij/∂Y = X·Bij).

## 2. Do the equations characterise the graph species?

Fix U with n elements. Neither side differentiates in X, so each equation decouples into one equation per n. For each n there is a family (F_{n,k})_{k ≥ 0} of S_n × S_k-sets, with F_{n,0} = 1 when F(X, 0) = E(X). Marks are taken at subgroups K ≤ S_n × S_k, and K is embedded in S_n × S_{k+1} fixing the new point.
- Equation i says m_K(F_{k+1}) = m_K(F_k)·(fix_Q(K) − fix_V(K)).
- Equation ii, as printed (∂Γmult/∂Y with no factor E(Y)), says m_K(F_{k+1}) = m_K(F_k)·fix_Q(K).

These prescribe F_{k+1} exactly at the subgroups that fix a point of V. The marks at subgroups whose V-projection has no fixed point are not prescribed.

**Theorem 3 (equation ii does not characterise Γmult).** *Independently proved.* For every species Q, let

F^{×}_Q(X, Y) = Σ_{k ≥ 0} Q^{×k}(X)·E_k(Y),

where Q^{×k} is the k-fold Cartesian power and Q^{×0} = E. A structure on (U, V) is a k-tuple of Q-structures on U, k = |V|. S_n acts diagonally and θ acts trivially: the edges carry labels but are interchangeable.
- F^{×}_Q(X, 0) = E(X).
- ∂_Y F^{×}_Q = Σ_k Q^{×(k+1)}·E_k ≅ Q × F^{×}_Q.
- F^{×}_Q and Γ_{E,Q} have the same labelled series Σ_n e^{q_n y} xⁿ/n!.
- F^{×}_Q ≅ Γ_{E,Q} iff q_n ≤ 1 for every n. If some q_n ≥ 2, then on (U, V) with |U| = n and |V| = 2, the transposition of V fixes all q_n² structures of F^{×}_Q, but only the q_n constant functions of Γ_{E,Q}. If every q_n ≤ 1, both species are E(X)·E(Y) on the degrees where q_n = 1 and E(X) on the rest.

So for multigraphs (Q = ℘[2], q₃ = 3), ∂F/∂Y ≅ E₂⟨⟨X ∂/∂X⟩⟩F with F(X, 0) = E(X) has at least two non-isomorphic solutions. The same holds for function species (Q = X·E, q₂ = 2): the equation ∂_X F ≅ Y·∂_Y F of Ex. 3.14 b i, with F(0, Y) = E(Y), is solved by Φ and by Σ_k E_k(X)·(X·E)^{×k}(Y), sequences of k points of the codomain with the k domain labels ignored by symmetries.

*Computational evidence (witness §C):*
- Through k = 3, the solution families number 8 for (℘[2], n = 3), 5 for (X·E, n = 2) and 8 for (X·E, n = 3).
- Γmult and F^{×} are among them in every case, and are distinct exactly when q_n ≥ 2.
- Whether the other partial families extend to all k is `unknown`. An unfinished run to k = 4 for (X·E, n = 2) found 11.

**Proposition 4 (equation i: what is forced).** *Independently proved.* Let F solve (1 + Y)·∂_Y F ≅ Q × F with F(X, 0) ≅ E(X), and fix n with q = q_n.
- (a) *Sizes.* |F_{n,k}| = q(q − 1)⋯(q − k + 1). In particular F_{n,k} = ∅ for k > q, so F is polynomial in Y. *Proof:* take K = 1.
- (b) *Free edge symmetry.* 1 × S_k acts freely on F_{n,k}.
  - Suppose θ ≠ 1 fixes a point of F_{n,k}. Let K = ⟨(1, θ)⟩, and let f be the number of points θ fixes (f ≤ k − 2).
  - Iterating the mark equation up to level q + 1 gives m_K(F_{q+1}) = m_K(F_k)·Π_{i=0}^{q−k}(q − f − i).
  - Every factor is at least k − f ≥ 2, so the product is non-zero, while F_{q+1} = ∅. This is a contradiction.
- (c) *Top component.* F_{n,q} ≅ Inj([q], Q[n]).
  - By (a) and (b), S_n × S_q acts transitively on the q! points of F_{n,q}, with a stabiliser G_φ = {(g, φ(g))} for a homomorphism φ : S_n → S_q.
  - Since F_{q+1} = ∅, every K ≤ G_φ (which has positive mark) has fix_Q(K₁) = fix_{[q]}(φ(K₁)), where K₁ is the projection.
  - So Q[n] and [q] with φ have the same marks at every subgroup of S_n, and are isomorphic S_n-sets. The orbit of a bijection [q] → Q[n] is Inj([q], Q[n]).
- (d) *Forced marks.* Comparing level k with level q, for every K ≤ S_n × S_k with fix_Q(K) − fix_V(K) ∉ {0, 1, …, q − k − 1}, m_K(F_{n,k}) = m_K(Γ_{n,k}).

*Computational evidence (witness §C):* equation i with F(X, 0) = E(X) has exactly one solution, Γ_{1+Y,Q}, for these cases:

| Q | n | partial solutions at k = 1, 2, … |
|---|---|---|
| ℘[2] | ≤ 3 | (℘[2], 3): 1, 2, 2, 1 |
| X·E | ≤ 3 | (X·E, 3): 1, 2, 2, 1 |
| E | ≤ 4 | (E, n): 1, 1 |
| ordered pairs | 2 | 1, 2, 1 |
| ℘ | ≤ 2 | (℘, 2): 1, 24, 31, 20, 1 |

The search branches over every S_n × S_{k+1}-set with the prescribed restriction. Families that are not Γ exist at intermediate levels, as the counts show, and all of them die before level q + 1.

**Conjecture 5.** For every species Q, Γ_{1+Y,Q} is the only species F with (1 + Y)·∂_Y F ≅ Q × F and F(X, 0) ≅ E(X). In particular, Knuth's equation i together with Γ(X, 0) = E(X) characterises the species of graphs with labelled edges. Proposition 4 forces the sizes, freeness and top level. What remains is the marks of the intermediate levels at subgroups K with 0 ≤ fix_Q(K) − fix_V(K) < q − k.

**Status (8 December 2026).** *Independently proved false* for general Q in [graph-equation-uniqueness](graph-equation-uniqueness.md). That record shows that a solution is determined by its marks at symmetries fixing no edge label (Theorem 3). It also proves, for prime cyclic symmetry, that Γ is unique iff Q has at most one free orbit (Theorem 4), so uniqueness in degree 2 holds iff Q[2] has at most two structures moved by the transposition (Corollary 5). Q[U] = U × U has four solutions at n = 2, and ordered pairs of distinct points have 36 at n = 3. For ℘[2] the statement survived as graph-equation-uniqueness Conjecture 7, checked by search for n ≤ 4; that conjecture is false at n = 5 (its §8) and in every degree n ≥ 6 (its §9, Theorem 12).

## 3. What is preserved and forgotten

- The bijection of [site-pointing](site-pointing.md) Theorem 1 preserves the vertex set, every edge label, and every slot's fibre except one. The R-structure of the slot of the hole changes places with the R-structure that the factor R(Y) carries.
- Forgetting the edge labels (t_Y; Example 3.32, `bll-2013` p. 94) does not commute with ∂_Y, so the equations are statements about labelled edges. The type-series relation exists only through Z (site-pointing §4; witness §B finds the naive (1 + y)∂/∂y on Γ̃ wrong at (n, m) = (3, 1), (3, 2), (4, 1), (4, 2), while the two sides of i have equal type counts, 1, 2, 2 on 3 vertices and 1, 3, 6 on 4, for m = 0, 1, 2).
- Equation ii loses the information that distinguishes Γmult from F^{×} (§2). Both are multigraphs with labelled edges; in F^{×} the edge labels are bookkeeping that symmetries ignore.

## 4. Computational evidence and its range

[witness.py](../../research/structural-identities/graph-edge-equations/witness.py) uses the standard library only. Full output in [witness-output.txt](../../research/structural-identities/graph-edge-equations/witness-output.txt).
- §A and §B re-check [site-pointing](site-pointing.md)'s Theorem 1, Proposition 5 and Corollary 6 from an independent implementation (a second computation, not a second reading): an explicit bijection (forward: the hole's slot p, its fibre minus ∗ with its structure as the R′-part, and V₁ with r placed on p; inverse reading the same data) with both composites and naturality, for Q ∈ {℘[2], X·E, ordered pairs, ℘[3], ℘, E, 0} and R ∈ {1 + Y, E, L, C, E₂, 0}, |U| ≤ 4, |V| ≤ 3 within a size bound; labelled counts against Σ_n R(y)^{q_n} xⁿ/n!; the cycle-index closed form against brute-force fixed points; Corollary 6's cycle-index identity for every (Q, R); the ℘[2] operator ½(x₁²∂²/∂x₁² + 2x₂∂/∂x₂) against the Hadamard factor; type counts. All agree with site-pointing.
- §C: the Burnside-ring search of §2, over subgroups of S_n × S_k of order at most about 800, with the tables of marks computed from scratch.
- §D: four mutations, all detected:
  - R(Y) dropped in iii;
  - E₂ × Γ read in place of ℘[2] × Γ;
  - a non-natural bijection;
  - the step-1 reading on an x₂² monomial (the readings differ there, so a misreading of the operator would show).

Final run: 390 236 checks, 0 failures.

## 5. Open

- Conjecture 5 for general n: refuted for general Q, and for ℘[2] in every degree n ≥ 5 (graph-equation-uniqueness §8, §9). Settled.
- The full solution set of equation ii, for example whether every partial family of §2 extends, and whether the solutions form a recognisable family between Γmult and F^{×}.
- Uniqueness for iii with R = L, C or S, which was not searched.
- Weighted versions of the uniqueness question (R weighted, `bll-2013` §3.1).
- What Janson–Knuth–Łuczak–Pittel state, `unknown`.
