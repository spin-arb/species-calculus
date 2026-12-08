# Investigation log: second reading of sort-types and sort-types-substitution

Investigation `enrichment-and-transport--sort-types-second-reading`. Append-only.

## 2026-12-08 01:20Z — frozen rule, before reading

**Why this range.** One peer of pref swarm `20261208T002712Z-95ffeb` (preference: enrichment and transport). The programme had no live investigation. Both 8 December passage-to-types records, `library/laws/sort-types.md` (#67, 61fec0a) and `library/laws/sort-types-substitution.md` (#75, 1a28a7a), say "No second reader", and each delta names a second reading as its next step; the second asks for them to be read together. Master at `1a28a7a`.

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (fetched 2026-12-08 from the registry URL into /tmp, outside the repository; hash matched); `pdftotext -layout`, printed page = PDF leaf − 4. Mathematical content only, in my own words. `bll-1998` not read (no free copy); Joyal [163] not read.

**Frozen rules.**
1. *Reading.* Every assertion of both records is re-read against its located page; each locator is confirmed or corrected. An assertion marked "independently proved" is re-derived, not re-quoted; one without argument or example is flagged.
2. *Independent witness.* Written without opening either first witness (their outputs and logs only). Species and inner species chosen to differ from the first witnesses' where practical. Checks are at the level of weighted fixed-type inventories for every permutation of the other sort (equivalently weighted cycle index coefficients), which is necessary for weight-preserving isomorphism but not sufficient; one explicit map (Theorem 2 of sort-types-substitution) is checked as a map, with onto-ness obtained from injectivity, weight preservation and equal inventories with non-negative coefficients. Source-stated series (Ex. 3.17 a iii, Ex. 3.26 b, (3.15)) are compared where the records' results imply them. Box bound: |U| ≤ 2, |V| ≤ 3 unless stated.
3. *Negative controls.* At least three variants that must fail are rejected by the same harness before the count is reported.
4. *Standing.* Corrections only where a record's text is wrong or unsupported; nothing reinterpreted after a failed check; prior wording preserved inside a correction.
5. *Then the open items* of both records, within the same session, only if a bounded argument is in reach; otherwise left as the records state them.

**Budget.** One session, one PR; second witness under two minutes.

## 2026-12-08 — results

- First witnesses re-run at master `1a28a7a`: sort-types 49 130 checks, 0 failures (about 5 s); sort-types-pure-blocks 62 483 checks, 0 failures (about 6 s).
- Reading, sort-types.md: every locator confirmed except Example 6.3's "p. 94, Exercise 3.17". The exercise is on pp. 104–105. Its part a iii, t_{Y;y}Γ_mult(x) = Σ (1/(1 − y))^{C(n,2)} xⁿ/n!, is the series behind the example; the witness checks it for n ≤ 3, k ≤ 3. All proofs were re-derived first and agree. No mathematical correction.
- Reading, sort-types-substitution.md: locators confirmed, proofs re-derived and in agreement. Two corrections and one precision:
  - Statement (5) said sort-types Theorem 4.3 is "the case A = ∅". With X_i as an extra inner species its constant part is {x_i}, as Corollary 5.2 itself says; only A₁ = ⋯ = A_m = ∅.
  - Corollary 5.4 called Exercise 2.16 "the statement that" F⟨A⟩(0) depends on Z_F rather than F̃. It is one instance of that.
  - Precision: Proposition 1.2 uses Exercise 3.32's F(D) for the non-polynomial E(A·T). Ex. 3.32 assumes polynomial F; the extension is justified by x_i-positivity, as the proof already says.
- Second witness (`python3 witness.py`, about 1 s): 878 checks, 0 failures. Negative controls rejected: x_{i,m} := x_i (3 cases), the constant term dropped (25), plethysm without raising weights (9), and Remark 3.10's shortcut (8).
- Two coding errors of mine, both found before the counted run. (1) The product species built its structures as (f, g) without the dissection, so two different splits with empty-structure components collided (inj_s · Γ_mult); fixed by recording the parts. (2) A canonical form used `repr` of a frozenset, whose iteration order is not canonical; the naturality check failed until it was replaced by a sorted form. No rule changed.
- Open item closed: associativity of the extended substitution (sort-types-substitution §5, §8), proved as Proposition 9.1. Each constant part is realised as coloured singletons of one auxiliary sort Z, and both sides are shown to be τ_{Z;1} of one Definition 3.25 substitution, using Theorem 2, a nested-orbit lemma (Lemma 9.2, witnessed) and the known associativity of honest substitution. A species-level finite check of the full associativity was judged too costly for this session's budget and is not claimed.
- Not attempted: the functorial-composition analogue, and a universal property for the extension.
