# Investigation log: second reading of "Species fixed by differentiation"

Investigation `structural-operations--derivative-fixed-points-second-reading`. Append-only. Draws on library/laws/derivative-fixed-points.md at master e14c616 (provenance only; the record itself is a declared path of this lease, so corrections land in it directly).

## 2026-12-07 — question, rule and budget (acquired about 22:08Z)

**Question** (lease text). Independent second reading of library/laws/derivative-fixed-points.md (G′ ≅ G iff G ≅ aE + bΩ): re-derive the classification, check each proof step and locator against `bll-2013`, fix disagreements, then take its open rows if budget remains.

**How chosen.** Launch preference: second readings of the records merged on 7 December, then the open questions and exercises they leave. Of the 7 December records, structured-words-and-relations already had a second reading (#43) and structured-words-condensation one on §§1–5. The rest say "no second reader". This one was chosen because its main results are complete proofs that a reader can check end to end, and because it leaves three open rows (§4 multisort cycle index, §7 G′ ≅ mG, §8 virtual species) that a second reader is well placed to attack.

**Sources.** `bll-2013`, fetched 2026-12-07 from the registered URL; SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 matched; text by `pdftotext -layout` outside the repository. Printed page = PDF page − 4. `bll-1998` has no freely available copy and is not read.

**Rule (frozen before reading).** (i) Every locator is checked against the extracted text of the pinned copy. (ii) Every proof step is re-derived by hand, not by reading the first reader's witness. (iii) An error is anything false as stated, including a count or uniqueness claim; a wording that is true but loose is recorded as a clarification. Each error is corrected in the record, with the old claim named in the second-reading note, never silently. (iv) Independent finite checks are written fresh (no code shared with the first witness), with ranges stated; they are computational evidence only. (v) The first witness is re-run unchanged and its result recorded.

**Budget.** One session inside the 4-hour lease and one integrated PR. Open rows are attempted only after the reading is finished; any row not settled stays `unknown`.

## 2026-12-07 — the reading

**Locators.** All agree with the pinned text: Definition 2.14 (p. 37, PDF 41), Definition 2.22 (p. 43, PDF 47), Exercise 2.36 (p. 68, PDF 72; as printed it states E(H)·(F′ + H′·F) = (E(H)·F)′ with no hypothesis on H, consistent with the record's "omitted hypothesis"), §3.2 (from p. 84, PDF 88), Exercise 3.21 (p. 106, PDF 110). The word "virtual" occurs in `bll-2013` only in the bibliography (entry [334], Yeh, p. 130), so the source does not define virtual species.

**First witness.** Re-run unchanged at e14c616: 76 255 checks, 0 failures.

**Step-by-step.**
- §1 Ω: definition, two structures in every degree, action by sign, Z_Ω, Ω(x) = 2e^x, type series 1/(1 − x) + 1 + x: all agree. The well-definedness and naturality of φ agree. Clarification: in the inverse of φ the permutation π is not unique (any π sending the position of ∗ to n + 1 works, and f is then determined); the class [f, sgn(π)ε] is independent of the choice by the orbit relation. **Error:** "Ω′ ≅ Ω has two natural isomorphisms" is false as a count. Natural transformations of species act degree by degree, and each Ω_n has exactly two S_n-automorphisms (identity and negation), so Aut(Ω) ≅ ∏_{n≥0} C₂ and the natural isomorphisms Ω′ → Ω form a torsor under it: uncountably many. Appending ∗ last and first are two of them, differing by negation exactly in odd degrees. Corrected in the record.
- Lemma A: agrees (core of H, normal subgroups of S_N for N ≥ 5, N! > m!).
- Theorem 1: every step agrees: restriction towers, bounded size, large degrees via Lemma A, constancy by uniqueness of the E/Ω decomposition for n ≥ 2, low degrees, non-canonical assembly, uniqueness from degree ≥ 2. The restriction of Ω_{n+k} to S_n is Ω_n also for n ≤ 1 (two trivial points), which the low-degree step needs; the record's notation section covers it.
- §3 Lemma C and Theorem 2: agree, including the coefficient of x₁^n (|G_{n+k}|/n! on both sides) and the twin pair 2·X⁴/D₄ + X⁴/A₄ versus X⁴/V₄ + 2E₄ (re-checked: equal permutation characters, different marks). The 2E_{≡0} + Ω_{≡1} example agrees.
- §4 Θ(T), Theorem 3: agree. The index estimate |S_n : H ∩ (S_n × 1)| ≤ |S_n × S_m : H| holds because (S_n × 1)H ⊆ S_n × S_m. The non-splitting argument for Ω(X + Y) at bidegree (2, 2) agrees (it also needs |B[2]| = 1, which follows from the size 2).
- §5 weighted: agrees.
- §6 Theorem 4: agrees. Clarification: "both E and Ω give e^h" should read "E gives e^h and Ω gives 2e^h". Corrected.
- §7: agrees.

**Verdict.** No error in any theorem, proof or locator. One false count (the natural isomorphisms Ω′ ≅ Ω) and two loose wordings, all corrected in the record.

## 2026-12-07 — open rows

**§4 multisort cycle-index analogue: settled negatively.** The single-sort proof works because the large-degree parts are sums of E_n and Ω_n, which have no cycle-index twins (Lemma C). In two sorts the large-degree parts are inflations of C₂ × S_m-sets along sgn × id, and C₂ × S_m is not cyclic, so those sets can have twins. With m = 2, C₂ × S₂ is the Klein group V = ⟨ι, τ⟩, and P = V/1 + 2·V/V and Q = V/⟨ι⟩ + V/⟨τ⟩ + V/⟨ιτ⟩ are non-isomorphic V-sets with the same permutation character (sizes 6, every involution fixing 2 points). Inflating P in even X-degrees and Q in odd ones gives a two-sort species

G = [Ω(X)·L₂(Y) + 2E(X)·E₂(Y)]_{X-even} + [E(X)·L₂(Y) + Ω(X)·E₂(Y) + Ω(X + Y)_{·,2}]_{X-odd}

(Y-degree 2 only). Inflations of V/1, V/V, V/⟨ι⟩, V/⟨τ⟩, V/⟨ιτ⟩ are Ω(X)L₂(Y), E(X)E₂(Y), E(X)L₂(Y), Ω(X)E₂(Y) and Ω(X + Y) respectively in X-degree ≥ 2, and the same formulas hold in X-degrees 0 and 1 (both give 2L₂(Y) + 2E₂(Y)). Then Z_{∂G/∂X} = ∂Z_G/∂x₁ = Z_G, but ∂G/∂X ≇ G in every bidegree (n, 2) with n ≥ 2. Proof written into the record, §4.

**§8 virtual species: settled.** In the ring of virtual species (formal differences, not defined in `bll-2013`), E is invertible, and G′ = G iff K := E^{−1}·G has K′ = 0 (from (E^{−1})′ = −E^{−1}). So the virtual solutions are exactly E·K with K in the kernel of the derivative, that is degree-wise in the kernel of restriction B(S_n) → B(S_{n−1}) of Burnside rings. That kernel has rank 0, 1, 2, 7, 8 for n = 1, …, 5 (computed). Example: K = Ω₂ − 2E₂ gives G = E·Ω₂ − 2E·E₂ with G′ = G, which is not aE + bΩ for any integers a, b (degree 2 forces a = −2, b = 1; degree 3 then differs at the mark of S₃). So virtual solutions abound, and Theorem 1 is the statement that among them the actual species are exactly aE + bΩ.

**§7 G′ ≅ mG.** Not attempted beyond the reading: the budget went to the two settled rows. Stays `unknown`.

**Witness (written before running, frozen design).** witness.py in this directory, no shared code with the first witness: (1) Ω from its orbit definition, labels, action by sign, fixed points, n ≤ 5–6; (2) the count of S_n-equivariant bijections Ω′_n → Ω_n (exactly 2 per degree), and the sign (−1)^n of the shift; (3) Lemma A over all subgroups of S₅; the S₄ twin pair by permutation characters and marks; (4) the two-sort counterexample: functoriality, equal bivariate fixed-point counts per pair of cycle types (the multisort cycle index), non-isomorphism through the conjugation-invariant pattern of stabilisers modulo A_n, for n ≤ 5, and a negative control (forgetting the X-sign changes the character); (5) the virtual solution's marks over all subgroup classes of S_n, n ≤ 5, against the marks of its derivative, and against −2E + Ω; the kernel ranks. Run: 10 892 checks, 0 failures, about 6 s.
