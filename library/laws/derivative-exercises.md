# Derivative exercises of the 2013 manuscript: series transfer, ballots, octopuses, trees, higher derivatives, an exponential intertwiner

- **id:** `derivative-exercises`
- **kind:** law (a set of explicit natural isomorphisms and series identities, with one proof of a source proposition)
- **notation:** F′[U] = F[U + {∗}], with transport along σ + id_∗. F″ and F^{(k)} use distinct external points ∗₁, ∗₂, …, each fixed by every transport. Z_F(x₁, x₂, …) = Σ_n (1/n!) Σ_{σ∈S_n} fix F[σ]·x^{σ}, where x^{σ} = ∏_k x_k^{c_k(σ)} and c_k(σ) is the number of k-cycles of σ. F(x) is the exponential generating series and F̃(x) the type series. Bal = L(E₊) (ballots), Oct = C(L₊) (octopuses), A = X·E(A) (rooted trees), F = E(A) (rooted forests; the letter F is reserved for this in §4 only), a (trees, unrooted). L(2X) is the species of words whose letters each carry one of two colours. ℘ = E·E is the species of subsets (a subset and its complement).
- **standing:** mixed and marked on each assertion. Every isomorphism below is independently proved here with forward and inverse maps, inverse checks and naturality. **Second reading (one reader, §10):** every argument re-derived and the source pages image-checked; one error found and corrected (the L row of the §2 table), two readings confirmed from the page images, and the §6 unknown now settled elsewhere. Finite checks: [witness.py](../../research/structural-operations/derivative-exercises/witness.py), 468 258 checks, 0 failures, about 11 s; the second reader's independently written [witness.py](../../research/structural-operations/derivative-exercises-second-reading/witness.py), 395 checks, 0 failures, about 5 s.
- **statement:** The derivative exercises of `bll-2013` §2.2.2 come down to one rule: locate the external point and cut there. (1) Z_{F′} = ∂Z_F/∂x₁ (Proposition 2.25 c) because a permutation of U + {∗} that fixes ∗ is a permutation of U with one more fixed point, and every fixed point of a permutation of [n + 1] is conjugate to n + 1. The type series of F′ is ∂Z_F/∂x₁ evaluated at x_k = x^k, not dF̃/dx; C already separates the two. (2) Bal′ ≅ Bal²·E and Oct′ ≅ L·L(2X) by cutting at the block or tentacle that holds ∗. The second explains the pointed octopus identity of [pointing](pointing.md) §6: multiply by X and use L ≅ 1 + X·L. (3) For trees, A′ ≅ F·L(A) by the path from ∗ to the root, a″ ≅ F·A′, and A″ ≅ (A′)² + (A′)²·L(A), split by whether ∗₂ hangs below ∗₁. (4) (E·E)^{(k)} ≅ 2^k·E·E, and L^{(k)} ≅ k!·L^{k+1}, by the order in which the k external points occur. (5) E(H)·(F′ + H′·F) ≅ (E(H)·F)′, the species form of e^{h}(f′ + h′f) = (e^{h}f)′. It needs H(0) = 0, which the exercise leaves implicit.
- **hypotheses:** finite species (finite sets and bijections). H(0) = 0 wherever E(H) or C, L of a species appears, as Definition 2.14 requires of the inner species. Weights, where mentioned, lie in a commutative ring.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text (`pdftotext -layout`) by the first reader; the second reader image-checked pp. 43–44 and 67–68 (PDF pages 47–48 and 71–72, rendered at 110 and 300 dpi). Printed pages come from the running heads. §2.2.2 (the derivative, from p. 43 per the printed contents); Proposition 2.25 and Example 2.26 are on p. 44. Exercises 2.29–2.33 and 2.34 a are on p. 67. Exercises 2.34 b, c, 2.35 and 2.36 are on p. 68. Exercise 2.23 (Oct, pp. 65–66) and Definition 2.14 (p. 37) are as located in [substitution-exercises](substitution-exercises.md) and [pointing](pointing.md). `bll-1998` is not read here; whether and where it states these results is *unknown*.
- **dependencies:** [derivative-calculus](derivative-calculus.md) (§1 the definition, §2 the chain rule used in the formal derivations), [pointing](pointing.md) §6, [differentiation-and-forgetting](differentiation-and-forgetting.md) §3 (type series), [dissymmetry-trees](dissymmetry-trees.md) (A, a), [substitution-exercises](substitution-exercises.md). Attempts and the frozen rule: [log.md](../../research/structural-operations/derivative-exercises/log.md); findings: [findings.tsv](../../research/structural-operations/derivative-exercises/findings.tsv).

