# Investigation log: observational evaluation of natural transformations

- **investigation:** species-foundations--observational-evaluation (run 20261208T120036Z-0e2b38, entered from the recurring `synthesise` preference)
- **pins:** master a7b3bd2370654e1e58d7b7867a861d128c4fb82f. Draws on library/laws/noncommutative-evaluation.md (Lemma 3.1), library/laws/cartesian-exponential.md §7, library/laws/mark-gaps.md (normalisers, Weyl groups), library/realisations/type-generation.md §2 (automorphism groups by operation), all at that pin.
- **sources:** no source page is read or cited for a new assertion; the question is the programme's own. Definitions of species, transport and automorphism group are those already located in the dependencies (`bll-2013` Def. 1.4, p. 9).

## Bounded question (frozen before work, 2026-12-08)

The library knows that a natural transformation α : F → H is a choice, per isomorphism type t of F, of an H-structure fixed by Aut(f_t) (noncommutative-evaluation Lemma 3.1; cartesian-exponential §7). Evaluating α at an arbitrary f by that description needs a representative f_t and a transporter τ with F[τ]f_t = f. The question: **when can α_U(f) be evaluated from an observation of f alone, specifically from the subgroup Aut(f) ≤ Sym(U), without constructing a representative, a transporter or any intermediate species; and how many natural maps F → H admit such evaluation?**

## Hypotheses

Species of finite structures, one degree n at a time (every statement is degreewise). "Observation" means a natural transformation ω : F → O; the principal case is ω = Aut : F → Sub, Sub[U] the set of subgroups of Sym(U) transported by conjugation.

## Obligations and budget

- Prove: (A) factorisation through any natural ω is equivalent to constancy on ω-fibres, the factor being automatically natural; (B) counts |Nat(F, H)| = Π_[K] |Fix H[K]|^{m_K} and |Nat_Aut(F, H)| = Π_[K] |Fix H[N(K)]|, with m_K the multiplicity of the molecular component X^n/K of F_n; (C) the criterion for every α to be Aut-evaluable; (D) the universal criterion (into every H) is injectivity of Aut on F[U].
- Witness (finite checks, frozen): species E, L, C, S, Par, ℘, E•, Inv, End, Gr (simple graphs), E₂·E_{n−2}-style products via ℘ restricted, for n ≤ 4 (n ≤ 5 where |F[n]| ≤ 2 000). For each pair (F, H) from a fixed list and each n: (W1) the two count formulas against brute-force enumeration of all natural maps when |Nat| ≤ 20 000 (each enumerated map checked natural over all of S_n, and its Aut-factorisation tested directly on fibres); (W2) criterion (C) against (W1)'s brute-force verdict; (W3) criterion (D) against the all-H verdict over the target list plus the two witnesses of the proof (2E and S_n/K + E); (W4) named examples. Controls that must be detected: (M1) N(K) replaced by K in the Aut-count; (M2) m_K replaced by 1 in the Nat-count; (M3) criterion (C) without the m_K ≥ 2 clause.
- Budget: one session; witness run under 10 minutes. Failure of any check falsifies the statement as written; record and repair, never silently drop.
- Not in scope: complexity of computing Aut(f) (the observation itself); observations other than Aut beyond Lemma A.

## Attempts

(appended below)

### Attempt 1 (2026-12-08): proofs and witness

Proved Lemma 1.1, Lemma 2.0, Theorems 2.1–2.3 and Proposition 3.1 (record §§1–3). Wrote witness.py to the frozen rule. Brute force counts equivariant maps orbit by orbit along the generators (0 1) and (0 1 … n−1), with no Aut/Fix/normaliser computation; the Aut-evaluable count couples orbits sharing a directly computed stabiliser.

Deviation from the frozen rule, recorded: the rule said "each enumerated map checked natural over all of S_n"; the witness instead checks equivariance on generators of S_n (sufficient by functoriality) and counts per orbit, which is exhaustive without listing the product of all maps. Cases whose coupled Aut-evaluable enumeration exceeds 200 000 choices are printed as "not compared" (eleven endofunction cases at n = 4), not dropped silently.

First run: 4 failures, all "coset target End n=4", caused by the cap returning None and the tuple comparison treating it as a mismatch — a witness defect, not a counterexample. Repaired by comparing the Nat count always and the Aut count only when computed. Second run: 2 078 checks, 0 failures; controls M1, M2, M3 detected in 84, 101, 77 cases; about 20 s. Transcript witness-output.txt.

Verdict: the frozen obligations (A)–(D) are proved and their finite checks pass; Proposition 3.1 was added after the frozen rule (it arose from the L and C rows of W1), proved by hand and checked by W1's zero counts for n ≤ 5.
