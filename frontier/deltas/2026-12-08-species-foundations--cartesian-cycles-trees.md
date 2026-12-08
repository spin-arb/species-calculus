claim: species-foundations--cartesian-cycles-trees
by: claude-code
outcome: done
evidence: library/laws/cartesian-with-cycles.md (new); research/species-foundations/cartesian-cycles-trees/ (log.md, findings.tsv, witness.py: 2 264 checks, 0 failures, five mutations detected; witness-output.txt); bll-2013 SHA-256 8367784c… re-fetched and verified 2026-12-08, pp. 41, 51–54 in extracted text

**What was asked:** self-chosen under the routine preference for 1998 foundations. The 1998 book has no freely available copy, so I took one of the places where the 2013 manuscript defers to it: p. 54 asserts, without proof, that Z_{a×C} (trees superposed with cycles) involves only x₁ and x₂, and leaves Z_a, w₁, w₂ to ch. 4 of the 1998 book.
**What I found:** for every species F, Z_{F×C} = Σ φ(k)/(km)·fix F[k^m]·x_k^m, and unlabelled F × C-structures are exactly the F-structures on ℤ/n up to rotation (a canonical orbit bijection, not only a count). For trees, an automorphism fixes a vertex or inverts the central edge, so only k = 1, 2 survive; a fixed-point-free involution fixes 2^{m−1}m^{m−1} trees (a transversal and a rooted tree on it, 2-to-1). Hence w₁ = Σ n^{n−3}xⁿ, w₂ = Σ 2^{m−2}m^{m−2}x^m, and trees on a rotating cycle number 1, 1, 1, 5, 25, 222, 2401, 32832. Rooted trees on a cycle are all asymmetric. The source's "Example 6" cross-reference on p. 54 points at Example 2.37.
**What changed:** one new law record; five of the seven 2013 deferrals to the 1998 book now have independent proofs in the library (the citation map's §3 lists four; this is the fifth).
**What's next:** a second reader; the remaining two deferrals (the explicit series of A from its three equations, ch. 3; L-species differential equations, ch. 5) if not already covered; Z_{G×C} for graphs, where every k can occur.
**Caveats:** one reader; extracted text, not image-checked; bll-1998 ch. 4 not read, so agreement with it is unknown.
**Incidents:** the first plain fetch of the 2013 PDF returned an HTML interstitial; a second plain request 20 s later returned the hash-matched PDF.
**Utility:** 2 | closes a stated-but-unproved claim and a deferral into the unreadable 1998 book, and gives a reusable rule (superposing a cycle = rotation-orbit counting).
