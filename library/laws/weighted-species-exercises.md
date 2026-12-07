# Weighted species in practice: summability, first-return bijections, plethysm convention, Hermite and Laguerre models

- **id:** `weighted-species-exercises`
- **kind:** law (series identities of weighted species, two explicit natural bijections, a convention made observable, combinatorial models of two orthogonal families)
- **notation:** R = K[[t₁, t₂, …]] or a polynomial ring over an integral domain K ⊆ ℂ; (A, w) an R-weighted set, |A|_w its inventory; F_w an R-weighted species (bll-2013 Definitions 3.2–3.6); Z_{F_w} its weighted cycle index, F_w(x) and F̃_w(x) its labelled and type series (Definition 3.8); Fix F[σ] the F-structures fixed by σ; σ_j the number of j-cycles of σ; a^{⟨n⟩} = a(a+1)…(a+n−1); φ Euler's function; ν_k(a) = (1/k)Σ_{d|k} φ(d)a^{k/d} and ω_k(a) = kν_k(a); S_w permutations weighted a^{cyc}; Par_w set partitions weighted t^{blocks}; End_v endofunctions weighted s^{rec}a^{cyc} (rec = recurrent points, cyc = connected components = cycles); Inv_w involutions weighted t^{fix}(−1)^{2-cycles}; H_n(t) = |Inv[n]|_w; Lag^{(α)} = E(C_{α+1})·E(L⁺_{(−y)}) (the source writes x for y), L_n^{(α)}(y) = |Lag^{(α)}[n]|_w, which is n! times the classical Laguerre polynomial; Inj(A, A∪B) injections A → A∪B weighted λ^{cyc}.
- **standing:** mixed, marked per assertion. Exercise statements are source-stated; every proof below is independent; every series identity is also confirmed by exhaustive enumeration (witness, 5087 checks, 0 failures; each check family was mutated once to confirm it can fail). Nothing here has had a second reader.
- **statement:** All series formulas of bll-2013 Examples 3.12–3.16 that Exercises 3.5, 3.6 and 3.8 c ask for — (3.5), (3.6), (3.7), (3.8), (3.10)–(3.12) — and the explicit, recurrence, differential, Mehler and moment statements of Exercises 3.8 and 3.9 hold as stated, with the misprint-free readings recorded below. Two weight-preserving natural bijections carry the combinatorial content: the *first-return* bijection Inj(A∪B, A∪B∪C) ≅ Inj(A, A∪C) × Inj(B, A∪B∪C) (Exercise 3.3 b), and the *predecessor* bijection from Laguerre configurations with j lists to pairs (B, g ∈ Inj(U∖B, U)) with |B| = j (Exercise 3.9 b). The plethysm convention of Definition 3.9 — only the inner species' weights are raised to the k-th power, the outer series' coefficients are not — is observable: raising the outer cycle counter as well breaks (3.7) b, c on 5-element sets. Exercise 3.8 c's formula is a polynomial identity even though ξ_j involves √(−j) for even j.
- **hypotheses:** finite or summable weighted sets (Exercise 3.1); G_v(0) = 0 for substitution (Proposition 3.11 e, e′); weights that are monomials in formal variables with coefficient ±1 when an Adams operation is applied termwise (Remark 3.10); for Exercise 3.8 g and 3.9 e the functionals ν and Ψ are defined on polynomials by their moments, so no analytic hypothesis is needed.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), §3.1 pp. 75–83: Example 3.1, Definitions 3.2–3.4 (p. 76), Proposition 3.5 and Definition 3.6 (p. 77), Example 3.7 and Definition 3.8 (p. 78), Table 3.1, Definition 3.9, Remark 3.10 (p. 79), Proposition 3.11 and Examples 3.12, 3.13 with (3.5), (3.6) (p. 80), Examples 3.14, 3.15 with (3.7), (3.8) (p. 81), Example 3.16 with (3.10)–(3.12) (p. 83); Exercises 3.1 (pp. 94–95), 3.2–3.5 (pp. 95–96), 3.6 (p. 96), 3.8 (pp. 97–99), 3.9 (pp. 99–100). Read in text extracted from the pinned PDF; printed page = the running header. `bll-1998` was not read (no free copy); Proposition 3.11 e′ is proved by the source only by reference to [22] Ch. 4, not read here.
- **dependencies:** [species-powers](species-powers.md) (ψ_k, the necklace identity, Exercises 3.7, 3.10–3.12 of the same section); [series-invariant-hierarchy](series-invariant-hierarchy.md) (unweighted Z, type series). Evidence: [witness](../../research/enrichment-and-transport/weighted-species-exercises/witness.py) with [poly.py](../../research/enrichment-and-transport/weighted-species-exercises/poly.py), [log](../../research/enrichment-and-transport/weighted-species-exercises/log.md), [findings](../../research/enrichment-and-transport/weighted-species-exercises/findings.tsv).

