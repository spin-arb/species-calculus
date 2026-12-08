# Investigation log: compositional factorisation of finite species

Investigation `construction-discovery--compositional-factorisation`, mechanism `ritt-right-factor`. Append-only. Draws on (provenance only) library/laws/species-division.md §8 ("Compositional factorisation", a Ritt-type theory), library/laws/compositional-roots.md §5 ("whether every coincidence F∘G ≅ F′∘G′ (same degrees) comes from colouring is `unknown`") and library/laws/substitution-cancellation.md, all at c5d992a.

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** For *finite* species (finitely many non-empty components, F[∅] = ∅, F ≠ 0) under substitution: (1) is a right factor of a given top degree unique up to colouring, i.e. does F∘G ≅ F′∘G′ with G, G′ of one top degree force G, G′ to be integer multiples of one species H, with F(cX) ≅ F′(c′X)? This would settle the compositional-roots `unknown` and is the species form of the classical uniqueness of a polynomial right factor of given degree up to a linear map. (2) Is the monoid of finite species under ∘ atomic, and do complete decompositions share a length, or a number of non-linear (degree ≥ 2) atoms? (3) Which coincidences relate decompositions with different degree sequences (the species form of Ritt's moves)?

**Plan.** Prove (1) by a top-down analogue of the one-block lemma on top components, reducing to the homogeneous case, which is settled by small-support probes without the count hypothesis by normalising marks. Decide (2) by proof or explicit counterexample. For (3), census degree 4 and degree 6 decompositions in a finite range and describe what is found; anything beyond that range stays `unknown`.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) only through definitions already located in the drawn-on records (Definition 1.3, p. 9; Definition 2.14, p. 37; p. 42). `bll-1998` not accessible: whatever it states is `unknown`. Ritt's theorems for polynomials are classical literature not admitted here; used only as motivation, no statement depends on them.

**Accuracy rule.** Independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite census never upgrades a general claim. Every mutation named in the witness must be detected, else replaced or removed with a note here.

**Budget.** One working session (about three hours), one integrated PR; witness under 10 minutes; degrees ≤ 6 (Burnside rings of S_n, n ≤ 6).

## Exploration and attempts

1. Homogeneous case (proved, record §1). Dividing the small-support mark identity of compositional-roots Lemma 1 by the total count removes F and leaves only ψ_G = m_G/|G|, so the support induction of compositional-roots Theorem 2 gives G′ = λG with no count hypothesis; left cancellation on ℚ-species then gives F = F′(λX). The colouring identity F(λX)∘G = F∘(λG) holds for rational λ directly from the mark formula (block orbits are orbits of Q̄).
2. Top-down step (proved, record §2). For a finite inner factor of top degree k and N = mk − δ (1 ≤ δ < k), only the top outer component contributes, a G_{k−δ}-block has the whole deficit, and the one-block lemma of species-division makes the unknown enter as (F_m′∘G_k)·G_{k−δ}; product cancellation on ℚ-species closes each step. A first formulation compared F′_m∘G′ with F_m∘G directly and stalled on the derivative's colour factor; writing F_m′ = λF′_m′(λX) (derivative of a colouring) resolved it. Lowest-degree formulations fail at once (X∘(X + X²) = (X + X²)∘X), so the theorem is stated for top degrees.
3. Lengths (proved, record §4). 4X² = X²∘2X = 2X∘2X∘X² was found by hand before any computation: non-invertible degree-one factors pass through substitution as colourings. The non-linear-factor count is the natural replacement; a possible counterexample would need an atom of top degree ≥ 4 whose colouring decomposes.
4. Listing (record §3). A first enumerator listed every species with the labelled counts fixed by the approximate root, and was far too slow for homogeneous degree-6 targets (S₃-sets of large size, many scalars; one census row of 240 composites ran for several minutes without finishing and was stopped). Two repairs: degree-one factors handled in closed form (A = T(X/k), bound k^D ≤ |T[D]|; a first bound used |T[1]| and missed inner factors 2X of targets with no degree-1 part, found because the census returned an empty decomposition set for 15 composites), and the top component read off normalised small-support marks (Lemma 2 run forwards). The census then ran in about 3 minutes.
5. Census (computational evidence). Degree 4, 3 600 composites: lengths {2}, {3}, {4}, {3, 4}, {4, 5}, non-linear count always 2. Degree 6, 1 440 composites (degree 2 and 3 factors in both orders, multiplicities ≤ 1): every composite has only decompositions of length 2 with two non-linear factors; degree-order coincidences only X²∘X³ = X³∘X² and X²∘(X + X³) = (X + 2X² + X³)∘X², the power move. No exception to the conjectured invariance.
6. Coprime colourings (computational evidence, record §5). Not proved; 42 coincidences among 9 448 coprime pairs in range, each factoring through F″.

## Results against the frozen rule

**Outcome.** Question (1) answered positively for finite species and proved (record Theorem 4), settling the compositional-roots `unknown`; (2) the monoid is atomic with an explicit bound, lengths are not invariant (proved counterexample), and invariance of the non-linear count is a conjecture with census evidence; (3) only power-move coincidences appear in the degree-6 range; a species form of Ritt's second theorem is not reached and is listed as not done.

**Witness.** See witness-output.txt for the final run: checks, time, and the three mutations. M3 was first detected by an incidental "kX is not a unit" check rather than by the length counterexample it targets; the length check was moved first so that the mutation is detected by what it is meant to break.

**Budget.** Within the frozen bound (one session, one PR).
