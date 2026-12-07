# Associated series from transport: fixed-point counts, closed cycle indices, and the order-dependent bijections L ≡ S

- **id:** `associated-series`
- **kind:** law (series identities derived from explicit fixed-point and orbit counts), with two constructions (the bijections of Examples 1.18 and 1.19 as natural isomorphisms of species on totally ordered sets) and an obstruction
- **notation:** f_n = |F[n]|; F(x) = Σ f_n xⁿ/n!; F~(x) the type series; Z_F = Σ_n (1/n!) Σ_{σ ∈ S_n} fix F[σ] x₁^{σ₁}x₂^{σ₂}… (Def. 1.11). For a cycle type written by multiplicities m = (m₁, m₂, …), x^m = ∏ x_k^{m_k}, z_m = ∏ k^{m_k} m_k! (the source's aut(n)), so Z_F = Σ_m fix_F(m) x^m / z_m (Remark 1.15). φ is Euler's function; c(σ) = Σ m_k the number of cycles; t_k = 1 for k odd, 2 for k even. Species: 0, 1, X, E (sets), ε (elements), L (linear orders), S (permutations), C (cyclic permutations), ℘ (subsets), Inv (involutions), End (endofunctions), G (simple graphs), D (directed graphs, loops allowed, D = ℘ □ (E^• × E^•), `bll-2013` Example 2.45, §2.4, p. 57 (second reading: p. 58 corrected); D[U] = all subsets of U × U).
- **standing:** mixed, marked per assertion. Finite checks: [witness.py](../../research/species-foundations/associated-series-ch1/witness.py), 98 712 checks, 0 failures, eight mutations each detected. Second reader (7 December 2026, [associated-series-second-reading](../../research/species-foundations/associated-series-second-reading/log.md)): every argument of §§1–6 re-derived and every locator re-checked against the extracted text and page images of pp. 10–22 and 57; no mathematical error found; three locator corrections and the figure readings of §6 made in place; an independent [witness.py](../../research/species-foundations/associated-series-second-reading/witness.py) (29 880 checks, 0 failures, eight mutations each detected) agrees.
- **statement:** For each species above, fix F[σ] has an explicit expression in the cycle type of σ, proved from the transport (§2). The source's labelled series (1.10), type series (1.11) and cycle index series (1.13) follow from these by Theorem 1.13, and so do closed forms the source does not give: Z_C = Σ_d (φ(d)/d) log 1/(1 − x_d), Z_℘ = Z_E², Z_Inv = ∏_k exp(t_k x_k/k + x_k²/(2k)), and coefficient formulas for Z_End, Z_G, Z_D (§2, §3). Equipotence is exactly equality of labelled series (§4). The bijections L[U] → S[U] of Examples 1.18 and 1.19 are natural along increasing bijections of totally ordered sets, hence isomorphisms of the species restricted to ordered sets, while no natural bijection L[n] → S[n] exists for any n ≥ 2 (§5). The fundamental transformation sends left-to-right minima to cycles and keeps exactly the list arcs that do not enter a minimum (§5). Definition 1.10 has a slip: "σ_k = 0 if k ≥ n" is false at k = n (§1).
- **hypotheses:** species of finite structures (`bll-2013` Def. 1.3); formal power series over ℚ.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), §1.2 (p. 13) with §1.2.1 (pp. 14–15), §1.2.2 (pp. 15–16), §1.2.3 (pp. 16–20) and §1.2.4 (pp. 20–22): Def. 1.6 and (1.7)–(1.9) p. 14–15, Example 1.7 and (1.10) p. 15, Def. 1.8 p. 15, Example 1.9 and (1.11) p. 16, Def. 1.10 p. 16, Figures 1.9–1.11 pp. 17–18, Def. 1.11 and (1.12) p. 17, Example 1.12 pp. 17–18 and (1.13) p. 18, Theorem 1.13 pp. 18–19, Example 1.14 and Remark 1.15 pp. 19–20, Def. 1.16–1.17 pp. 20–21, Examples 1.18–1.19 pp. 21–22; species as listed in the first section of chapter 1 (G, D, ℘, End, Inv, S, C, L in §1.1.2, p. 10; E, ε, X, 1, 0 in §1.1.3, p. 11). Read in extracted text; pp. 15–18 image-checked, Figures 1.9–1.11 image-read at the second reading (§6). Example 1.9 writes the species of elements as ∈ where Example 1.7 and (1.13) write ε; the record reads them as one species. Printed page = PDF leaf − 4. `bll-1998`: not accessible here; its corresponding locators and any agreement are `unknown`.
- **dependencies:** [series-invariant-hierarchy](series-invariant-hierarchy.md) (the strict hierarchy ≃ ⇒ Z ⇒ (F, F~) ⇒ F ⇔ ≡ and its separating witnesses; computational checks of (1.10), (1.11), (1.13) by a separate implementation, which this record complements with proofs); [species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) (n!/z_m permutations of type m; Burnside form; Remark 1.15 / Ex. 1.15); [differentiation-and-forgetting](differentiation-and-forgetting.md) (Def. 1.11, Theorem 1.13). Evidence and log: [research/species-foundations/associated-series-ch1/](../../research/species-foundations/associated-series-ch1/log.md).