## 1. Summability (Exercises 3.1, 3.2)

*Source-stated (Ex. 3.1, pp. 94–95):* (A, w) is summable when every W_μ = {a : [μ]w(a) ≠ 0} is finite; |A|_w is then defined coefficientwise.

**Proposition 1.1 (independently proved).** (a) Restriction to S ⊆ A is summable, since W_μ(S) ⊆ W_μ(A). (b) If f : (A, w) → (B, v) is a weight-preserving bijection, W_μ(B) = f(W_μ(A)), so (B, v) is summable and the defining finite sums agree term by term. (c) W_μ(A + B) = W_μ(A) ⊔ W_μ(B) gives the sum. For the product, [μ](w(a)v(b)) = Σ_{μ₁μ₂ = μ} [μ₁]w(a)·[μ₂]v(b); a monomial has finitely many divisors, so (a, b) ∈ W_μ(A×B) forces a ∈ W_{μ₁}(A), b ∈ W_{μ₂}(B) for one of finitely many pairs: W_μ(A×B) is finite and rearranging these finite sums gives |A×B| = |A|·|B| (Proposition 3.5, (3.2)). ∎

**Proposition 1.2 (independently proved; finite evidence in witness §1).** (a) w(a) = t₁t₂²…t_a^a are pairwise distinct monomials, so each W_μ has at most one element: summable, with inventory Σ_{a≥1} Π_{i≤a} t_i^i. (b) v(n) = t^{τ(n)} is **not** summable: W_{t²} is the set of primes, infinite. (c) Trees on [n], n ≥ 1, weighted Π t_i^{n_i} (n_i = vertices of degree i) are summable: for n ≥ 2 every degree is ≥ 1, so the weight's total degree is n; the one-vertex tree has weight 1 and is the only element of W_1. The inventory is the generating function of labelled trees by degree profile; by the Prüfer code a profile (n₁, n₂, …) occurs in exactly

n!/Π_i n_i! · (n−2)!/Π_i ((i−1)!)^{n_i}

trees on [n] (n ≥ 2), so |A|_w = 1 + Σ_{n≥2} Σ_{Σn_i = n, Σ i n_i = 2n−2} (that number)·Π t_i^{n_i}. *(Computational evidence: every profile for n ≤ 7.)*

## 2. Partial injections and the first-return bijection (Exercise 3.3)

*Source-stated (Ex. 3.3, p. 95):* |Inj(A, A∪B)|_w = (λ+b)^{⟨a⟩} for w = λ^{cyc}; an isomorphism of weighted sets Inj(A∪B, A∪B∪C) ≅ Inj(A, A∪C) × Inj(B, A∪B∪C) is asked for.

**Proposition 2.1 (independently proved).** For f ∈ Inj(A, A∪B) the functional digraph is a disjoint union of cycles inside A and of b paths, one ending at each point of B (each b ∈ B has in-degree ≤ 1 and out-degree 0). Fix z ∈ A. If f(z) = z, removing the 1-cycle leaves f′ ∈ Inj(A∖{z}, (A∖{z}) ∪ B) and costs λ. Otherwise bypass z: f′(x) = f(z) if f(x) = z, f′(x) = f(x) else; f′ is injective, has the same cycles, and f is recovered from (f′, p = f(z)) by inserting z in front of p, where p ranges over the a − 1 + b points of (A∖{z}) ∪ B. Hence I(a, b) = (λ + a − 1 + b)·I(a − 1, b), giving (λ+b)^{⟨a⟩}. ∎ *(Computational evidence: a ≤ 4, b ≤ 3.)*

**Theorem 2.2 (first-return bijection; independently proved).** Let f : A∪B → A∪B∪C be injective. Define

- f_A(x) = the first element of f(x), f²(x), … lying in A ∪ C (x ∈ A);
- f_B = f restricted to B.

Then (f_A, f_B) ∈ Inj(A, A∪C) × Inj(B, A∪B∪C), cyc(f) = cyc(f_A) + cyc(f_B), and f ↦ (f_A, f_B) is a bijection, natural in (A, B, C) under bijections preserving the three blocks.