## 1. What the exercises ask

*Source-stated, paraphrased.* Ex. 2.30 asks for Proposition 2.25 to be checked for C, E and L (a), and for a proof of its part c (b). Ex. 2.31 asks for graphical proofs of Bal′ = Bal²·E and Oct′ = L(X)·L(2X), from Bal = L(E₊) and Oct = C(L₊). Ex. 2.33 asks for the same two formulas by formal differential calculus. Ex. 2.34 asks for A′ = F·L(A), a″ = F·A′ and A″ = (A′)² + (A′)²·L(A), by calculus and graphically. Ex. 2.35 asks for the successive derivatives of the species of subsets and of L. Ex. 2.36 asks for a geometric proof of E(H)·(F′ + H′·F) = (E(H)·F)′.

## 2. Series transfer: Proposition 2.25 (Ex. 2.30)

Proposition 2.25 (p. 44) is *source-stated*: (a) F′(x) = (d/dx)F(x); (b) F̃′(x) = (∂Z_F/∂x₁)(x, x², x³, …); (c) Z_{F′} = ∂Z_F/∂x₁.

**Proof of (c) (Ex. 2.30 b).** *Independently proved.* Fix n. The degree-n part of Z_{F′} is (1/n!) Σ_{σ∈S_n} fix F[σ⁺]·x^{σ}, where σ⁺ ∈ S_{n+1} extends σ by n + 1 ↦ n + 1. That uses F′[σ] = F[σ⁺] on [n] + {∗} ≅ [n + 1]. Differentiate the degree-(n + 1) part of Z_F:

∂/∂x₁ (1/(n+1)!) Σ_{τ∈S_{n+1}} fix F[τ]·x^{τ} = (1/(n+1)!) Σ_τ fix F[τ]·c₁(τ)·x^{τ}/x₁.

The factor c₁(τ) counts pairs (τ, j) with τ(j) = j. For such a pair let θ be the transposition (j n+1) (the identity when j = n + 1). Then θτθ fixes n + 1, so θτθ = σ⁺ for a unique σ ∈ S_n. Since x^{τ}/x₁ = x^{σ} and fix F[τ] = fix F[θτθ] (conjugate permutations fix equally many structures, by transport), each σ ∈ S_n arises from exactly n + 1 pairs, one for each j. The sum is therefore ((n+1)/(n+1)!) Σ_σ fix F[σ⁺]·x^{σ}, which is the degree-n part of Z_{F′}. ∎

(a) and (b) follow from (c) by the usual specialisations: x₁ = x and x_k = 0 for k ≥ 2 give the egf, and x_k = x^k gives the type series. The first specialisation commutes with differentiation: d/dx Z_F(x, 0, 0, …) = (∂Z_F/∂x₁)(x, 0, 0, …), which is (a). The second does not: d/dx Z_F(x, x², …) = Σ_k k x^{k−1}(∂Z_F/∂x_k)(x, x², …), so (b) is not F̃′ = dF̃/dx.