## 1. Conventions and a slip in Definition 1.10

*Source-stated (Def. 1.6, (1.7)–(1.9), p. 14–15).* F(x) is of exponential type: n![xⁿ]F(x) = f_n. For a series H = Σ h_m x^m / c_m with fixed nonzero c_m, c_m [x^m] H = h_m (1.9); Remark 1.15 uses it with c_m = z_m, so fix_F(m) = z_m [x^m] Z_F.

*Refuted as printed (Def. 1.10, p. 16, image-checked).* "If |U| = n then σ_k = 0 if k ≥ n" fails at k = n: an n-cycle has σ_n = 1 (for n = 1, the identity has σ₁ = 1). The reading that is true, and that the next sentence (a vector with n components) needs, is k > n. Witness: every n-cycle for n ≤ 6. Figure 1.9's type (3, 4, 0, 3, 2) is a permutation of 3 + 8 + 0 + 12 + 10 = 33 points (arithmetic only; the figure was not inspected).

## 2. Fixed points of transport, species by species

Each count is *independently proved* and checked against the transport (all cycle types, n ≤ 6; End, G ≤ 5; D ≤ 4; and for n ≤ 5 the class-function property over all of S_n). Write σ of type m on [n].

| F | fix F[σ] | argument |
|---|---|---|
| 0, 1, X | 0; [n = 0]; [n = 1] | one or no structure, fixed |
| E | 1 | the unique structure U is fixed |
| ε | m₁ | an element is fixed iff it is a fixed point |
| L | n! if σ = id, else 0 | σ·(u₁, …, u_n) = (σu₁, …, σu_n) equals the list iff σu_i = u_i for all i |
| S | z_m | π is fixed iff σπσ⁻¹ = π: the centraliser of σ, of order z_m |
| C | φ(d) d^{j−1} (j − 1)! if m = d^j (n = dj), else 0 | below |
| ℘ | 2^{c(σ)} | a subset is fixed iff it is a union of cycles of σ |
| Inv | ∏_k Σ_p C(m_k, 2p)(2p − 1)!! k^p t_k^{m_k − 2p} | below |
| End | ∏_k (Σ_{j ∣ k} j m_j)^{m_k} | below |
| G | 2^{o₂(σ)}, o₂ = Σ_k (m_k ⌊k/2⌋ + C(m_k, 2) k) + Σ_{i<j} m_i m_j gcd(i, j) | below |
| D | 2^{Σ_{i,j} m_i m_j gcd(i, j)} | below |

*C.* A cyclic permutation c is fixed by σ iff σ commutes with c. The centraliser of an n-cycle c is ⟨c⟩ (it has order z_(n) = n and contains ⟨c⟩), so σ = c^i for some i, and c^i has cycle type d^{n/d} with d its order. Hence fix = 0 unless m = d^j. Otherwise count pairs (c, τ) with c an n-cycle and τ ∈ ⟨c⟩ of type d^j: there are (n − 1)! cycles, each with φ(d) elements of order d in ⟨c⟩. Conjugation permutes these pairs and acts transitively on the n!/(d^j j!) permutations of type d^j, so each such σ lies in ⟨c⟩ for (n − 1)! φ(d) d^j j! / n! = φ(d) d^{j−1}(j − 1)! cycles.

*Inv.* An involution ψ commuting with σ permutes the cycles of σ, preserving lengths, and ψ² = id. So ψ pairs some k-cycles (two k-cycles A, B can be exchanged in k ways, fixing ψ(a) ∈ B for one a ∈ A) and maps each remaining k-cycle to itself by an involutive element of its own centraliser ⟨σ|_A⟩: the identity, or, when k is even, the half-turn. Choosing 2p of the m_k cycles to pair, a perfect matching on them ((2p − 1)!! ways) and a rotation per pair gives the formula.

