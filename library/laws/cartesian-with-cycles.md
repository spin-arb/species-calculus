# Superposing a cycle: the series of F × C, and of trees × cycles

- **id:** `cartesian-with-cycles`
- **kind:** law (series of a Cartesian product with the cycle species, for any F) with an orbit-level description, applied to trees: the explicit computation that `bll-2013` p. 54 defers to `bll-1998` ch. 4
- **notation:** C the species of oriented cycles, a the species of (unrooted, labelled) trees, R = a• rooted trees, ℘ subsets, E sets, L linear orders, S permutations (`bll-2013` notation). F × G is the Cartesian product (superposition) of `bll-2013` Definition 2.35, p. 51; Z_F the cycle index series; for σ ∈ S_n, fix F[σ] = |{s ∈ F[n] : F[σ]s = s}|; k^m denotes the cycle type of m disjoint k-cycles (n = km); x_k^m the corresponding monomial, with aut(k^m) = k^m m!; φ is Euler's function. c_n = (1 2 … n), and ⟨c_n⟩ ≅ ℤ/n the rotations.
- **standing:** mixed, marked on each assertion. The source states the shape Z_{a×C} = w₁(x₁) + w₂(x₂) without proof and defers w₁, w₂ and Z_a to `bll-1998` ch. 4; everything below is independently proved here from `bll-2013` definitions, with computational evidence from one [witness](../../research/species-foundations/cartesian-cycles-trees/witness.py) (2 264 exact checks, 0 failures; five mutations detected; [output](../../research/species-foundations/cartesian-cycles-trees/witness-output.txt)). Whether `bll-1998` ch. 4 states the same formulas, or in this form, is **unknown** (no freely available copy). No second reader.
- **statement:** (1) For every species F, **Z_{F×C} = Σ_{k,m≥1} (φ(k)/(km)) · fix F[k^m] · x_k^m**, so only homogeneous cycle types occur. (2) Isomorphism types of (F × C)-structures of size n are in natural bijection with the orbits of the rotation group ⟨c_n⟩ on F[n]; hence (F×C)~_n = (1/n) Σ_{d|n} φ(d) fix F[d^{n/d}]. (3) For trees, fix a[k^m] = 0 for k ≥ 3, fix a[1^n] = n^{n−2} and **fix a[2^m] = 2^{m−1} m^{m−1}**; therefore
  **Z_{a×C} = w₁(x₁) + w₂(x₂), w₁(x) = Σ_{n≥1} n^{n−3} xⁿ, w₂(x) = Σ_{m≥1} 2^{m−2} m^{m−2} x^m,**
  and the number of unlabelled a × C-structures (trees on ℤ/n up to rotation) is n^{n−3} + [n even]·2^{n/2−2}(n/2)^{n/2−2}: 1, 1, 1, 5, 25, 222, 2 401, 32 832 for n = 1, …, 8. (4) For rooted trees Z_{R×C} = Σ n^{n−2} x₁ⁿ: rooted trees on a cycle have no symmetry left.
- **hypotheses:** species of finite structures (finite sets and bijections). C[∅] = ∅, so all series start in degree 1.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched from the registry URL and hash-verified 2026-12-08), read in extracted text (`pdftotext -layout`), not image-checked, printed page = PDF leaf − 4: Z_C = Σ (φ(k)/k) log 1/(1 − x_k), equation (2.20), p. 41; Definition 2.35 and Example 2.37 (a × C against a · C), p. 51; the Hadamard product and Proposition 2.38, pp. 51–52; Example 2.39, C × ℘ and its unlabelled count (1/n) Σ_{d|n} φ(d) 2^{n/d}, pp. 52–53; the a × C paragraph, p. 54: |a[n]| = n^{n−2}, (a × C)(x) = Σ n^{n−3} xⁿ, the observation that only monomials x_k^m occur in Z_C so Z_{a×C} = Σ_k w_k(x_k), the assertion (unproved there) that only w₁ and w₂ are non-zero, and the deferral of Z_a, w₁, w₂ to "Chapter 4 of [22]" (= `bll-1998`, [bll2013-citation-map](../realisations/bll2013-citation-map.md) §3). *Observed:* the paragraph says a × C was "mentioned in Example 6"; the manuscript has no Example 6 in chapter 2 numbering, and the a × C structure appears in Example 2.37, p. 51, so the cross-reference is apparently a stale number (one reader, extracted text). `bll-1998` is not read.
- **dependencies:** [cartesian-product](cartesian-product.md) (fix (F × G)[σ] = fix F[σ]·fix G[σ], i.e. Z_{F×G} = Z_F × Z_G); [dissymmetry-trees](dissymmetry-trees.md) (centre of a tree; Z_a = Z_R + Z_{E₂}∘Z_R − Z_R², used as an independent cross-check in witness §6); [coloured-cycles-lyndon](coloured-cycles-lyndon.md) (rotation stabilisers of words, the same orbit counting for coloured cycles). Evidence: [log](../../research/species-foundations/cartesian-cycles-trees/log.md), [witness](../../research/species-foundations/cartesian-cycles-trees/witness.py), [findings](../../research/species-foundations/cartesian-cycles-trees/findings.tsv).

