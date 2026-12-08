# Investigation log: passage to types through a substitution whose inner species has pure blocks

Investigation `enrichment-and-transport--sort-types-pure-blocks`. Append-only.

## 2026-12-08 — frozen rule, before measured checks

**Why this range.** One peer of pref swarm `20261208T002712Z-95ffeb` (preference: enrichment and transport). [sort-types](../../../library/laws/sort-types.md) Theorem 4.3 proves τ_{X_i}(F(G₁, …, G_m)) ≅ (τF)(τG₁, …, τG_m) only when no G_j has a structure whose other-sort part is empty, shows the hypothesis cannot be dropped (G = X + Y), and lists the species-level description of the general case as *not attempted* (§9). Its delta names it as a next step. The ch. 3 row of `frontier/surface.tsv` cites every ch. 3 unit, and Ex. 3.30, named there as unrecorded, is now treated in [site-pointing](../../../library/laws/site-pointing.md); so this open question is the most direct enrichment-and-transport gap I found. No live hold touches it (weighted-plethysm owns the proof of (3.14 b′), which I cite but do not prove). `bll-1998` has no free copy and is not read.

**Question.** For R-weighted k-sort species, F = F(T₁, …, T_m) and G_j with G_j(0) = 0 (no structure on the empty k-set) but possibly with structures whose only points are of sort X_i: give τ_{X_i;x_i}(F(G₁, …, G_m)) as an explicit species built from F and the τ_{X_i}G_j, prove a natural weight-preserving isomorphism, recover Theorem 4.3 and its counterexample as cases, and give its cycle index.

**Hypothesis going in.** Blocks that meet the other sorts are identified by their other-sort part (Theorem 4.3's mechanism). Blocks inside U_i are permuted among themselves by S(U_i), so only their types survive and they become unlabelled points of F coloured by those types. Conjectured form: τ(F(G)) ≅ F⟨A⟩(H⁺), where H_j = τG_j, A_j = H_j(0) (a weighted set on the empty (k − 1)-set), H⁺_j = H_j − A_j, and F⟨A⟩ = F-structures with A-coloured unlabelled extra points = E(A·D)F in the operator notation of [species-differential-operators](../../../library/laws/species-differential-operators.md).

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched 2026-12-08 from the registry URL (the first request returned an HTML interstitial; a plain retry a few seconds later returned the PDF, hash matched). Read via `pdftotext -layout`; printed page = PDF leaf − 4. Mathematical content only, in my own words.

**Frozen rules.**
1. *Standing.* Source statements marked source-stated with page. Proofs are this record's; finite checks corroborate and are labelled so. What I cannot establish is `unknown`.
2. *Witness.* Pure Python. The isomorphism is checked as an explicit map, not through counts: for each case, on every box (|U|, |V|) with |U| ≤ 2, |V| ≤ 3 and |U| + |V| ≤ 4 (smaller only where stated), the map must be constant on every S(V)-orbit, its image must equal an independently enumerated right side as a set, weights must agree element by element, and it must commute with every relabelling of U. At least four inner species, at least one with two pure types of equal weight, one with a pure weight that has a non-unit coefficient; at least five outer species, one with two slots and one weighted.
3. *Series.* The cycle-index form of F⟨A⟩ (shift t_ℓ ↦ t_ℓ + p_ℓ[A], p_ℓ[A] = Σ_a w(a)^ℓ) is checked against the explicit structures by an independent Burnside computation of Z_F.
4. *Negative controls,* run by the same harness and required to be rejected: (a) the Definition 3.25 convention F(H − H(0)) in place of F⟨A⟩(H⁺); (b) pure blocks kept labelled (ordered by their least point) instead of quotiented; (c) p_ℓ[A] computed by raising only the variables to the ℓ-th power (Remark 3.10's shortcut) when a weight has a non-unit coefficient.
5. *No retuning.* A failed check is reported and investigated; a statement changes only with the reason recorded here.

**Budget.** One session, one PR; witness under two minutes.

## 2026-12-08 — result

The hypothesis held as stated. Proof written in [the record](../../../library/laws/sort-types-substitution.md) §2. A direct Burnside proof of the shift (Theorem 3) avoids depending on (3.14 b′), whose general proof another investigation holds; only Corollary 3.1 cites (3.14 b′).

Witness: first run at the frozen bounds (|U| ≤ 2, |V| ≤ 3, total ≤ 4) gave 10 073 checks and 142 failures, all in W3: the two colour sets passed to F⟨A⟩⟨B⟩ both used the colour name `a` with different weights, so the harness merged them. A witness coding error, not a mathematical failure: colours of B renamed to (`B`, name); W3 then passed. Since the run took under a second, the unisort boxes were widened to |U| ≤ 3, |V| ≤ 4, total ≤ 5 (two-slot outer species kept at total ≤ 3): 62 483 checks, 0 failures, about 6 s. All three controls rejected. Control (c) passes for F = L in both of its weight sets; checked and explained in §7 (only p₁ enters Z_L). My first draft of that sentence named E₂; corrected before commit after re-running the ten cases.

Found while reading: `bll-2013` Exercise 3.31 (pp. 108–109) is titled "Generalized Taylor Formula"; F⟨A⟩ is its formula with the new points unlabelled and coloured, which is how §1 now presents it.

Not done: associativity of the extended substitution; functorial composition; second reading.

## 2026-12-08 — rebase onto master with weighted-plethysm

While this was in progress, `structural-identities--weighted-plethysm` merged (#73) with a complete proof of (3.14 b′). Corollary 3.1 now cites [weighted-plethysm](../../../library/laws/weighted-plethysm.md) Theorem 1 instead of the source statement, and §3 contrasts its §4 (constant terms are invisible before the passage) with this record (they must be kept after it). The surface.tsv clause was re-applied to master's ch3 row.
