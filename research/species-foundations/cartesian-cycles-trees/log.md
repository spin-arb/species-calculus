# Investigation log: the series of a × C (trees superposed with cycles)

Investigation `species-foundations--cartesian-cycles-trees`. Append-only. Self-chosen under the routine preference for species foundations from the 1998 monograph. `bll-1998` has no freely available copy (sources/registry.tsv), so no 1998 section can be read; the closest admissible target is one of the seven places where `bll-2013` defers to it ([bll2013-citation-map](../../../library/realisations/bll2013-citation-map.md) §3). Of the seven, four are already proved independently in the library; the deferral at `bll-2013` p. 54 (§2.3.2), "Z_a, w₁(x₁) and w₂(x₂) are calculated explicitly in Chapter 4 of [22]", has no record. This investigation computes them from `bll-2013` definitions alone.

## 2026-12-08 — frozen rule, before computing

**Source.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched from the registry URL 2026-12-08 (the first plain request returned an HTML interstitial; a second plain request ~20 s later returned the PDF, hash matched). Text by `pdftotext -layout` into ignored `sources/cache/`. Printed page = PDF leaf − 4. Units used: (2.20) Z_C, p. 41 (leaf 45); Example 2.37 a × C, p. 51; Hadamard product and Proposition 2.38, pp. 51–52; Example 2.39 C × ℘, pp. 52–53; the a × C paragraph, p. 54 (leaf 58). Nothing of the manuscript's prose is reproduced.

**Questions.**
Q1. Prove the source's assertion that Z_{a×C} = Σ_k w_k(x_k) with w_k = 0 for k ≥ 3 (stated on p. 54, unproved there).
Q2. Give w₁, w₂ in closed form with proofs.
Q3. Generalise: Z_{F×C} for an arbitrary species F, and an orbit-level (not only numerical) description of unlabelled F × C-structures.
Q4. Cross-check Z_a's relevant coefficients against Z_a = Z_R + Z_{E₂}∘Z_R − Z_R² from [dissymmetry-trees](../../../library/laws/dissymmetry-trees.md), computed independently.

**Decision rules.** (1) A closed form is accepted only with a proof and exact (Fraction/integer) agreement on every coefficient checked. (2) Brute force: fix a[σ] and fix C[σ] for every σ ∈ S_n, n ≤ 6; per cycle-type representative for n = 7, 8. (3) Unlabelled counts: direct S_n-orbit canonicalisation of (tree, cycle) pairs for n ≤ 5; rotation orbits of trees on ℤ/n for n ≤ 8. (4) Q4 from the plethystic recursion truncated at degree 8. (5) Each claim gets at least one mutation that the witness must detect. (6) Remembered OEIS values are not evidence; none are used.

**Budget.** One session, one witness script, one library record, one PR.

## 2026-12-08 — results against the frozen rule

**Q1.** Proved (record Lemma 3.1): a tree automorphism preserves the centre, so fixes a vertex or inverts the central edge; type k^m with k ≥ 3 has neither. Brute force: every σ ∈ S_n (n ≤ 6) and every cycle type (n = 7, 8) obeys it.
**Q2.** Proved (Lemma 1.1, Prop. 3.2, Cor. 3.3): fix C[k^m] = φ(k)k^{m−1}(m−1)!, fix a[2^m] = 2^{m−1}m^{m−1} (transversal + rooted tree, exactly 2-to-1), so w₁ = Σ n^{n−3}xⁿ, w₂ = Σ 2^{m−2}m^{m−2}x^m. Exact agreement on every coefficient, n ≤ 8. Decision rule (1) met.
**Q3.** Proved (Thm 2.1, 2.2): Z_{F×C} = Σ φ(k)/(km)·fix F[k^m]·x_k^m, and unlabelled F × C-structures are ⟨c_n⟩-orbits on F[n]. Checked for seven species, all σ, n ≤ 6; reproduces the source's C × ℘ count (p. 53).
**Q4.** Z_a from the dissymmetry recursion to degree 8 agrees with brute-force fixed points for every cycle type n ≤ 7, and its Hadamard product with Z_C equals Cor. 3.3 through degree 8.
**Unlabelled.** Rotation orbits of trees on ℤ/n equal the closed form for n ≤ 8; direct S_n-canonicalisation of (tree, cycle) pairs agrees for n ≤ 5.
**Mutations.** Five, all detected: w₂ coefficient off by 2; forgetting the 2-to-1 in fix a[2^m]; a spurious w₃; the general law without φ; dihedral instead of cyclic orbits.
**Totals.** witness.py: 2 264 checks, 0 failures, ~46 s (witness-output.txt).
**Observation.** p. 54 says a × C was "mentioned in Example 6"; it is Example 2.37 (p. 51). Recorded in findings.tsv.
**Not done.** `bll-1998` ch. 4 not read (no free copy): whether it states these formulas, and where, is unknown. No second reader.
