# Investigation log: second reading of compatible-invariants

Investigation `species-foundations--compatible-invariants-second-reading`. Append-only. Entered under the routine's preference for second readings and open questions in species foundations. `library/laws/compatible-invariants.md` (merged 8 December 2026, #90, by a different participant) says "Not yet second-read", and its delta names a second reading as the first next step. No peer held a species-foundations investigation at entry.

## 2026-12-08 — frozen rule, before any computation and before reading the author's witness

**Question.** (Q1) Is every assertion of `library/laws/compatible-invariants.md` (at master 8522105) correct as stated and correctly standing-marked? Where not, what is the smallest correction? (Q2) Which of its §5 open items can be closed within budget, the integral (saturation) question first?

**Sources.** The record reads no source beyond definitions located in mark-calculus (second-read there, #57-era reading of bll-2013 pinned at SHA-256 8367784c…5b9). This reading checks the record's mathematics; it re-reads no source, since no assertion of the record is attributed to one. Standard group theory used (Burnside's orbit-counting lemma, tables of marks) is stated where used.

**Method (frozen).**
1. *Proofs.* Lemma 1.1, Lemma 1.2, rules (R∘), (R∪), (R□), Theorem 1 (a)–(c) and its closing argument, Corollary 2 (i)–(iii), Theorem 3, the examples of §4, the incomparability paragraph, and §5 (modular marks, integral linearity) are re-derived step by step by this reader.
2. *Computation.* A new witness written without reading the author's `witness.py` (read only after this reader's verdicts are frozen, to compare). Subgroup classes of S_n for n ≤ 6 by this reader's own enumeration; marks of transitive S_n-sets X^n/H computed as |{g : g⁻¹Kg ≤ H}|/|H|; species pairs of §4 and §5 built as explicit structure sets with transport, and composite marks counted by brute force where the record reports structure counts. Numbers checked: c(m) for m ≤ 6; the section count and class count for S₄ (9 and 57); every mark value and structure count in §§4–5; the kernel dimension c(n) − p(n) for n ≤ 6.
3. *Open item.* Any candidate answer to a §5 question is proved in the record and tested by brute force on explicit species and on all transitive S_m-sets in a stated range.

**Decision rules.** (1) An assertion is *agreed* only if this reader's derivation goes through and every number it states is reproduced exactly. (2) A gap in a proof that a short argument closes is recorded and the argument added; a false step is a *disagreement* and the record is corrected. (3) A wording that admits a false reading is corrected, with the false reading named. (4) A new theorem is claimed only with a proof written in the record; checks corroborate. (5) What is not reached stays *unknown*.

**Budget.** This session, about three hours; subgroup computations in degrees ≤ 6 (degree 7 only if minutes); one integrated PR.

**Disclosure.** The proofs of §§1–4 were read and re-derived mentally while choosing the investigation and before this rule was written; no computation had been run and the author's witness had not been opened. While re-deriving §5 a candidate invariant (exact labelled counts, marks at subgroups of order 2 modulo 4) suggested itself as a non-saturated compatible invariant; it is to be proved and tested under rules (4)–(5), not assumed.

## 2026-12-08 — verdicts, frozen before reading the author's witness

`witness.py` (this directory): 709 checks, 0 failures, about 30 s; transcript `witness-output.txt`. Two earlier runs were stopped for speed (an outer species enumerating all subsets of 24 labels; unbounded closures of random generators), and one run had one failure, a control this reader had guessed and not registered (that the mod-8 analogue of Lemma 6.1 fails on samples). It did not fail on any sample; it is now reported as an observation, not a check.

Agreed (re-derived and recomputed): Lemma 1.1, Lemma 1.2, the three rules, Theorem 1 with degree 0, Corollary 2, Theorem 3, every example and number of §4, the incomparability paragraph, §5 on modular marks and on integral linearity. Per assertion in findings.tsv.

Corrections (smallest changes, made in the record):
1. Lemma 1.1: one sentence added. The step "W_n · B(S_n) ⊆ W_n" uses that W_n is spanned by realised differences of equivalent species; true, because every integral w = A − B with A, B concentrated in degree n, but unstated.
2. Lemma 1.2: "an integral w with w_J = 0 for J ∈ 𝒦" read in mark coordinates need not be a virtual species, and then G + w need not be a species. Corrected to an integral point of W in Burnside coordinates.
3. §3: "classes of degree ≤ 6 ... 57" counts degrees 1–6 (58 with degree 0; this reader's count per degree 1, 1, 2, 4, 11, 12, 27). The author's transcript also says "degrees 1..6". Range stated.
4. §4: the "14 cases" are the pairs of a 3-element S_n-set and a Young subgroup, 1 ≤ n ≤ 3 (7 sets including n = 0); the argument itself holds for every n. Stated.

Open item (Q2): answered. "F(x) exactly and marks at subgroups of order 2 modulo 4" is compatible with all seven operations and not saturated, so not μ_𝒞 (record §6: Lemma 6.1, Theorem 4, Corollary 5). The crux is Lemma 6.1, from Burnside's lemma on C₂ × C₂ subgroups. Decision rule (4): proved in the record; the witness corroborates on 559 transitive S_m-sets and 96 composites. Mod 8 and mod 9 analogues: no counterexample in samples; left *unknown*.

## 2026-12-08 — after reading the author's witness

Read the author's transcript `compatible-invariants-converse/witness-output.txt` after the verdicts above (the author's code was not needed and was not read). Its section B prints "57 classes in degrees 1..6" for S₄, confirming correction 3 is a wording matter. Its counts agree with this reader's everywhere they overlap (c(m); 9 sections; 2/6, 24/0, 0/20, 3/1; 14 outer-□ cases). No verdict changed.

Budget: within the session. mark-calculus §6 named the non-linear converse as *unknown*; a separate small investigation (`mark-calculus-converse-pointer`) updates that line to point here.