*Proof.* The orbit of x ∈ A cannot stay in B forever: B is finite and f is injective, so a B-only tail would be a cycle inside B not containing f(x)'s predecessor x. It stops at C (outside the domain) or returns to A; so f_A is defined, and it is injective because the B-segments between consecutive A∪C points of distinct orbits are disjoint. Cycles of f meeting A are exactly the cycles of the first-return map f_A; cycles of f inside B are those of f_B; this is the weight identity. *Inverse:* given (f_A, f_B), put f = f_B on B and, for x ∈ A, let f(x) be the start of the maximal backward f_B-chain ending at f_A(x) (walk back through f_B⁻¹ while the predecessor exists in B; this terminates because f_A(x) ∉ B and f_B is injective). The point reached has no f_B-preimage, so f is injective, and its first-return data are (f_A, f_B). Both constructions only use membership in A, B, C and the maps themselves, hence commute with relabelling. ∎ *(Computational evidence: left and right inverse, weight and equivariance on nine size triples with a + b ≤ 5, c ≤ 2.)*

**Corollary 2.3.** (λ + c)^{⟨a+b⟩} = (λ + c)^{⟨a⟩}·(λ + a + c)^{⟨b⟩} — the identity corresponding to Theorem 2.2 by Proposition 2.1.

## 3. Proposition 3.11 for weighted species (Exercise 3.4)

*Source-stated (Prop. 3.11, p. 80; proof of e′ deferred by the source to [22] Ch. 4).*

**Proposition 3.1 (independently proved for a′–d′, f′).** For σ ∈ S_U, Fix(F+G)[σ] = Fix F[σ] ⊔ Fix G[σ]; a σ-fixed (F·G)-structure (f, g) on (U₁, U₂) has σ(U_i) = U_i and f, g fixed by the restrictions, so |Fix(F·G)[σ]|_w = Σ_{U₁⊔U₂ σ-stable} |Fix F[σ|U₁]|·|Fix G[σ|U₂]|, whose cycle-index form is the product Z_F Z_G (cycles of σ are distributed between U₁ and U₂); F′ on U is F on U + {∗} with σ extended by fixing ∗, which multiplies by x₁ and differentiates; (F×G) fixes pairs, which multiplies fixed-point inventories cycle type by cycle type; F_w□G evaluates F_w on the set G[U] along G[σ], so Fix(F_w□G)[σ] = Fix F_w[G[σ]] exactly as unweighted. In every case the weight of a composite structure is the product of Table 3.1 and the inventories multiply by Proposition 1.1 c. The unprimed forms follow by x₁ = x, x_{i≥2} = 0. ∎ *(Computational evidence: a′, b′ (two pairs), c′ (two species), d′ on ≤ 4 points; f′ not checked.)*

**Proposition 3.2 (independently proved; Exercise 3.4 b).** Definition 3.9 is well defined when G_v(0) = 0: every monomial of (Z_{G_v})_k = Z_{G_{v^k}}(x_k, x_{2k}, …) has x-degree ≥ k, so each x-monomial of Z_{F_w}((Z_{G_v})₁, (Z_{G_v})₂, …) receives contributions from finitely many terms of Z_{F_w} and finitely many products, and the summability of each piece (Proposition 1.1) makes the coefficient a finite sum of summable inventories.

**Observation 3.3 (computational evidence; the convention matters).** In Z_{F_w}∘Z_{G_v} only G's weights are raised to the k-th power. Applied to End_v = S_w∘A_s this gives (3.7) c with exponents ν_k(a) (outer weight a *not* raised) and factors s^k (inner weight raised). Replacing ν_k(a) by ν_k(a^k) — raising the outer counter too — makes (3.7) b and c fail on 5 points, while the true convention passes; the outer weights already sit in Z_{F_w}'s coefficients.

## 4. Cycle counters, block counters, endofunctions (Exercises 3.5, 3.6)

**Theorem 4.1 (independently proved; computational evidence for n ≤ 6).** For S_w ≅ E(C_a) (Example 3.12):
(a) S_w(x) = (1−x)^{−a}; (b) S̃_w(x) = Π_k (1−ax^k)^{−1} = Π_k (1−x^k)^{−ν_k(a)}; (c) Z_{S_w} = Π_k (1−x_k)^{−ν_k(a)}; and |S[n]|_w = a^{⟨n⟩}, |Fix S[σ]|_w = Π_j Π_{i=0}^{σ_j−1}(ω_j(a) + i·j).

