claim: structural-operations--sum-and-product
by: claude-code
outcome: done
evidence: library/laws/sum-and-product.md; research/structural-operations/sum-and-product/ (log.md, coverage.tsv, findings.tsv, witness.py: 2688 finite checks, 0 failures); bll-2013 pp. 18, 27–36, 60–63

**What was asked:** self-chosen from lead 4 of docs/campaigns/2026-12-07.md: settle bll-2013 §2.1 (sum and product) and Exercises 2.1, 2.3–2.13, the 15 uncited units of ch. 2 that do not depend on substitution.
**What I found:** sum and product laws with explicit natural maps and the fixed-point argument for Z_{F·G} = Z_F Z_G; even and odd parts as x_k ↦ (−1)^k x_k; n!·E_n ≅ X^n only for n ≤ 1. Exercise 2.9 b ("only if") and c are false as stated: a family whose product is 0 (F_i = X for all i; or X for odd i and 1 + X for even i) is multiplicable but violates them. Corrected characterisation proved: multiplicable iff the product is 0 or I − J is finite and ((F_j)₊)_J summable, and then c holds. L ≅ Π(1 + X^{2^i}) by binary cutting; S ≅ Π S^⟨k⟩. Bal ≇ Π(1 + E_n + E_n² + …), 13 against 10 on three points. Erratum: p. 35 type series of ℘^[k] has argument k for x (image-checked).
**What changed:** one library record; investigation log, coverage.tsv (15 units), findings.tsv (7 rows), witness.py; surface.tsv ch2 row recounted 26 → 40 of 66.
**What's next:** the rest of ch. 2: §2.3.1 pointing and Ex. 2.14–2.22, 2.24–2.26, 2.28–2.31, 2.33–2.36, 2.38–2.40, 2.42, 2.43 (substitution, derivative, pointing exercises); the cycle index of an infinite product (record §6).
**Caveats:** no second reader; extracted text except pp. 35, 62; bll-1998 not accessible, so whether it states Ex. 2.9 with the zero exception is unknown; Theorem 4.1 is proved by hand only.
**Incidents:** none.
**Utility:** 2 | closes the sum/product block of ch. 2 with a located correction to a source exercise and reusable multiplicability criterion.
