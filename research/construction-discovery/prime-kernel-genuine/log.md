# prime-kernel-genuine: investigation log

**Question (as claimed).** Is the genuine-species conjecture of [centraliser-prime-kernel](../../../library/laws/centraliser-prime-kernel.md) §4 true: for a genuine species G = X + G_k + ⋯ with ρ(G) ≠ 0 that is not decoupled at the prime q, is S_q(G) = 0? Find the obstruction at each y-order, decide whether positivity or integrality of marks forces it, and treat ρ = 0 if reached.

**Draws on** (pins in the lease, b64dc29): library/laws/centraliser-prime-kernel.md, research/construction-discovery/prime-kernel-lines/ (cert.py is imported unchanged), and through it research/construction-discovery/centraliser-cycle-index/ci.py. Notation as there: z = x₁, y = x_q, ν = f(z, y)∂_z + w(y)∂_y the logarithm of the C_q mark map Φ_G = (F(z, y), g(y)), F = Z_G|_{x₁, x_q}, g = F(·, 0) the exponential generating series, weight(z) = 1, weight(y) = q.

**Frozen before any computation.**
- *Genuineness.* G is genuine when Z_G is a non-negative integer combination of cycle indices Z(H) of subgroups H ≤ S_n (molecular species X^n/H). A claim that some genuine G has S_q(G) ≠ 0 must exhibit G for every size (a construction with a proof), not a finite truncation; truncations are evidence only.
- *Decision of λ = 1 membership.* By record Theorem 1, S_q(G) has a λ = 1 element iff fibred Z and β exist with ν(Z) = (1 + β(y))w(Z). A proof of membership exhibits Z, β (or the field φ) in closed form; exact finite checks of the closed form through a stated weight are confirmation, not proof.
- *Budget.* About 2 hours of a session, exact rational arithmetic, no single run over 10 minutes. Stop when the conjecture is decided for genuine species, or the budget is spent with the per-order obstruction and its status recorded.

## Attempt 1: the obstruction per y-order (lib.py `obstruction`)

The proof of record Theorem 1 run as an algorithm: at y-order n solve L(u_n) − β_n w = −R_n, where R_n is the y^n part of ν(Z) − (1 + β)w(Z). The obstruction is the coefficients of z^0, …, z^{k−2} of R_n (β_n kills the residue when ρ ≠ 0; when ρ = 0 the residue is a further obstruction). A precision bug (u_n needs the residual k − 1 weights beyond its own) was found and fixed before any recorded use: the residual at order n is exact only through weight N − (k − 1)(n − 1). crosscheck.py: on the 24 non-decoupled pairs of prime-kernel-lines batch.py plus G_v, the first obstructed order exists exactly when the certificate is infeasible (24/24 agree; obstructed order n corresponds to infeasibility at E ≈ qn + k).

For k = 2 the obstruction at order n is one scalar at weight qn, O_n = c_{0,n} + Ψ_n(lower weights), where c_{a,b} = [z^a y^b]F. So a λ = 1 element exists iff c_{0,n} = −Ψ_n for every n; everything else at each size is free. explore1/3/4: natural species (E₊, X·E, L₊, plethysms A∘B and A(X + S) − A(S)) are all obstructed by order 3.

## Attempt 2: greedy genuine truncations (greedy.py, greedy2.py, slopes.py)

Steering c_{0,n} through c_{1,n−1} alone fails (wrong sign at n = 2, stuck at n = 3). slopes.py shows O_2 is quadratic: with g₂ = 1, g₃ = 0, O_2 = c(2 − c)/4 in c = c_{1,1}. The root c = 2 = 2g₂ is the fibred translation Z = z + y: F = g(z + y) − g(y) has c_{1,1} = 2g₂ and c_{0,2} = 0. greedy2 reaches order 2 at exactly that point (6 X·E₃ at q = 3, 4 X·E₂ at q = 2) and is stuck at order 3 with one steering coefficient, because the translation needs every c_{j,b} = binom(j + b, b)g_{j+b} at once.

## Attempt 3: realise the translation family exactly (hand proof)

For a = 1 the translation family F = g(z + y) − g(y) satisfies condition (ii) of record Theorem 1 with Z = z + y, β = 0, for any g. Only realisability is in question, and only at D = {1, q}. *Diagonal realisation:* the molecular species X^j·(X^{qb}/⟨σ_b⟩), σ_b a product of b disjoint q-cycles, has restriction (z^{j+qb} + (q − 1)z^j y^b)/q, because every non-identity element of ⟨σ_b⟩ has cycle type 1^j q^b. With free X^n this realises any F whose c_{j,b} lie in ((q − 1)/q)ℕ and whose g_n − (1/(q − 1))Σ_b c_{n−qb,b} lie in ℕ. Choosing g_m = (q − 1)2^m m! (m ≥ 2) makes every c_{j,b} = binom(j + b, b)g_{j+b} a multiple of q − 1, and the remainder is non-negative because Σ_b ratio ≤ e^{2^{−(q−1)}} − 1 < 1. g₃ ≠ g₂², so ρ ≠ 0. So the genuine-species conjecture is false at every prime q. Witness frozen next, before its first run.

## Attempt 4: confirmatory witness (witness.py, genuine.py)

genuine.py builds the decomposition of record Theorem 3 and recomputes its restriction from the cycle types of the powers of σ_b (permutations, not formulas). witness.py was committed before its first run (commit "freeze witness before first run"). Run 1 (witness-output-run1.txt): 19 of 20 pass. The failure is mutation M2 as frozen: C = 1 at q = 3 was expected to give a negative free multiplicity by size 18 and does not. At q = 3 the domination margin is larger than the bound e^{1/C} − 1 < 1 suggests (each ratio carries an extra factor of about n^{−(q−2)b}). Probe after run 1: with C = 1, the first negative m₀ is at n = 6 for q = 2, and there is none through n = 60 for q = 3, 5, 7. The M2 check is kept in the witness as an INFO line and not counted. W8 (M2 at q = 2, frozen after run 1, before its own run) detects it. Run 2 (witness-output.txt): 20 checks, 0 failures.

## Attempt 5: ρ = 0 (rho0.py, rho0_example.py; hand proof)

λ = 0 elements X = y^r X̃ satisfy [ν, X̃] = −r(w(y)/y)X̃. In coordinates where X̃ = w(Z)∂_Z, that gives L(A) = r(w(y)/y)w(Z), so A = w(Z)[1 + β(y) + r(w(y)/y)T(Z)] with T′ = 1/w. This is a power series iff ρ = 0 (record Proposition 4, sufficiency only). rho0.py scans w = z², r ∈ {1, 2}, translations a ≤ 4 and β₁ ≤ 4: F has no negative coefficient through weight 14 at q = 2 for (r, a) = (1, ≥ 2) and (2, ≥ 3). Indeed for r = 1, a = 2 the field itself is ν* = (z² + 3yz)∂_z + y²∂_y, which has non-negative coefficients. rho0_example.py: F* has integral marks, satisfies the mod-q congruence and fix ≤ total through size 12 at q = 2 and 3. But diagonal realisation fails from n = 3, since the mass g_n = 1 is geometric. By hand, n = 4, q = 2 is not realisable at all (record Proposition 5 d). The dilation c = 2 passes n = 4. The genuine ρ = 0 question is left open; budget used about 80 of 120 minutes.