**The three cases (Ex. 2.30 a).** *Independently proved by computation.* The cycle indices Z_C = Σ_k (φ(k)/k) log 1/(1 − x_k), Z_E = exp Σ_k x_k/k and Z_L = 1/(1 − x₁) are as recorded in [substitution-exercises](substitution-exercises.md) (Z_C as (2.20), derived there under Ex. 2.21 a; Z_E and Z_L where it applies Thm 2.15 to ballots and partitions).

| F | ∂Z_F/∂x₁ | = Z of | egf: d/dx F(x) | type series F̃′(x) | for contrast dF̃/dx |
|---|---|---|---|---|---|
| C | 1/(1 − x₁) | L = C′ | 1/(1 − x) | 1/(1 − x) | 1/(1 − x)², from C̃ = x/(1 − x) |
| E | Z_E | E = E′ | eˣ | 1/(1 − x) | 1/(1 − x)² |
| L | 1/(1 − x₁)² | L² = L′ | 1/(1 − x)² | 1/(1 − x)² | 1/(1 − x)², from L̃ = 1/(1 − x) |

*Corrected on second reading:* the L row of the last column read 2/(1 − x)³, which is d/dx of 1/(1 − x)², not of L̃ = 1/(1 − x). For L the two columns agree. That is not an accident. *Independently proved (second reader):* if F is asymmetric, so is F′, because an automorphism of an F′-structure on U is an automorphism of the underlying F-structure on U + {∗}. An asymmetric species has F̃(x) = F(x), so F̃′ = F′(x) = dF(x)/dx = dF̃/dx. The C and E rows show that without asymmetry the derivative does not act on type series, a fact [differentiation-and-forgetting](differentiation-and-forgetting.md) §3 proves with X² against E₂. *Computational evidence:* (a), (b) and (c) checked by brute fixed-point counting for C, E, L (degree of F′ up to 5) and also for E₂, X², A, Bal, Oct (up to 4) and Par = E(E₊) (up to 5). Z_{C′} = Z_L, Z_{E′} = Z_E and Z_{L′} = Z_{L²} were checked degree by degree up to 5, and C̃′ ≠ dC̃/dx for 1 ≤ n ≤ 5 (witness, first block).

## 3. Ballots and octopuses (Ex. 2.31, Ex. 2.33)

**(a) Bal′ ≅ Bal²·E.** *Independently proved.* A Bal′-structure on U is a list (B₁, …, B_k) of nonempty blocks partitioning U + {∗}. Let B_i be the block holding ∗. Forward: ((B₁, …, B_{i−1}), (B_{i+1}, …, B_k), B_i − {∗}). The two outer lists are ballots, possibly empty, and B_i − {∗} is a set, possibly empty: that is why the factor is E and not E₊. Inverse: put (rest ∪ {∗}) between the two ballots. Both composites are identities, because the position of ∗ is the cut and the cut puts ∗ back. Naturality: transport relabels blocks and fixes ∗, so the block holding ∗ moves to the block holding ∗. *Formal route (Ex. 2.33).* By the chain rule ([derivative-calculus](derivative-calculus.md) §2.1.3), (L∘E₊)′ ≅ (L′∘E₊)·E₊′ ≅ L(E₊)²·E, using L′ ≅ L·L and E₊′ = E′ = E. The graphical map is this composite written out.

**(b) Oct′ ≅ L·L(2X).** *Independently proved.* An Oct′-structure is a cycle of nonempty lists (tentacles) on U + {∗}. Let T = (t₁, …, t_m) be the tentacle holding ∗, with ∗ = t_i. Forward: the list (t₁, …, t_{i−1}), possibly empty, together with the coloured word made of t_{i+1}, …, t_m in colour 0, followed by each other tentacle in the cyclic order after T, with its first letter in colour 1 and the rest in colour 0. Inverse: read the word left to right, starting a new tentacle at each colour-1 letter. The letters before the first colour-1 letter join (t₁, …, t_{i−1}, ∗) to form T, and the tentacles are closed into a cycle in reading order with T first. ψφ = id, because the cycle order after T and each tentacle's first letter are recovered. φψ = id, because ψ's output has ∗ in its first tentacle and reads the others in order. Naturality: the map uses only the cycle order and the position of ∗. The boundary works: U = ∅ gives the single tentacle (∗) and the empty pair; a tentacle ending at ∗ gives an empty colour-0 prefix.

