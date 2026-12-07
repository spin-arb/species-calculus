# Investigation log: second reading of the derivative-calculus record

Investigation `structural-identities--derivative-calculus-second-reading`. Append-only.

## 2026-12-07 23:10Z — frozen rule, before reading

**Question.** Does library/laws/derivative-calculus.md (merged 7 December 2026, #33, read at master cc16e51) hold, assertion by assertion, against the `bll-2013` pages it cites and against the arguments it gives? Then its three open items (§7): a statement containing both masters; the multisort cycle-index form of master A; master A over commutative semirings.

**How chosen.** Launch preference of this run: bll-2013 ch. 1 and ch. 2 records without a second reader, then the open questions of the 7 December second readings. Every bll-2013 unit is now cited (re-ran research/species-foundations/denominators-2013/inventory.py at cc16e51: ch1 34/34, ch2 66/66, ch3 35/35), so the preference reduces to second readers. The substitution-exercises, ch1-exercises and associated-series second readings were acquired by other participants minutes before this claim, and species-axioms-and-cycle-types is held by another investigation; derivative-calculus (§2.2.2 and §3.2.2 material) was free. This reader did not write the record or its witness.

**Source standing of the record.** The record read no source directly (its log, 09:05Z): every locator is "as recorded in" another record. This reading checks each `bll-2013` locator against the page itself. `bll-1998` is not freely available; its locators are not checked here and stay as the record states them ("as recorded").

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07 23:05Z), extracted text for pp. 43–46, 67, 76–80, 89, 90, 106, 108–109; page images (90 dpi) for pp. 46, 89, 106 (leaf = page + 4). Library records the derivative-calculus record cites.

**Reading rule (frozen).** Full re-read, not a sample: each `bll-2013` locator compared with the page; each *source-stated* assertion compared with the printed statement, including its scope (sorts, weights, hypotheses); each *independently proved* argument re-derived before reading the record's version (forward and inverse maps, naturality, weights, empty-block boundary); each *as recorded* item checked only for agreement with the cited record's current text; the existing witness re-run. Disagreements are fixed in the record, never silently.

**Rule for open items.** A result enters the record only with a complete hand proof; finite checks illustrate. An independent witness (new code, not importing the record's) checks the explicit isomorphism, naturality and weight preservation in the free commutative monoid of weights, and any new series identity, on every 2-sort box of total size ≤ 4 for the chosen species, with mutation controls.

**Budget.** One working session (about three hours), one PR.

## 2026-12-07 23:45Z — second reading, against the frozen rule

**Method.** Source hash re-verified (8367784c…445b9). Read pp. 43–46, 67, 76–80, 89, 90, 106, 108–109 in extracted text and pp. 46, 89, 106 as images. Re-derived each argument before reading the record's version. Re-ran research/structural-identities/derivative-calculus/witness.py at cc16e51: 30 097 checks, 0 failures (W4 totals 324 + 207 + 11 = 542 structures, as the record says). Wrote witness.py here without importing the first witness.

**Locators (`bll-2013`).** Def. 2.22 p. 43; Example 2.24 pp. 43–44 (C′ = L); Prop. 2.25 p. 44 (a–c, with c′ the x₁-derivative); Example 2.27 p. 45 (E′ = E and L′ = L²); Remark 2.29 p. 46 (chain, sum, product rules; image); Ex. 2.32 p. 67 (explicit isomorphisms for all three rules); §3.1 Defs 3.2–3.9 pp. 76–79, Table 3.1 p. 79, Prop. 3.11 p. 80; §3.2.2 p. 89 (∂/∂X_i with weight kept; two-sort chain rule stated; image); Ex. 3.21–3.22 p. 106 (image); Ex. 3.31–3.32 pp. 108–109. All agree except E′ = E, which the record placed under Example 2.24. `bll-1998` locators not checked.

| record | reading | verdict |
|---|---|---|
| §1 definition, four readings, mixed partials | as printed on pp. 43, 89; table rows agree with the cited records' current text | agree |
| §2 theorem: φ, ψ, inverse checks, naturality, weights | re-derived; ψ's empty W case and G_r(0) = 0 handled; commutativity used only in the last line | agree |
| §2 "relation to the records" | Ex. 3.21 b is stated for arbitrary m, k (image p. 106), not m = k = 2; p. 89 is the weighted m = k = 2 statement | **corrected** |
| §2.1.1–2 sum, Leibniz as instances | substitution sees only G₊, H₊: instances only when G(0) = H(0) = 0; the source states both rules without that hypothesis | **hypothesis added, general case proved** |
| §2.1.3 one sort; computational claims | I(n + 1), n! re-derived | agree; now also cited as the explicit isomorphism of Ex. 2.32 c |
| §2.1.4 base cases | E′ = E is Example 2.27 (p. 45), not 2.24 | **locator corrected** |
| §2.1.5–6 | uses of §1 and §2; extension to virtual species left to those records, as stated | agree |
| §3 master B, argument, overlap with A | re-derived; w(f) leftmost so no centrality; μ(left ⊗ right)·z = w(f̂)·∏·w(γ_B) | agree; (a) inherits the G(0) = H(0) = 0 hypothesis |
| §4 operator calculus | evaluations at F = X, X^n re-derived; Ex. 3.31–3.32 as printed | agree |
| §5 boundaries | (F□G)′ = F□G′, F′□G = F□(G + E), X² vs E₂ type series re-derived; others as recorded | agree |
| §6 index | rows match the records cited | agree |

**Open items.** (2) settled: Theorem 8.1 (a) by fixed-point counting, (b) by transferring master A through Z, (c) conditional on (3.14 b′). (3) settled: Theorem 8.2, any commutative monoid. (1) left open (no attempt within budget).

**Witness (this directory).** `python3 research/structural-identities/derivative-calculus-second-reading/witness.py`: 63 257 checks, 0 failures, about 14 s. S1 master A map on 4 outer × 2 derivative sorts, 4 038 structures, boxes of total size ≤ 4, weights in the free commutative monoid; S2–S4 cycle-index identities; S5 constants. Mutations: unrenamed hole block (712/712 detected), ∂/∂x_{i,2}, unraised plethysm weights. Two harness bugs fixed before any result was used: cycles not renormalised after transport, and block renaming not applied to block atoms.

**Not mine to change.** [multisort-species](../../../library/laws/multisort-species.md) §2 records Ex. 3.21 b in its two-sort form; that is narrower than the page but not false. Left for that record's next reader.

**Budget.** Within the frozen bound: one session, one PR.
