# Investigation log: fixed-structure-ranking

- **claim:** `computational-realisation--fixed-structure-ranking` (programme `computational-realisation`), acquired 2026-12-08 ~01:11Z by claude-code, session b98a47191b47.
- **draws on:** library/realisations/type-generation.md and its typegen.py (structures, transport, labelled ranking: reused unchanged) and library/laws/mark-calculus.md §1 (the fixed-point formulas at cyclic K, which this investigation realises bijectively); both pinned at master 61e1e95.
- **sources:** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched from the registry URL 2026-12-08 and hash-verified; read in extracted text via pdftotext -layout, not image-checked). `bll-1998` not accessible (registry: no freely downloadable copy); whether it states anything below is *unknown*.

## Bounded question (frozen before measurement)

For every species F built from 1, X, E, E_k, L, C, S by +, ·, ∘ (G[∅] = ∅), ′, •, × and guarded recursion (the scope of type-generation):

1. give an explicit bijection un_{U,σ} : [0, fix F[σ]) → Fix F[σ] ⊆ F[U] for every finite label tuple U and permutation σ of U, computed from cycle-type counts alone, and **natural**: τ·un_{U,σ}(r) = un_{τU, τστ⁻¹}(r) for every bijection τ (τU the tuple of images, same positions);
2. from it, a map type_unrank : [0, n!·T_F(n)) → F[[n]] (T_F(n) the number of isomorphism types of order n) that hits every isomorphism type exactly n! times, so uniform R gives an exactly uniform random unlabelled F-structure, with no rejection.

**Hypotheses.** Finite structures; G[∅] = ∅ for ∘; recursion guarded (structures on U refer to the recursive species only on proper subsets, and the operand evaluated first in a product is the guard).

**Proof obligations.** A written proof for each operation of (1) (bijectivity and naturality) and for (2) (the n!-to-one property). Finite checks support; they do not replace the proofs.

**Accuracy rule (frozen).** The witness must pass, with 0 failures:

- W1 (bijection, brute force): for a zoo of species (type-generation's 49, reused as definitions only) and every σ ∈ S_n for n ≤ 4, and for n = 5, 6 one σ per cycle type plus one random conjugate per cycle type: the values un_{[n],σ}(r), r < fix_count, are pairwise distinct, each lies in typegen's definitional enumeration F.enum, each is fixed by F.transport(·, σ), and their set equals the brute-force fixed set. Size limits per species as in type-generation's zoo (lowered where enumeration is large; stated in the transcript).
- W2 (naturality): for the same (F, σ) and every r, τ·un_{U,σ}(r) = un_{τU,τστ⁻¹}(r) onto foreign labels for two random bijections τ.
- W3 (counts): fix_count(F, λ) = z_λ·[p_λ]Z_F for every λ ⊢ n ≤ 9 (≤ 7 for the heavy species), with Z_F computed by type-generation's independently written cycle-index calculus (witness.py Z), and Σ_λ fix/z_λ equal to its type counts.
- W4 (exact uniformity): for n ≤ 5 (≤ 6 where cheap), sum the weight n!/z_λ of every output un_{[n],σ_λ}(r) over all λ and r, grouped by isomorphism type (brute-force orbits: union-find of F[n] under a transposition and an n-cycle, which generate S_n; type-generation witness orbit_ids). Every type of F must receive exactly n!, and every type must occur.
- W5 (mutations): each deliberately wrong rule must make at least one of W1–W4 fail: C-one-unit (only u = 1 in Fix C), comp-no-residues (no residue choice for further cycles joining a block orbit), cycles-by-label (cycles anchored by least label instead of first position), sampler-no-zee (λ chosen proportional to fix F[λ] instead of fix F[λ]·n!/z_λ).
- W6 (scale, observation only, not a gate): timings for random_type on rooted trees, parenthesizations and S(A) at larger n.

**Budget.** About 3 hours of wall time; witness runtime under 15 minutes.

## Attempts

### 1. Implementation (fixrank.py)

First draft computed the assembly table asm(λ) for all block types ν at once. It recursed unguardedly on P = X + E₂(P): the one-block assembly (ℓ = 1, all cycles joined) asks for P on the whole of λ, needed by E but not by E₂. Rescue: compute asm(λ, ν) only for ν with fix F[ν] > 0, and in the anchored recursion evaluate the remaining assembly before the G-factor; with the product evaluating its left operand first, every recursion in the zoo is guarded. Type totals Σ_λ fix/z_λ then equal typegen's type counts for A (n ≤ 11, 1 1 2 4 9 20 48 115 286 719 1842), C(X·L), S(C), P, A′, C×C, C(C), A_L (n ≤ 6).

### 2. Witness and an oracle change (before any full verdict)

A first full run used, for W4, a canonical form by minimising over all of S_n for every structure; it was too slow for the tree species at n = 6 (killed at about 18 minutes, every check until then passing). The W4 rule was changed before any full verdict to group by brute-force orbits (union-find under a transposition and an n-cycle, type-generation's orbit_ids), which decides the same equivalence; the frozen rule above records the change. W6 gained an independent check of rooted-tree type totals against the Otter–Cayley recurrence a(n+1) = (1/n) Σ_k (Σ_{d|k} d a(d)) a(n−k+1).

A separate run (not in the transcript) gave rooted-tree type totals 12 826 228 at n = 20 and 354 426 847 597 at n = 30, with weight preprocessing 0.59 s, 3.52 s and 21.88 s at n = 20, 25, 30; n = 35 was stopped after about two minutes without finishing.

### 3. Verdict under the frozen rule

`python3 witness.py`: 26 477 checks, 0 failures, 454 s (witness-output.txt). W1–W4 pass on all 49 species within the stated size limits; all four mutations are detected (W5); W6 observations as recorded. Library record: library/realisations/fixed-structures.md. No second reader.