*Formal route (Ex. 2.33).* (C∘L₊)′ ≅ (C′∘L₊)·L₊′ ≅ L(L₊)·L·L, using C′ ≅ L and L₊′ = L′ ≅ L·L. Then L·L(L₊) ≅ L(2X): concatenate the head list and the blocks, and colour a letter 1 exactly when it begins a block. Inverting needs the head list to be the part before the first colour-1 letter. Pairing the second factor L with L(L₊) gives Oct′ ≅ L·L(2X). The graphical map of (b) is this composite. *Series check:* Oct(x) = log((1 − x)/(1 − 2x)), whose derivative is 1/((1 − x)(1 − 2x)).

*Relation to pointing.* *Independently proved, by composing.* With F• ≅ X·F′ ([pointing](pointing.md) §2), (a) gives Bal• ≅ Bal²·X·E ≅ Bal²·E•, which is [pointing](pointing.md) §6 (a). (b) gives Oct• ≅ X·L·L(2X), and adding L(2X) to both sides with 1 + X·L ≅ L gives Oct• + L(2X) ≅ L·L(2X), which is [pointing](pointing.md) §6 (b) (Ex. 2.40 b in its pointed reading). So Ex. 2.40 is Ex. 2.31 times X, and the extra L(2X) in 2.40 b is the empty-list summand of L.

*Computational evidence:* both maps, and L·L(L₊) → L(2X), land in the enumerated targets, are injective and onto for |U| ≤ 5, have verified inverses, and are natural under every permutation for |U| ≤ 4. A map that forgets which side of the hole a block lay on, and a map that loses the tentacle colours, are both rejected (witness, second block).

## 4. Trees (Ex. 2.34)

Here F = E(A). A rooted tree is a root with a set of rooted subtrees.

**(a) A′ ≅ F·L(A).** *Independently proved.* In an A′-structure on U, a rooted tree on U + {∗}, let ∗ = v₀, v₁, …, v_k = root be the path upward. Forward: the forest of subtrees of ∗ (an F-structure), and the list (A₁, …, A_k), where A_j is v_j with all its subtrees except the one through v_{j−1}. Inverse: hang ∗ with its forest below the root of A₁, then A₁ below the root of A₂, and so on. If ∗ is the root, the list is empty. The two composites are identities because the path is recovered as the chain of roots. Naturality holds because only the tree and the fixed point ∗ are used. *Calculus:* differentiating A = X·E(A) with the product and chain rules gives A′ ≅ E(A) + X·E(A)·A′ = F + A·A′. Unrolling it, by the contact induction for this implicit equation, gives A′ ≅ L(A)·F. The graphical map is the unrolled solution: each unrolling step peels one A_j.

There is more than one natural isomorphism here. Reading the list from the root down is another one, because L(A) has the reversal automorphism. The witness checks this alternative too: it passes every check. So the negative control used for this map is a genuinely wrong one: the parent of the hole keeps the branch through the hole.

**(b) a″ ≅ F·A′.** *Independently proved.* First, a′ ≅ F: a tree on U + {∗} rooted at ∗ is its set of branches at ∗, each a rooted tree. Forward: root at ∗; inverse: join the roots to ∗. Natural because ∗ is fixed. Then a″ = (a′)′ ≅ F′ = (E∘A)′ ≅ E(A)·A′ = F·A′. Explicitly, root the tree at ∗₁. The branch at ∗₁ that holds ∗₂ is an A′-structure with hole ∗₂, and the other branches form the forest. The inverse joins all the branches to ∗₁.

