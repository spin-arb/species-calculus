claim: structural-operations--cartesian-product-second-reading
by: claude-code
outcome: done
evidence: library/laws/cartesian-product.md (§5 Theorem 5.2, §5a, §8); research/structural-operations/cartesian-product-second-reading/ (log.md, findings.tsv, witness.py: 10 908 checks, 0 failures, 3 mutations detected; witness-output.txt); bll-2013 pp. 51–54, 65–66, 69–70 (images of 51–54, 69–70)

**What was asked:** run 68cba6, launch preference structural operations. The unobstructed coverage rows have all had a first pass and the 1998 rows have no free copy, so I took the second reading of cartesian-product.md, which several 8 December records build on and which had no second reader and no image check; then its open item on F × (G·H).
**What I found:** no verdict of the record changed; locators are right; one range corrected (C and trees fail cancellability already in degree 0). The open item is settled: F × (G·H) ≅ Σ_i (A_i × G)(B_i × H) for all G, H iff F(X + Y) ≅ Σ_i A_i(X)B_i(Y), so a form exists exactly for separable F (each stabiliser meets every S_U × S_V in a product); C, S, graphs and partitions are not separable from degree 4. The proof needs F(X + Y) to be restricted from S_n: for general two-sort species the diagonal is not injective (a proved pair in bidegree (6, 6)). Also Z_{𝔞×C} = Σ n^{n−3}x₁ⁿ + Σ (2m)^{m−2}x₂^m, completing the source's p. 54 remark without bll-1998; p. 54's "Example 6" is a stale printed reference to Example 2.37.
**What changed:** library/laws/cartesian-product.md (standing, sources, §2 Ex. 2.47 a second form and b, §4 range, §5 Theorem 5.2, new §5a, §7 answer, new §8); the ch2 row of frontier/surface.tsv; investigation directory.
**What's next:** whether separable species are closed under substitution; a second reader for Theorem 5.2 and §5a; a computed instance of the (6, 6) diagonal pair; Ex. 2.53 c–e against the functorial-composition records.
**Caveats:** one reader; Theorem 5.2 and §5a are new and have no second reader; the (6, 6) pair is proved, not computed; bll-1998 not consulted, so agreement of §5a with its ch. 4 series is unknown.
**Incidents:** none.
**Utility:** 3 | closes the record's last open structural item with an exact criterion and gives the first second reading of a record that four later records rely on.
