# One-hole word contexts and their composition

- **id:** `one-hole-word-contexts`
- **kind:** construction (with laws and an obstruction)
- **notation:** L′ ≅ L·L; for a monoid M, C(M) = M × M^op with (u, v) ∗ (a, b) = (ua, bv); ρ(u, v)(x) = uxv; ∂_a w, the multiset of contexts of the occurrences of the letter a in the word w.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** Removing the marked point of a linear order leaves a pair of linear orders (source-stated). Read as an operation on words, a pair (u, v) is the context w ↦ uwv; contexts compose by (u, v) ∗ (a, b) = (ua, bv), a monoid C(M) = M × M^op that acts on any monoid M, functorially in M. Occurrence contexts obey an ordered product rule and a chain rule for word morphisms. Two contexts act identically exactly as described in §6: never for free monoids on at least two letters, whenever they have the same product in a commutative monoid, and up to a central element in a group. In a shared word grammar the context of an occurrence is the product, in C(A*), of the step contexts along its derivation path.
- **hypotheses:** finite sets and bijections for the species statements; arbitrary monoids for §4–§6; straight-line grammars (each rule N → Y Z refers only to letters or earlier rules) for §7.
- **sources:** `bll-1998` Definition 1.4.5 (p. 47, eqs. 1.4.25–27), eq. 1.4.37 (p. 50, Figure 13), Remark 1.4.10 (p. 52, eq. 1.4.42); `bll-2013` Definition 2.22 (p. 43), Example 2.27 (p. 45, Figure 2.18), Remark 2.29 (p. 46).
- **dependencies:** companion law [differentiation-and-forgetting](../laws/differentiation-and-forgetting.md); finite checks in [witness.py](../../research/structural-operations/list-contexts-and-forgetting/witness.py).
- **condensed in:** [derivative-calculus](../laws/derivative-calculus.md) §2.1 (source anchors for the sum, product and chain rules), §3 (a), (d) (ordered product rule and word-morphism chain rule; added 7 December 2026).

## 1. Source anchor

*Source-stated.* An F′-structure on U is an F-structure on U + {∗}, for a point ∗ outside U, and transport along σ : U → V uses σ⁺, which extends σ by ∗ ↦ ∗ (`bll-1998` Def. 1.4.5, pp. 47–48; `bll-2013` Def. 2.22, p. 43). For the species L of linear orders, L′ = L² = L·L (`bll-1998` eq. 1.4.37, p. 50; `bll-2013` Example 2.27, p. 45). The sum, product and chain rules hold for species, the last when G(0) = 0 (`bll-1998` Remark 1.4.10, p. 52; `bll-2013` Remark 2.29, p. 46).

## 2. The isomorphism L′ ≅ L·L, explicitly

*Independently proved.* A structure of L·L on U is a decomposition U = U₁ + U₂ with a linear order on each part.

- **Forward** φ_U : L[U + {∗}] → (L·L)[U]. Write the order as u₁ … u_k ∗ v₁ … v_m and send it to ((u₁ … u_k), (v₁ … v_m)), with U₁ = {u_i} and U₂ = {v_j}.
- **Inverse** ψ_U : ((u₁ … u_k), (v₁ … v_m)) ↦ u₁ … u_k ∗ v₁ … v_m.
- **Inverse checks.** ψφ = id because ∗ occurs exactly once and the two halves are reassembled in place; φψ = id because the only ∗ in ψ(p) separates exactly the two given orders.
- **Naturality.** For σ : U → V, L′[σ] relabels by σ⁺, which fixes ∗ and so preserves the position of ∗; hence φ_V(σ⁺·s) = (σ·left part, σ·right part) = (L·L)[σ](φ_U(s)).
- **Boundary cases.** U = ∅: both sides have one structure (the order ∗; the pair of empty orders). A hole first or last gives an empty left or right part; both parts may be empty only when U = ∅.
- **Information.** Nothing is lost: the pair records exactly the position of the hole. The label ∗ itself is not in U (`bll-1998` Remark 1.4.6, p. 48).

*Computational evidence.* Bijectivity for |U| ≤ 5 and naturality under all of S_n for n ≤ 4 (witness §1).

## 3. From lists to words