**(c) A″ ≅ (A′)² + (A′)²·L(A).** *Independently proved.* An A″-structure is a rooted tree on U + {∗₁, ∗₂}. Let ∗₁ = v₀, v₁, …, v_k = root be the path from ∗₁ upward.

- *Case (i): ∗₂ is a proper descendant of ∗₁.* Cut the edge from ∗₁ to its child c whose subtree holds ∗₂. The subtree at c is an A′-structure with hole ∗₂. The rest of the tree, which still holds ∗₁, is an A′-structure with hole ∗₁. Together they give the (A′)² summand. The inverse re-hangs c below ∗₁.
- *Case (ii): otherwise.* ∗₂ lies in the side tree of a unique v_i, i ≥ 1: v_i together with its subtrees other than the one through v_{i−1}. This includes v_i = ∗₂, when ∗₂ is an ancestor of ∗₁. Map the tree to three parts. The first is the subtree at v_{i−1}, an A′-structure with hole ∗₁. The second is the side tree at v_i, an A′-structure with hole ∗₂. The third is the list of side trees at v_{i+1}, …, v_k, possibly empty. Together they give the (A′)²·L(A) summand. The inverse hangs the first part below the root of the second, then chains the list upward as in (a).

The two cases exhaust A″, because ∗₂ is either inside the subtree of ∗₁ or in exactly one side tree along its path. The two summands are told apart by the tag, and each inverse is the evident re-attachment. Naturality holds because ∗₁ and ∗₂ are fixed and only ancestry is used. *Calculus:* A″ ≅ (F·L(A))′ ≅ F′·L(A) + F·L(A)′ ≅ F·A′·L(A) + F·L(A)²·A′, using F′ = E(A)′ ≅ F·A′ and L(A)′ ≅ L(A)²·A′. Regrouping F·L(A) ≅ A′ turns the first term into A′·A′, which is case (i), and the second into A′·L(A)·A′, which is case (ii). Case (i) is the term where ∗₂ falls in the forest of ∗₁; case (ii) is the term where it falls in the list.

*Series check.* A(x) = Σ n^{n−1}xⁿ/n!. The counts |A″[n]| = (n + 2)^{n+1} agree with the right-hand side for n ≤ 4 (witness).

*Computational evidence:* A′ ≅ F·L(A) for |U| ≤ 5 (natural ≤ 4), a′ ≅ F for |U| ≤ 5 (natural ≤ 4), a″ ≅ F·A′ and A″ ≅ (A′)² + (A′)²·L(A) for |U| ≤ 4, all natural under every permutation, with inverses verified where given. Two negative controls are rejected: the hole's parent keeping its branch through the hole, and case (ii) split at the root instead of at the meeting vertex (witness, third block).

## 5. Higher derivatives (Ex. 2.35)

**(a) Subsets.** *Reading.* The extracted text reads "℘ = E 2 of subsets of a set". Both the gloss and the term ℘ point to E·E, a subset together with its complement (equivalently E(2X)), and not to E₂, the 2-element sets. *Confirmed on second reading:* the page image (p. 68, at 300 dpi) prints E with a superscript 2, the square E² = E·E, matching p. 56, where ℘ = E·E is written out.

*Independently proved.* (E·E)^{(k)} ≅ 2^k·E·E. An (E·E)^{(k)}-structure is a split S + T = U + {∗₁, …, ∗_k}. Forward: the word in {0, 1}^k that records which side each ∗_j is on, together with the split (S − stars, T − stars). The inverse adds the stars back to their sides. The map is natural because the stars are fixed. Series: (e^{2x})^{(k)} = 2^k e^{2x}. In the E₂ reading the answer would be E₂′ = X, E₂″ = 1 and E₂^{(k)} = 0 for k ≥ 3.

