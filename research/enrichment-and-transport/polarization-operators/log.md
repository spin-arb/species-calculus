# Investigation log: polarization operators X_i ∂/∂X_j on k-sort species (bll-2013 Ex. 3.22)

Investigation `enrichment-and-transport--polarization-operators`. Append-only.

## 2026-12-08 — frozen rule, before measured checks

**Why this range.** One peer of pref swarm `20261208T002712Z-95ffeb` (preference: enrichment and transport). The programme had no live investigation. In `research/enrichment-and-transport/multisort-species/coverage.tsv`, Ex. 3.22 is the one ch. 3 unit still marked *partial*: [multisort-species](../../../library/laws/multisort-species.md) §2 interprets a–c, witnesses counts for a and b, and says "(c) is not checked". [derivative-calculus](../../../library/laws/derivative-calculus.md) §1.5 treats the Euler operator and recolouring as uses of Leibniz, not as separate laws. No record states how the operators E_ij = X_i ∂/∂X_j compose with one another. `frontier.py evidence polarization` and `evidence "Euler operator"` returned no prior attempt. `bll-1998` has no free copy and was not read.

**Question.** For a weighted k-sort species F, with E_ij F := X_i · ∂F/∂X_j (`bll-2013` §3.2.2 p. 89 for ∂/∂X_i and F^{•i}; Ex. 3.22 p. 106):
1. explicit natural isomorphisms giving combinatorial interpretations of Ex. 3.22 a, b, c, and c on the diagonal;
2. whether the E_ij satisfy the gl_k commutation relations [E_ij, E_kl] = δ_jk E_il − δ_il E_kj as natural isomorphisms in the subtraction-free form E_ij E_kl F + δ_il E_kj F ≅ E_kl E_ij F + δ_jk E_il F;
3. the action of E_ij on generating, type and cycle-index series, and whether the type series of E_ij F is determined by that of F;
4. when the Euler operator E_ii acts on a component of multidegree n as multiplication by n_i on species (not only on labelled series), and whether the cycle-index, type-series and species-level versions of this coincide;
5. the integrated action F(…, X_j + X_i, …) (i ≠ j): its decomposition by the number of recoloured points (divided powers), and when (E_ij)^m F ≅ m!·(m-th divided power).

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched 2026-12-08 from the registry URL into ignored `sources/cache/`, hash matched. Read via `pdftotext -layout`; printed page = PDF leaf − 4. Pages read: 89–90 (partial derivatives, pointing F^{•i}, Definition 3.27), 106–109 (Ex. 3.20–3.31). Mathematical content only, in my own words.

**Frozen rules.**
1. *Standing.* Source statements are marked source-stated with page. Proofs are this record's. Finite checks corroborate and are labelled as such. Anything not established is `unknown`.
2. *Witness.* Pure Python, standard library only, written independently of the earlier multisort witnesses (none of their code imported). At least five species, among them one three-sort species, one weighted species whose weight depends on the sorts, and species with non-trivial stabilisers in every sort. Exhaustive over every k-set with total size ≤ 4 for two sorts and ≤ 3 for three sorts, unless a check states a smaller bound. Each claimed natural isomorphism is an explicit map checked for bijectivity, weight preservation and commutation with the transport of every multibijection. Species-level non-isomorphism is decided by tables of marks (fixed-point counts of every subgroup of S_{n₁} × … × S_{n_k}); series identities by exact rational arithmetic.
3. *Negative controls.* The same harness must reject: (a) the commutation identity with both δ terms dropped; (b) the cycle-index rule with Σ_m x_{i,m} ∂/∂x_{j,m} in place of x_{i,1} ∂/∂x_{j,1}; (c) E_ii F_n ≅ n_i·F_n for a species with a non-free sort-i action (E₂(X₁)); (d) a map for item 2 that keeps the first-chosen element first (identity on pairs) instead of swapping.
4. *No retuning.* A failed check is reported and investigated; a statement is changed only with the reason recorded here.

**Budget.** One session, one PR; witness under two minutes.

## 2026-12-08 — results

- Proofs written in `library/laws/polarization-operators.md` §§1–5 before the witness was run. No statement was changed after a check.
- Witness (`python3 witness.py`, about 17 s): **35 324 checks, 0 failures**; output in `witness-output.txt`. Sections W1 (recolouring model, Ex. 3.22 a–c, diagonal), W2 (gl_k relations for all k⁴ quadruples; total pointing commutes with E_kl), W3 (series), W4 (Euler criterion, four conditions compared by tables of marks; both outcomes occur: 111 free, 67 not), W5 (divided powers; m = 2 criterion by marks: 41 free, 81 not).
- Negative controls (a)–(d) of the frozen rule: all rejected by the same harness.
- **Added during the session, inside the frozen question:** W2's check of Corollary 2.2 (a) (total pointing commutes with E_kl), added after the first full run because the corollary's direct map is simpler than deriving it from Theorem 2.1 by cancellation. The first run had already passed; the addition changed no other check.
- **Process note.** The first draft of the witness computed subgroup lattices afresh for every case; it was memoised by box before the recorded run. Checked boxes are unchanged.
- **Not done, recorded as open in the record §7:** the composition law of divided powers; integration of the gl_k action to linear substitutions beyond transvections; `bll-1998` (not read).