*Independently proved.* Colour each point of a linear order with a letter of a finite alphabet A; isomorphism classes of coloured orders are words. Removing one point coloured a leaves the coloured orders before and after it; the argument of §2 applies with colours carried along, and unlabelled it gives: the contexts of the occurrences of a in w form the multiset ∂_a w = {(w[1..i−1], w[i+1..n]) : w_i = a}, with |∂_a w| = |w|_a. In multisort form this is the partial derivative of L(Σ_a X_a) in the sort X_a; that formulation's `bll-1998` locator (§2.4) is not checked here.

## 4. The context monoid and its action

*Independently proved.* For any monoid M put C(M) = M × M^op, with (u, v) ∗ (a, b) = (ua, bv) and unit (1, 1). It is the direct product of the monoids M and M^op. Define ρ(u, v)(x) = uxv. Then

ρ((u, v) ∗ (a, b))(x) = ua·x·bv = u(axb)v = ρ(u, v)(ρ(a, b)(x)),

so ρ : C(M) → (M^M, ∘) is a monoid homomorphism: composing contexts is placing one inside the other's hole, outer context on the left. Left parts accumulate in the order of nesting, right parts in the reverse order; this reversal is the M^op factor.

- **Independence from lists.** Nothing above uses freeness: the construction acts on words, matrices under multiplication, transformation monoids, or any associative structure with a unit.
- **Functoriality.** A monoid morphism h : M → N induces C(h) = h × h^op : C(M) → C(N), a morphism, and h(ρ(p)(x)) = ρ(C(h)p)(h(x)): the action is natural in M.
- *Editorial remark.* M × M^op is the monoid analogue of the enveloping algebra A ⊗ A^op through which A–A bimodules become left modules; ρ makes M a left C(M)-set.

*Computational evidence.* Associativity, unit and the homomorphism law for |A| = 2, |u|, |v| ≤ 2, |x| ≤ 2 (witness §2).

## 5. Calculus of occurrence contexts

*Independently proved.* All sums are multiset unions; ∗ denotes the product of §4.

- **Ordered product rule.** ∂_a(pq) = (1, q) ∗ ∂_a p + (p, 1) ∗ ∂_a q. An occurrence in pq lies in exactly one factor; an occurrence of p with context (u, v) has context (u, vq) = (1, q) ∗ (u, v) in pq, and one of q with context (u, v) has context (pu, v) = (p, 1) ∗ (u, v). This is the species rule (F·G)′ = F′·G + F·G′ with the order of the factors kept.
- **Chain rule for morphisms.** For a morphism h : A* → B* and a letter b of B, ∂_b h(w) = Σ_{a ∈ A} Σ_{c ∈ ∂_a w} Σ_{d ∈ ∂_b h(a)} C(h)(c) ∗ d. An occurrence of b in h(w) = h(u)h(a)h(v) lies in exactly one block h(a), where a occurs in w with context (u, v) and b occurs in h(a) with context (s, t); its context is (h(u)s, t h(v)) = C(h)(u, v) ∗ (s, t). The decomposition is bijective. This mirrors (F∘G)′ = (F′∘G)·G′: the outer context, transported by h, is applied first. Erased letters (h(a) = ε) contribute nothing.
- **Commutative shadow.** Map a context to the commutative monomial x^{ab(uv)} of its two parts together. Then Σ_{(u,v) ∈ ∂_a w} x^{ab(uv)} = ∂/∂x_a x^{ab(w)}: there are |w|_a occurrences and each removes one a. The classical derivative is the contexts seen through the multiplication map (u, v) ↦ uv, which forgets where the hole was.

*Computational evidence.* Product rule for |p|, |q| ≤ 3; chain rule in 300 random cases; commutative shadow for |w| ≤ 5 (witness §4).

## 6. When do two contexts act identically?

The kernel of ρ is the congruence p ≡ q ⇔ ρ(p) = ρ(q). The pair (u, v) always records where the hole is; the induced operation keeps that only when M separates it.