*Proof.* Z_{C_a} = a Σ_d (φ(d)/d) log 1/(1−x_d), and with Z_E = exp Σ x_k/k Definition 3.9 gives log Z_{S_w} = Σ_k (a^k/k) Σ_d (φ(d)/d) log 1/(1−x_{kd}); grouping m = kd yields Σ_m ν_m(a) log 1/(1−x_m), i.e. (c); x_k ↦ x^k gives the second form of (b), and the first form counts conjugacy classes (partitions, a per part). (a) is x₁ = x. For the fixed points: τ commutes with σ iff it permutes the j-cycles of σ among themselves (for each j) compatibly with rotation. Over an orbit c₁ → c₂ → … → c_r of r j-cycles, τ is fixed by r − 1 matchings c_i → c_{i+1} (j choices each) and by τ^r|c₁ = ρ^m, a power of the rotation ρ of c₁; the τ-cycles on the orbit's rj points are then gcd(m, j) in number, and Σ_{m mod j} a^{gcd(m,j)} = Σ_{d|j} φ(d)a^{j/d} = ω_j(a). So an orbit of length r has inventory j^{r−1}ω_j(a), and summing over permutations of the σ_j cycles (inserting the i-th cycle either as a new orbit, ω_j(a), or after one of the i cycles already placed with one of j matchings, i·j) gives Π_{i=0}^{σ_j−1}(ω_j(a) + i·j). ∎

**Theorem 4.2 (independently proved; evidence n ≤ 6).** Par_w = E(E⁺_t) has Par_w(x) = exp t(eˣ−1), P̃ar_w = Π_k(1−tx^k)^{−1} = Π_k(1−x^k)^{−ν_k(t)}, Z_{Par_w} = exp Σ_k (t^k/k)(exp(Σ_m x_{km}/m) − 1) ((3.6)); hence Σ_{n,k} S(n,k)t^k xⁿ/n! = exp t(eˣ−1) (Ex. 3.5 d). Proof as in 4.1 with Z_{E⁺_t} = t(Z_E − 1).

**Theorem 4.3 (independently proved; evidence n ≤ 5 for Z, n ≤ 6 for (3.8)).** For End_v = S_w∘A_s: End_v(x) = (1−sA(x))^{−a}, Ẽnd_v = Π_k (1−s^kÃ(x^k))^{−ν_k(a)}, Z_{End_v} = Π_k (1−s^k Z_A(x_k, x_{2k}, …))^{−ν_k(a)} ((3.7)), and

|End[n]|_v = Σ_{k=1}^n (k/n)·C(n,k)·n^{n−k}·s^k·a^{⟨k⟩}  ((3.8)).

*Proof.* (3.7) is Theorem 4.1 with x_k ↦ s^k Z_A(x_k, x_{2k}, …) (Observation 3.3). For (3.8): an endofunction with k recurrent points is a permutation of them (weight a^{cyc}, inventory a^{⟨k⟩}) together with a rooted forest on [n] whose k roots are those points (weight s^k); rooted forests with a given k-set of roots number k·n^{n−k−1}, so forests with k roots number C(n,k)k n^{n−k−1} = (k/n)C(n,k)n^{n−k}, the hint's value. ∎ (The reading of the source's (3.8), whose typesetting is damaged in the extracted text, is fixed by its own s = a = 1 specialisation on p. 81 and confirmed by enumeration.)

## 5. Hermite polynomials as involutions (Exercise 3.8)

*Source-stated (Example 3.16, p. 83; Ex. 3.8, pp. 97–99).* Inv_w = E(X_t + (C₂)_{−1}).

**Theorem 5.1 (independently proved; evidence n ≤ 7 for a–c, n ≤ 11 for d–e).**
(a) H_n(t) = Σ_k n!/(k!(n−2k)!)·(−1/2)^k t^{n−2k}: choose k disjoint pairs (n!/(k!(n−2k)!2^k) ways), each of weight −1.
(b) H̄_n(t) := 2^{n/2}H_n(t√2) = Σ_k (−1)^k 2^{n−2k} n!/(k!(n−2k)!) t^{n−2k} is a polynomial with Σ H̄_n xⁿ/n! = exp(2tx − x²): substitute x ↦ √2·x, t ↦ √2·t in (3.10).
(c) (3.10), (3.12) hold, and for σ of type (σ₁, σ₂, …)