## 1. Fixed points of the cycle species

**Lemma 1.1 (independently proved).** fix C[σ] = 0 unless σ has a homogeneous cycle type k^m, and fix C[k^m] = φ(k)·k^{m−1}·(m−1)!.

*Proof.* A cyclic order on [n] is an n-cycle γ (its successor map), transported by conjugation; it is fixed by σ iff σ commutes with γ. The centraliser of an n-cycle is ⟨γ⟩, and γ^j has type d^{n/d} with d = n/gcd(j, n). So σ fixes some cycle only if σ is a power of an n-cycle, hence of homogeneous type. To count, double count the pairs (γ, j), γ an n-cycle and 0 ≤ j < n, with γ^j of type k^m: there are (n−1)!·φ(k) of them (for each γ, the j with n/gcd(j, n) = k), distinct j giving distinct powers. Conjugation acts transitively on the n!/aut(k^m) permutations of type k^m and preserves the counting, so each such σ lies in ⟨γ⟩ for (n−1)!·φ(k)·aut(k^m)/n! = φ(k)·k^m m!/(km) = φ(k) k^{m−1} (m−1)! cycles γ. ∎

*Source-stated, consistent.* Dividing by aut(k^m) = k^m m! gives the coefficient φ(k)/(km) of x_k^m, which is the expansion of (2.20) (p. 41; the same expansion is displayed on p. 54). *Computational evidence:* every σ ∈ S_n, n ≤ 6, and every cycle type for n = 7, 8 (witness §2).

## 2. The general law for F × C

**Theorem 2.1 (independently proved).** For every species F,

Z_{F×C} = Σ_{k,m≥1} (φ(k)/(km)) · fix F[k^m] · x_k^m.

*Proof.* fix (F × C)[σ] = fix F[σ]·fix C[σ] (componentwise transport; [cartesian-product](cartesian-product.md)). By Lemma 1.1 only types k^m survive, with coefficient fix F[k^m]·φ(k)k^{m−1}(m−1)!/(k^m m!) = φ(k) fix F[k^m]/(km). (fix F[σ] depends only on the type of σ by transport.) ∎

**Theorem 2.2 (orbit form; independently proved).** Isomorphism types of (F × C)-structures on n points correspond bijectively and canonically to orbits of ⟨c_n⟩ on F[n]: the type of (f, γ) corresponds to the ⟨c_n⟩-orbit of F[β]f, where β is any bijection with βγβ⁻¹ = c_n.

*Proof.* S_n acts transitively on C[n] (all n-cycles are conjugate) with stabiliser of c_n its centraliser ⟨c_n⟩. Every pair is isomorphic to one of the form (f′, c_n) (transport by β), and two such pairs (f′, c_n), (f″, c_n) are isomorphic iff some σ with σc_nσ⁻¹ = c_n carries f′ to f″, i.e. iff f′ and f″ lie in one ⟨c_n⟩-orbit. The choice of β is defined up to left multiplication by ⟨c_n⟩, which does not change the orbit. ∎

*Consequence.* By Burnside on ⟨c_n⟩ (c_n^j has type d^{n/d}, d = n/gcd(j, n), φ(d) values of j for each d | n):

(F × C)~_n = |F[n]/⟨c_n⟩| = (1/n) Σ_{d|n} φ(d) · fix F[d^{n/d}],

which is Theorem 2.1 evaluated at x_k = x^k. In words: *superposing a cycle turns unlabelled enumeration into necklace enumeration of F-structures.* For F = ℘ it is the binary-necklace count (1/n)Σ φ(d) 2^{n/d} of `bll-2013` Example 2.39 (pp. 52–53), there obtained from the series. For F = L, fix L[d^{n/d}] = 0 unless d = 1, giving (n−1)!, in agreement with the free-factor rule of [cartesian-product](cartesian-product.md): Lₙ × Cₙ = Xⁿ × Xⁿ/ℤ_n ≅ (n−1)!·Xⁿ. For F = S, fix S[k^m] = k^m m! (the centraliser), so Z_{S×C} = Σ φ(k) k^{m−1}(m−1)! x_k^m (only this series identity is checked, witness §4). *Computational evidence:* Theorem 2.1 against brute force for F ∈ {a, R, ℘, E, L, S, C}, all σ ∈ S_n, n ≤ 6 (witness §4).