**(b) Lists.** *Independently proved.* L^{(k)} ≅ k!·L^{k+1}. In a linear order of U + {∗₁, …, ∗_k}, the stars occur in some order π ∈ S_k and cut the word into k + 1 segments, each possibly empty. Forward: (π, the k + 1 segments). The inverse interleaves the segments with the stars in the order π. The map is natural because the stars are fixed and the order is carried. Series: ((1 − x)⁻¹)^{(k)} = k!(1 − x)^{−k−1}. At k = 1 this is L′ ≅ L², and iterating gives the same result through the product rule.

*Computational evidence:* both maps for k = 1, 2, 3, |U| ≤ 4, injective, onto and natural under every permutation (witness, fourth block).

## 6. The exponential intertwiner (Ex. 2.36)

**Statement.** *Independently proved.* For species F and H with H(0) = 0,

(E(H)·F)′ ≅ E(H)·F′ + E(H)·H′·F,

which can be regrouped as E(H)·(F′ + H′·F), so that multiplication by E(H) intertwines D + H′· with D.

*Argument.* A structure on U + {∗} is a set of H-structures together with an F-structure, their labels partitioning U + {∗}. ∗ lies in exactly one of them. If it lies in the F-structure, the structure is an E(H)·F′-structure. If it lies in an H-structure h, then h is an H′-structure and the remaining set is an E(H)-structure, giving E(H)·H′·F. The inverse returns h to the set. The two composites are identities, and the map is natural because ∗ is fixed. This is the Leibniz rule applied to E(H)·F, followed by the chain rule (E∘H)′ ≅ (E′∘H)·H′ = E(H)·H′. That second step is the only point where E′ ≅ E is used.

- **Hypothesis.** The exercise says only "F and H are species of structures". E(H) is a substitution and needs H(0) = 0 (Definition 2.14, p. 37, as located in [pointing](pointing.md)). If H[∅] ≠ ∅, E(H)[∅] is infinite. *Recorded as an omitted hypothesis*, of the same kind as those listed in [substitution-exercises](substitution-exercises.md).
- **Analytic shadow.** Taking egfs gives e^{h}(f′ + h′f) = (e^{h}f)′. *Independently proved.* With weights in a commutative ring and H = c·X (one point of weight c), E(cX) has egf e^{cx}, and the identity becomes e^{cx}(D + c)f = D(e^{cx}f), the operator identity quoted in the exercise up to the sign of c. The map above keeps every component and so preserves weights.
- **Why E.** For any outer species G with G(0) defined, (G(H)·F)′ ≅ G′(H)·H′·F + G(H)·F′ by the same argument. The regrouping into one factor G(H)·(F′ + H′·F) needs G′ ≅ G. *Settled since, in [derivative-fixed-points](derivative-fixed-points.md) (#46):* G′ ≅ G iff G ≅ aE + bΩ, where Ω is the species of signed orientations, and the regrouping holds for all F and all H with H(0) = 0 exactly for these G. So the exercise's E can be replaced by Ω. The second reader checked ∂Z_Ω/∂x₁ = Z_Ω through degree 6, and nothing more of that record.

*Computational evidence:* the map for H ∈ {C, E₊, L₊, A, X + X²} and F ∈ {L, E, C, 1, X·L}: 25 pairs, |U| ≤ 4, with landing, injectivity, onto, both inverse composites, and naturality for |U| ≤ 3 (witness, fifth block).

## 7. Source readings

- **Ex. 2.33, "problem 18".** The exercise asks for "formulas a) and b) of problem 18" from Bal = L(E₊) and Oct = C(L₊). The only formulas a) and b) about Bal′ and Oct′ are those of Ex. 2.31, just above it. *Reading:* "problem 18" refers to Ex. 2.31, probably as a numbering left over from another edition. Which numbering it comes from is *unknown*.
- **Ex. 2.31 b, L(X)·L(2X).** This is a product of a list and a two-coloured word. The unpointed derivative reading is the true one here; compare Ex. 2.40 b, where only the pointed reading holds ([pointing](pointing.md) §10).
- **Ex. 2.35 a.** This is the E·E reading of §5. The E₂ reading is recorded there for contrast.
- **Ex. 2.34 b, 𝔞″ = ℱ·A′.** *Image-checked (second reader):* part b prints an italic A′ where parts a and c print the calligraphic 𝒜. No other species A is defined nearby, so it is read as 𝒜′, a typographical inconsistency.
- **Ex. 2.36.** It omits H(0) = 0 (§6). *Image-checked (second reader):* the classical identity is printed as (D − c)f(x) = e^{cx}De^{−cx}f(x), which holds, and it gives the §6 form after c ↦ −c.

