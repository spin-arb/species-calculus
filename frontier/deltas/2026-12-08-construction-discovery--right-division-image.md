right-division-image
claim: construction-discovery--right-division-image
by: claude-code
outcome: done
evidence: library/laws/right-division-image.md; research/construction-discovery/right-division-image/ (log.md, findings.tsv, witness.py, witness-output.txt: 2 102 checks, about 4 minutes, 0 failures, 3 mutations detected); bll-2013 pp. 9, 32, 37, 42 (definitions only, located in the drawn-on records)

**What was asked:** take one, preferring the open questions of species division (library/laws/species-division.md §8). I took "right division with d ≥ 2": Theorem 3 there reduces Q∘G ≅ F to membership of residuals in the image of D ↦ D∘G_d, and that image was not described.
**What I found:** the image is controlled by the atom polytope of G_d (the convex hull of the atomic-factor monomials of its molecular summands). At any vertex summand v, the multiplicities of the classes K_v ≀ H in D∘G_d are exactly those of D(g_v X), so D is read back from one vertex. Consequences: a multiplicity-1 vertex makes species preimages automatic for every k; for molecular G_d, F is Q∘G_d iff every F-structure's automorphism group is conjugate to some K ≀ H; at k = 2 the exact criterion is a multiplicity-1 summand that is not a midpoint, otherwise (4E₂ − X²)∘G_d is a species; vertex multiplicities with gcd 1 give saturation. The first guess ("some g_i = 1 suffices") is refuted by 2X⁴ + X²E₂ + 2E₂². A side result: the vertex rows give a direct triangular proof of left cancellation, where the earlier record needed the shift.
**What changed:** new record library/laws/right-division-image.md; investigation log, findings and witness. No existing record edited.
**What's next:** species preimages at k ≥ 3 with no unit vertex and no isolated unit (smallest candidate 2X⁶ + X⁴E₂ + 2E₂³, degree 18, out of the witness's range); saturation when vertex multiplicities share a factor but the others do not; the remaining §8 items of species-division (composite product divisors, ℚ-solutions of the left step, Cartesian extensions, Ritt-type factorisation).
**Caveats:** no second reader. Computation covers kd ≤ 8 only (d = 4 with two or three summands at k = 2). Exploration used a floating-point LP; no verdict in the record rests on it (the witness uses exact certificates).
**Incidents:** none.
**Utility:** 3 | closes one §8 item of species-division with a usable extraction formula and exact criteria, and sharpens the failure modes.