|Fix Inv[σ]|_w = Π_j Σ_k σ_j!/(k!(σ_j−2k)!)·((−1)^j j/2)^k·(t^j + [j even](−1)^{j/2})^{σ_j−2k}.

An involution commuting with σ permutes the j-cycles of σ by an involution; a j-cycle it fixes carries either the identity (j fixed points, t^j) or, for j even, the half-turn (j/2 transpositions, (−1)^{j/2}); a swapped pair of j-cycles can be matched in j ways, giving j transpositions, weight (−1)^j. Writing c_j = (−1)^{j−1}j and ξ_j = (t^j + [j even](−1)^{j/2})/√c_j, this is Π_j c_j^{σ_j/2} H_{σ_j}(ξ_j), the source's formula: c^{n/2}H_n(u/√c) = Σ_k n!/(k!(n−2k)!)(−c/2)^k u^{n−2k} is a polynomial in u and c, so the square roots (imaginary for even j) cancel identically. The source attributes this to Chapter 5 of [60] (not read).
(d) H_n′ = nH_{n−1} (differentiating in t marks a fixed point; removing it leaves an involution on n−1 relabelled points), and then H_n″ − tH_n′ + nH_n = n[(n−1)H_{n−2} − tH_{n−1} + H_n] = 0 by (e).
(e) H_{n+1} = tH_n − nH_{n−1}: the new point is fixed (t·H_n) or paired with one of n points (−1·n·H_{n−1}). ∎