*End.* An endofunction f commuting with σ is determined by the images of one chosen point a per cycle; f(a) must satisfy σ^k f(a) = f(a) for a k-cycle, so it lies in a cycle of length dividing k: Σ_{j∣k} j m_j choices, and every choice extends uniquely (f(σ^r a) = σ^r f(a)).

*G and D.* A graph (digraph) is fixed iff it is a union of ⟨σ⟩-orbits of 2-subsets (ordered pairs). On A × B with A, B cycles of lengths i, j, ⟨σ⟩ acts with orbits of size lcm(i, j), so gcd(i, j) orbits; this gives D, loops included (A = B). For unordered pairs inside one k-cycle, {a, σ^r a} = {a′, σ^{k−r} a′}, so the k − 1 offsets fall into ⌊k/2⌋ orbits; between two distinct cycles an unordered pair is an ordered one.

## 3. The series of the source, and closed forms it does not give

Summing fix_F(m) x^m / z_m and using exp(Σ_k x_k/k) = ∏_k Σ_j x_k^j/(k^j j!) = Σ_m x^m/z_m:

- *Independently proved, matching (1.13), p. 18:* Z_0 = 0, Z_1 = 1, Z_X = x₁, Z_E = exp(Σ x_k/k), Z_ε = x₁ Z_E (because m₁/z_m = 1/z_{m − e₁}), Z_L = Σ n! x₁ⁿ/n! = 1/(1 − x₁), Z_S = Σ_m x^m = ∏_k 1/(1 − x_k).
- *Independently proved, not in this range of the source:* Z_C = Σ_d (φ(d)/d) Σ_j x_d^j/j = Σ_d (φ(d)/d) log 1/(1 − x_d); Z_℘ = ∏_k exp(2x_k/k) = Z_E²; Z_Inv = ∏_k exp(t_k x_k/k + x_k²/(2k)) (the k-factor of fix is j! [y^j] exp(t_k y + k y²/2), with y = x_k/k); Z_End, Z_G, Z_D are Σ_m fix x^m/z_m with the table's counts (no product form is claimed).
- *Theorem 1.13 applied (independently proved).* a) gives (1.10): C(x) = log 1/(1 − x) (only d = 1 survives), ℘(x) = e^{2x}, ε(x) = x eˣ, G(x) = Σ 2^{C(n,2)} xⁿ/n! (σ = id: o₂ = C(n, 2)), D(x) = Σ 2^{n²} xⁿ/n! (image-checked reading of Example 1.7 k), End(x) = Σ nⁿ xⁿ/n!, and Inv(x) = exp(x + x²/2), not stated in the source. b) gives (1.11): C~(x) = Σ_d (φ(d)/d) Σ_j x^{dj}/j = Σ_n xⁿ (1/n) Σ_{d∣n} φ(d) = x/(1 − x); ℘~(x) = (1/(1 − x))²; S~(x) = ∏ 1/(1 − x^k) (Example 1.14 is this and a) for S); and Inv~(x) = exp(Σ_k x^k/k + Σ_{k even} x^k/k + Σ_k x^{2k}/(2k)) = 1/((1 − x)(1 − x²)), not stated in the source.
- *Directly, by orbits (independently proved):* L has one type (one increasing bijection between two lists), S has p(n) (conjugacy classes), C one for n ≥ 1 (n-cycles are conjugate), E one, ε one for n ≥ 1 (S_n is transitive), ℘ has n + 1 (subsets by size), Inv ⌊n/2⌋ + 1 (by number of 2-cycles). *Computational evidence:* these orbit counts agree with Burnside's sum over one σ per type and, for n ≤ 5, over all of S_n.

## 4. Equality notions of §1.2.4

*Independently proved.* F ≡ G ⇔ F(x) = G(x) (p. 20): ⇒ because an equipotence gives |F[n]| = |G[n]|; ⇐ because |F[U]| = f_{|U|} (transport is bijective, [species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) §1), so one may choose a bijection α_U for each U. The choice is not canonical; the source does not discuss making it (for U ranging over all finite sets a global choice, or a given labelling of each U, is needed). That equipotence does not determine F~ or Z_F (L, S), and that isomorphism implies equality of all three series (Ex. 1.19), are recorded with their witnesses in [series-invariant-hierarchy](series-invariant-hierarchy.md).