## 3. Trees: which symmetries survive

**Lemma 3.1 (independently proved).** If a permutation σ of a tree's vertex set is an automorphism of the tree, then σ fixes a vertex or σ exchanges the two ends of one edge. Hence fix a[k^m] = 0 for k ≥ 3.

*Proof.* The centre (iterated leaf deletion, [dissymmetry-trees](dissymmetry-trees.md) §2) is defined from the graph alone, so σ preserves it: a central vertex is fixed; a central edge {u, v} is either fixed pointwise or has σu = v, σv = u. A permutation of type k^m with k ≥ 3 has no fixed point and no 2-cycle, so it fixes no tree. ∎

**Proposition 3.2 (independently proved).** For σ of type 2^m (n = 2m), fix a[σ] = 2^{m−1} m^{m−1}.

*Proof.* Let t be fixed by σ. By Lemma 3.1, σ has no fixed vertex, so σ inverts an edge {r, σr}; it is unique, since it is the central edge. Deleting it leaves two subtrees, the one T containing r and the one containing σr, and σ maps the first onto the second (it maps the component of r to the component of σr). So the vertex set S of T contains exactly one point of each 2-cycle of σ, and t = T ∪ σ(T) ∪ {{r, σr}}. Conversely, any choice of a transversal S of the 2-cycles (2^m choices) and a rooted tree (T, r) on S (m^{m−1} choices) yields a σ-invariant tree by the same formula: it is connected, has 2(m − 1) + 1 = n − 1 edges, and is mapped to itself by σ because σ² = id. The tree determines the unordered pair {(S, T, r), (σS, σT, σr)} and nothing more, so the correspondence is exactly 2-to-1: fix a[σ] = 2^m m^{m−1}/2. ∎

**Corollary 3.3 (independently proved).** Z_{a×C} = w₁(x₁) + w₂(x₂) with

w₁(x) = Σ_{n≥1} n^{n−3} xⁿ, w₂(x) = Σ_{m≥1} 2^{m−2} m^{m−2} x^m,

and w_k = 0 for k ≥ 3.

*Proof.* Theorem 2.1 with Lemma 3.1, fix a[1^n] = n^{n−2} (Cayley, `bll-2013` p. 54 and Example 2.32 ff.) giving (1/n)·n^{n−2}, and Proposition 3.2 giving (1/(2m))·2^{m−1}m^{m−1}. ∎

This proves the source's unproved assertion on p. 54 and supplies w₁, w₂. w₁(x) is the exponential generating series (a × C)(x) itself (the source's display), as it must be, since x₁ⁿ carries the labelled count. The rest of Z_a that the deferral mentions is Z_a = Z_R + Z_{E₂}∘Z_R − Z_R² ([dissymmetry-trees](dissymmetry-trees.md)); only its coefficients at x₁ⁿ and x₂^m enter Z_{a×C}, and computing Z_a by that recursion to degree 8 and taking the Hadamard product with Z_C reproduces Corollary 3.3 exactly; the recursion's coefficients also agree with brute-force fixed-point counts for every cycle type, n ≤ 7 (witness §6).

**Unlabelled count.** At x_k = x^k, the number of trees on the vertex set ℤ/n up to rotation is

n^{n−3} + [n even]·2^{n/2−2}(n/2)^{n/2−2} = 1, 1, 1, 5, 25, 222, 2 401, 32 832 (n = 1, …, 8).

*Computational evidence:* equal to the directly counted rotation orbits of labelled trees for n ≤ 8, and to directly canonicalised S_n-orbits of (tree, cycle) pairs for n ≤ 5 (witness §5). Integrality is visible: n^{n−3} is an integer for n ≥ 3, and at n = 2 the two halves 1/2 + 1/2 combine; at n = 1 the value is 1. Using dihedral instead of cyclic orbits (unoriented cycles) changes the counts from n = 4 on, as it should (witness §7, M5).

**Rooted trees.** An automorphism of a rooted tree fixes the root; with a homogeneous cycle type that forces k = 1, so Z_{R×C} = Σ_n (1/n)·n·n^{n−2} x₁ⁿ = Σ n^{n−2} x₁ⁿ and every R × C-structure is asymmetric: (R × C)~_n = n^{n−2} (witness §4).

## 4. What is open

- Whether `bll-1998` ch. 4 gives these formulas, by this route (centre, rotation orbits) or another, and on which page: **unknown**.
- For F with richer symmetry, which k contribute: Lemma 3.1 bounds k ≤ 2 for any species whose structures carry a canonical vertex-or-edge (as tree-like structures with a centre do); for graphs in general all k can occur. A record of Z_{G×C} for the species of graphs would need fix G[k^m] = 2^{(number of σ-orbits on 2-subsets)}; not attempted.
- No second reader.