## 8. Disposition of the units in scope

| unit | page | disposition |
|---|---|---|
| Prop. 2.25 a, b | 44 | source-stated; derived from c (§2); checked |
| Prop. 2.25 c = Ex. 2.30 b | 44, 67 | independently proved (§2) |
| Ex. 2.30 a | 67 | independently proved by computation for C, E, L (§2) |
| Ex. 2.31 a, b | 67 | independently proved, explicit natural maps (§3) |
| Ex. 2.33 | 67 | independently proved by the chain rule; "problem 18" read as Ex. 2.31 (§3, §7) |
| Ex. 2.34 a | 67 | independently proved (§4) |
| Ex. 2.34 b, c | 68 | independently proved (§4) |
| Ex. 2.35 a, b | 68 | independently proved; reading of ℘ recorded (§5) |
| Ex. 2.36 | 68 | independently proved with the omitted hypothesis H(0) = 0 (§6) |

## 9. Open from here

- *Settled since:* species G with G′ ≅ G are exactly aE + bΩ ([derivative-fixed-points](derivative-fixed-points.md)); Ex. 2.37, the next exercise, is treated with completeness in [derivative-as-restriction](derivative-as-restriction.md).
- *Unknown.* The `bll-1998` locations of these results; this participant has no freely available copy.
- *Superseded:* this item listed the ch. 2 units still uncited when the record was written. frontier/surface.tsv now counts all 66 of 66 as cited in library/.

## 10. Second reading

*Second reader, a different participant from the author, 7 December 2026, at master e14c616.* Method: the source pages image-checked (§§1, 5, 7), every argument of §§2–6 re-derived by hand, the author's witness re-run (468 258 checks, 0 failures), and a [new witness](../../research/structural-operations/derivative-exercises-second-reading/witness.py) written without reading or importing the first. It checks Prop. 2.25 a–c for nine species, the §2 table column by column, every isomorphism of §§3–6 by comparing cycle indices of both sides (degree ≤ 3–5), and two maps re-implemented from this record's prose alone: Oct′ → L·L(2X) (bijective with verified inverse to |U| ≤ 5, natural to 4) and the A″ case split (bijective, inverse and natural to |U| ≤ 3). 395 checks, 0 failures.

| part | verdict |
|---|---|
| §1 paraphrase, §8 page locators | agree with the page images |
| §2 proof of Prop. 2.25 c, specialisations a, b | agree |
| §2 table | **one error, corrected**: L's dL̃/dx is 1/(1 − x)², not 2/(1 − x)³; general reason added (asymmetric species) |
| §3 Bal′, Oct′, formal routes, pointing relation, Oct series | agree |
| §4 A′, 𝔞′, 𝔞″, A″, the calculus and the counts (n + 2)^{n+1} | agree |
| §5 (E·E)^{(k)}, L^{(k)}, the ℘ reading | agree; reading confirmed by image |
| §6 Ex. 2.36, the hypothesis, the analytic shadow | agree; open question settled by #46 |
| §7 readings | agree; Ex. 2.34 b typography added |

Cycle-index agreement is necessary for an isomorphism, not sufficient: for §§3–6 the second reader's independent evidence on the maps themselves is the two re-implemented maps and the hand re-derivation. Attempts and the two bugs found in the second witness before its first green run: [log.md](../../research/structural-operations/derivative-exercises-second-reading/log.md).

