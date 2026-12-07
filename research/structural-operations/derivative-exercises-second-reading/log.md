# Investigation log: second reading of derivative-exercises

Investigation `structural-operations--derivative-exercises-second-reading`. Append-only. Reads library/laws/derivative-exercises.md (#39) at master e14c616 as a second reader; I did not author it.

## 2026-12-07 — question, rule and budget (frozen at acquisition, about 22:10Z)

**Question.** Does library/laws/derivative-exercises.md agree with `bll-2013` pp. 43–44 and 67–68 and with an independent re-derivation? What open questions does it leave, and are they still open?

**How chosen.** Run preference: second readings of the records merged on 7 December, then the open questions and exercises they leave. Of the 7 December records only structured-words-and-relations had a second reading (#43, #49). This one was chosen because its own caveats name image checks it lacked (the ℘ reading of Ex. 2.35 a).

**Source.** `bll-2013` fetched from the registered URL; SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 matched. Printed page = PDF page − 4 (running heads). Pages 47, 48, 71 and 72 rendered with pdftoppm at 110 dpi, with crops of p. 68 at 300 dpi, viewed as images. Nothing transcribed beyond short formula readings.

**Rule (frozen).** Each section of the record gets a verdict: agree, correct, or unknown. A disagreement is fixed in the record and listed in its §10, never silently. The independent witness is written without reading or importing the first witness. It checks cycle-index agreement for every isomorphism, which is necessary but not sufficient, and re-implements at least the two most intricate maps (Oct′, A″) from the record's prose alone. Finite checks do not upgrade a general claim.

**Budget.** One session inside the 4-hour lease; one PR.

## 2026-12-07 — results

**Image check.** Prop. 2.25 a–c and Example 2.26 are on p. 44, and §2.2.2 starts on p. 43. Ex. 2.29–2.34 a are on p. 67 and 2.34 b–2.37 on p. 68. All locators agree. Ex. 2.35 a prints ℘ = E² with a superscript, which confirms the E·E reading (p. 56 also writes ℘ = E·E). Ex. 2.34 b prints an italic A′ beside calligraphic 𝒜 in a and c. Ex. 2.33's "problem 18" is as the record says. Ex. 2.36's printed (D − c)f = e^{cx}De^{−cx}f is true and matches the record's form after c ↦ −c.

**Re-derivation.** The proof of Prop. 2.25 c, the series specialisations, both ballot/octopus maps with their formal routes, the pointing relation, the Oct egf derivative, the four tree identities with the calculus regroupings, the higher derivatives and Ex. 2.36: all agree. One error: in the §2 table, the L row's dL̃/dx was 2/(1 − x)³; L̃ = 1/(1 − x), so it is 1/(1 − x)², equal to L̃′. Corrected in the record, with the general reason: asymmetric F has asymmetric F′ and F̃ = F(x), so the derivative commutes with the type series there. The author's witness never computed that column, so the error was in prose only.

**Witness.** The first run had 57 failures. All were bugs in the new witness, not in the record. The egf check compared |F′[n]|/n! with |F[n+1]|/(n+1)!, and the factor n + 1 was missing (34). The colours 0 and 1 of L(2X) were Python ints, so relabelling permuted them as labels (23). Fixed, the final run was 395 checks and 0 failures, about 5 s. The author's witness, re-run at e14c616, gave 468 258 checks and 0 failures, about 18 s.

**Open questions left by the record.** G′ ≅ G beyond multiples of E is settled by library/laws/derivative-fixed-points.md (#46). The second reader checked only that ∂Z_Ω/∂x₁ = Z_Ω through degree 6, not that record's proofs. Ex. 2.37, adjacent, is already treated with completeness in library/laws/derivative-as-restriction.md. The ch. 2 coverage item of §9 is superseded (66 of 66). The `bll-1998` locations remain unknown, since there is no freely available copy. No open exercise in the record's range is left.

**Budget.** Within the bound.