- **Free monoids on at least two letters: faithful.** *Independently proved.* Suppose uxv = u′xv′ for all x. With x = ε, uv = u′v′, so |u| + |v| = |u′| + |v′|. Suppose |u| < |u′| and take letters a ≠ b. Position |u| + 1 of uav is a and of ubv is b, yet in u′av′ and u′bv′ that position lies inside u′ and carries the same letter: a contradiction. The case |u| > |u′| is symmetric. So |u| = |u′|, and uv = u′v′ gives u = u′, v = v′.
- **Commutative monoids, including the one-letter free monoid: the hole is forgotten.** *Independently proved.* ρ(u, v)(x) = uvx, so ρ(u, v) = ρ(u′, v′) iff uv = u′v′ (take x = 1). ρ factors through multiplication C(M) → M. Over a one-letter alphabet, contexts with the same total length act identically, whatever the hole position.
- **Groups: up to a central element.** *Independently proved.* In a group G, ρ(u, v) = ρ(u′, v′) iff u′ = uz and v′ = z⁻¹v for some z in the centre Z(G). If so, uz·x·z⁻¹v = uxv. Conversely x = 1 gives uv = u′v′; put z = u⁻¹u′, so v′ = z⁻¹v, and uxv = uzxz⁻¹v for all x forces zx = xz. Each class has |Z(G)| elements, and ρ is faithful iff Z(G) is trivial.
- **General monoids:** no closed description is claimed; *unknown*.

*Computational evidence.* Faithfulness for |A| ∈ {2, 3}, |u| + |v| ≤ 4; the one-letter classes for |u|, |v| ≤ 4 on |x| ≤ 5; class sizes |Z(G)| for S₃, D₄ and ℤ/4 (witness §3).

*Reading.* A representation that only ever fills holes may store ρ(p), in a commutative monoid just the product uv. One that must split a context, re-plug at an internal position or compare hole positions must keep the pair, or at least what ρ forgets.

## 7. Transport: occurrences in a shared word grammar

A straight-line grammar has rules N → Y Z, where Y and Z are letters or earlier nonterminals; val(N) is the word N derives. A rule (a node of the rule DAG) can occur many times in the derivation tree of the start symbol: an *occurrence* is a path from the start, not a node.

- **Occurrence contexts are path products.** *Independently proved.* Let start = N₀, N₁, …, N_d be a path, each N_{i+1} a child of N_i → Y_i Z_i. Its step context is c_{i+1} = (ε, val Z_i) if N_{i+1} is the left child and (val Y_i, ε) if it is the right child. Then val(N_i) = ρ(c_{i+1})(val N_{i+1}) at the position of this occurrence, so by §4 val(start) = ρ(c₁ ∗ ⋯ ∗ c_d)(val N_d): the occurrence's context is c₁ ∗ ⋯ ∗ c_d. Its left part concatenates the left siblings from the start downwards; its right part concatenates the right siblings from the bottom upwards.
- **Contexts without expansion.** Consequently a context of an occurrence at depth d is represented by at most d nonterminal references on each side, the lengths |val Y_i| fixing its position, without expanding any word.
- **Occurrence-sensitive replacement.** *Independently proved.* Replacing that one occurrence by a word or symbol X′ yields ρ(c₁ ∗ ⋯ ∗ c_d)(X′), which d new rules realise by path copying (N′_i → Y_i N′_{i+1} or N′_{i+1} Z_i, with N′_d = X′), sharing every sibling. Changing the rule of N_d instead changes every occurrence at once: a rule-level replacement fills every hole of a multi-hole context, an occurrence-level one fills one term of ∂.
- **Grammar derivative.** The contexts of all occurrences of N form ∂_N val(start), one path product per start-to-N path; their number is the number of such paths, counted on the rule DAG.

*Computational evidence.* Path products against expanded words for 200 random grammars of up to seven rules (witness §5).

## 8. Open from here

- *Unknown.* Whether occurrence replacement in a shared grammar can in general use fewer than d new rules, and what lower bound applies.
- *Unknown.* Deciding ρ(p) = ρ(q), or equality of contexts, directly on grammar-compressed representations; and splitting a context at an internal position without expansion.
- *Unknown.* The kernel of ρ for general monoids, for instance free partially commutative monoids, which interpolate between the faithful and the commutative cases.
- *Lead, not admitted.* Dissection of data structures (C. McBride) refines one-hole contexts into two sorts, left and right of the hole, during traversal; how it relates to C(M) and to the two-sort derivative is open. The two-sided derivative of a word polynomial, splitting a monomial at each occurrence of a variable into a left and a right part, appears in non-commutative algebra as a difference quotient into A ⊗ A^op; the relationship has not been checked here.