## 5. Examples 1.18 and 1.19: natural on ordered sets, never on sets

Let (U, ≤) be totally ordered with elements w₁ < … < w_n.

*Example 1.18 (construction).* φ_U(u₁, …, u_n) is the permutation w_i ↦ u_i. *Fundamental transformation (Example 1.19; the source reuses the letter ϕ_U for it, this record writes ψ).* Cut the list before each left-to-right minimum u_{i₁}, …, u_{i_k} (i₁ = 1) and read each block as a cycle. Inverse: write each cycle starting at its minimum, the cycles in decreasing order of minima, and concatenate.

*Independently proved.*
1. **Bijection and inverse.** In a list, the left-to-right minima decrease and each is the minimum of its block (later entries of the block exceed it, since the next minimum is the first smaller entry). So writing each cycle from its minimum, in decreasing order of minima, recovers the list; conversely, cutting that concatenation at its left-to-right minima recovers the cycles. The source's instance (5, 9, 7, 3, 8, 1, 4, 6, 2) ↦ (1, 4, 6, 2)(3, 8)(5, 9, 7) checks.
2. **Statistics.** The number of cycles of ψ(λ) is the number of left-to-right minima of λ, so both are distributed by the unsigned Stirling numbers of the first kind. ψ(λ)(u_i) = u_{i+1} exactly when u_{i+1} is not a left-to-right minimum: of the n − 1 arcs of the list, exactly n − k survive in the functional digraph of the permutation, and the k cycle-closing arcs are new. This makes precise the source's "preserving a large part of the functional digraph" (p. 22).
3. **Naturality on ordered sets.** Both maps use U only through its order and positions, so for the unique increasing bijection f : U → V of n-element ordered sets, f · φ_U(λ) = φ_V(f · λ) and f · ψ_U(λ) = ψ_V(f · λ), as the source states for ψ (p. 22). Since increasing bijections are the only morphisms between ordered sets, φ and ψ are isomorphisms between L and S regarded as species on totally ordered sets. (Correspondence with `bll-1998` ch. 5, species on totally ordered sets: `unknown`, not read.)
4. **Obstruction on sets.** For n ≥ 2 no natural bijection L[n] → S[n] exists at all: the identity permutation is fixed by every σ ∈ S_n, a natural α with α(λ) = id would give α(σ · λ) = id for every σ, and the n! ≥ 2 lists σ · λ are distinct because L[n] is a free orbit. This strengthens the source's remark (and Ex. 1.19 d) from "these bijections are not natural" to "none is"; the 720-map search for n = 3 in [series-invariant-hierarchy](series-invariant-hierarchy.md) is the finite case.

*Computational evidence.* Items 1–2 for every list with n ≤ 7; item 3 along increasing bijections between 144 pairs of ordered subsets of {0, …, 7} for each n ≤ 5, with failures found along arbitrary bijections for n = 2, …, 5; item 4's two premises for n ≤ 5.

## 6. Figures 1.9–1.11

*Source-stated (p. 17):* σ of type (0, 1, 1) on five points permutes the 26 involutions with cycle type (2, 0, 2, 0, 0, 3) and fix Inv[σ] = 2. *Confirmed by exhaustive computation* of that single instance (which, being finite, settles it); the Inv row of §2 gives fix = 2 · 1 = 2 independently.

*Image-read at the second reading (pp. 17–18, rendered from the pinned PDF).* Figure 1.9 draws 3 loops, 4 two-cycles, 3 four-cycles and 2 five-cycles, agreeing with its caption (3, 4, 0, 3, 2) and 33 points. Figure 1.10 draws σ = (a b)(c d e) up to the orientation of the 3-cycle, of type (0, 1, 1). Figure 1.11 draws three orbits of length 6, two of length 3 and two fixed involutions; the fixed ones are the identity and (a b), as the computation predicts for σ = (a b)(c d e), and the labels of one 3-orbit read (a b)(c e), (a b)(c d), (a b)(d e), the matchings of {c, d, e} each completed by (a b). The labels of the remaining 21 involutions were not read individually.

## 7. Open

The other descriptions of species in chapter 1's first section (by axioms, constructions, algorithms, operations, functional equations, geometry) and contact of order n (§1.2.5, from p. 22; see [ch1-exercises](ch1-exercises.md) and its neighbours) are outside this record; Z_Par has no closed form here (it needs substitution, ch. 2); the correspondence with `bll-1998` is `unknown`.