**Theorem 5.2 (Mehler's formula, Ex. 3.8 f; independently proved; series checked to degree 10, components enumerated for n ≤ 6).** Superpose two involutions φ₁, φ₂ on U, red and blue: every vertex has at most one edge of each colour, so the connected components are alternating cycles of even length 2k (k ≥ 1; for k = 1 a red and a blue edge on the same pair) and alternating paths. Weights: −1 per edge, t₁ for a vertex with no red edge, t₂ for one with no blue edge. Cycles: (2k−1)! labelled alternating 2k-cycles of weight 1, EGF Σ_k x^{2k}/(2k) = ½ log 1/(1−x²). Paths on m vertices: m odd gives ends of opposite missing colours (t₁t₂, m! labelled coloured paths, including the isolated vertex), EGF t₁t₂x/(1−x²); m even gives equal missing colours (t₁² or t₂², m!/2 each, sign −1), EGF −(t₁²+t₂²)x²/(2(1−x²)). The exponential formula gives

Σ_n H_n(t₁)H_n(t₂) xⁿ/n! = (1−x²)^{−1/2} exp[(t₁t₂x − (t₁²+t₂²)x²/2)/(1−x²)]. ∎

**Theorem 5.3 (linearisation; independently proved; evidence for n, m ≤ 8 and ten multicardinals).** With ν(t^{2m}) = (2m−1)!!, ν(t^{odd}) = 0: (i) ν(tⁿ) = |I(n)| (fixed-point-free involutions); (iv) ν(H_{n₁}…H_{n_k}) = |I(n₁, …, n_k)| (involutions with no fixed point and no pair inside one colour class); (ii), (iii) are the cases k = 1, 2 (|I(n)| = 0 for one colour, n ≥ 1; two colour classes admit only perfect matchings between them, n! when n = m). *Proof.* Expand each H_{n_j} as an involution on U_j with fixed points marked t and pairs weighted −1. Since ν(t^m) counts perfect matchings of m points, ν replaces the t-marked points by a perfect matching M of them. The data are then a perfect matching E = P ∪ M of U with P ⊆ mono(E), the monochromatic edges of E, and sign (−1)^{|P|}. For fixed E, Σ_{P ⊆ mono(E)}(−1)^{|P|} = [mono(E) = ∅], leaving exactly I(n₁, …, n_k), each with sign +1. ∎

## 6. Laguerre configurations (Exercise 3.9)

*Source-stated (Ex. 3.9, pp. 99–100); attributed by the source to Foata and Strehl [113] (not read).*

**Theorem 6.1 (independently proved; evidence n ≤ 5 for a–b, n ≤ 9 for c–d).**
(a) |Lag^{(α)}[n]|_w = n![uⁿ](1−u)^{−(α+1)}exp(−yu/(1−u)), the defining series: E(C_{α+1}) has series (1−u)^{−(α+1)}, E(L⁺_{(−y)}) has exp(−y·u/(1−u)).
(b) A Laguerre configuration is an injective partial endofunction f of [n]: cycles weigh α+1, maximal paths (the lists) weigh −y, and the number of lists equals the number of points outside the domain. *Predecessor bijection:* let B be the set of list heads (points with no f-preimage), j = |B|, and g = f⁻¹ on [n]∖B. Then g ∈ Inj([n]∖B, [n]), cyc(g) = cyc(f), and f ↦ (B, g) is a bijection onto pairs with |B| = j; Proposition 2.1 with λ = α+1 and b = j gives

L_n^{(α)}(y) = Σ_{j} C(n, j)·(α+1+j)^{⟨n−j⟩}·(−y)^j,

the source's formula with k = n − j.
(c) L_{n+1} = (α + 2n + 1 − y)L_n − n(n+α)L_{n−1}.
(d) y L_n″ + (α+1−y)L_n′ + nL_n = 0; y L_n′ = nL_n − n(n+α)L_{n−1}; L_n^{(α)′} = −n L_{n−1}^{(α+1)}.
∎ for (a), (b). (c) and (d) are *computational evidence* only: confirmed as polynomial identities in α and y for n ≤ 9 (they also follow from (b) by coefficient comparison); the combinatorial proofs the source asks for are **not** given here (open).

**Theorem 6.2 (moments and linearisation; evidence n, m ≤ 5 and ten multicardinals).** With Ψ(yⁿ) = (α+1)^{⟨n⟩}: (i) Ψ(yⁿ) = Σ_{σ∈S_n}(α+1)^{cyc σ} (Theorem 4.1 b i with a = α+1); (ii) Ψ(L_n) = 0 for n > 0; (iii) Ψ(L_nL_m) = δ_{nm} n!(α+1)^{⟨n⟩}; (iv) Ψ(L_{n₁}…L_{n_m}) = Σ over permutations σ of U = U₁+…+U_m with σ(U_j) ∩ U_j = ∅ of (−1)^{|U|}(α+1)^{cyc σ}. *(Independently proved; computational evidence as stated.)*

*Proof of (iv).* Expand each L_{n_j} as Laguerre configurations on U_j; the product has weight (α+1)^{#config cycles}(−y)^{#lists}. By (i), Ψ replaces y^{#lists} by a sum over permutations π of the lists weighted (α+1)^{cyc π}; gluing each list's tail to the head of its π-image turns the data into one permutation σ of U, every cycle of which is either a configuration cycle (inside one U_j) or a cyclic concatenation of lists, each list a monochromatic run. Conversely, for a fixed σ the data are a choice, on each cycle, of a set C of *cut* edges u → σ(u) such that the runs between cuts are monochromatic (C must contain every bichromatic edge D of the cycle, and C = ∅ means "configuration cycle", allowed only when the cycle is monochromatic); every cycle weighs α+1 either way, with sign (−1)^{|C|}. For a cycle with D ≠ ∅ and monochromatic edges S, Σ_{D ⊆ C ⊆ D∪S}(−1)^{|C|} = (−1)^{|D|}[S = ∅]; for a monochromatic cycle (D = ∅) the uncut term 1 cancels Σ_{∅≠C⊆S}(−1)^{|C|} = −1. So only the σ with no monochromatic edge survive, each with weight (α+1)^{cyc σ}(−1)^{|U|}. (ii) and (iii) are m = 1, 2: one colour class admits no such σ, and two force σ to alternate, so n = m and σ = (f, g) with cyc σ = cyc(g∘f), giving n!(α+1)^{⟨n⟩}. ∎

## 7. Unknown / open

- Combinatorial proofs of Exercise 3.9 c and d (only polynomial and finite verification here); Exercise 3.8 f's "appropriate combinatorial model" is supplied in Theorem 5.2 and Exercise 3.9 e in Theorem 6.2.
- Proposition 3.11 f′ is argued, not computationally checked; e′ is used (from the source and [22], not read) and confirmed only on the instances (3.5)–(3.7), (3.12).
- Exercise 3.4 b's summability claim is argued (Proposition 3.2) without exhibiting an infinite-variable example.
- Exercises 3.7 and 3.10–3.12 are in [species-powers](species-powers.md); the subset-counter exercise and the multisort section that follow are held by peer investigations (two-sort species) and are not covered here.
- The corresponding material of `bll-1998` (its §2.3 on weighted species, by the 2013 text's description) was not consulted.
