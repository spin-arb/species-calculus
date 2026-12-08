"""Witness for library/laws/centraliser-prime-kernel-genuine.md (checks frozen before the first run)."""
import sys, time
from math import comb
from lib import *
from genuine import decomposition, restriction, g_coef
fails = 0; n = 0
def check(name, cond):
    global fails, n
    n += 1
    if not cond: fails += 1
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
t0 = time.time()
for q in (2, 3, 5):
    N = 24 if q < 5 else 25
    dec = decomposition(q, N)
    # W1 genuineness: every multiplicity a non-negative integer through size N
    check('W1 q=%d: all %d multiplicities are non-negative integers through size %d' % (q, len(dec), N),
          all(m >= 0 and m.denominator == 1 for m in dec.values()))
    # W2 restriction from the molecular decomposition (cycle types computed from permutations) equals g(z+y) - g(y)
    Z = restriction(q, N)
    target = {}
    for m in range(1, N + 1):
        for j in range(1, m + 1):
            b = m - j
            if j + q * b <= N: target[(j, b)] = target.get((j, b), 0) + comb(m, j) * g_coef(q, m)
    target = {e: c for e, c in target.items() if c}
    check('W2 q=%d: restriction of the decomposition = g(z+y) - g(y) through size %d' % (q, N), Z == target)
    # W3 not decoupled, rho != 0
    R = Ring((1, q), N)
    ZR = {e: c for e, c in Z.items() if R.wt(e) <= N}
    k, w, obs = obstruction(R, ZR, N // q)
    check('W3 q=%d: not decoupled (c_{1,1} = %s), k = %d, rho = %s != 0' % (q, ZR.get((1, 1)), k, rho(w, k)),
          ZR.get((1, 1), 0) != 0 and k == 2 and rho(w, k) != 0)
    # W4 the normal-form algorithm finds no obstruction at any order it can reach
    check('W4 q=%d: no obstruction at orders 1..%d' % (q, len(obs)), len(obs) >= 2 and not any(any(o) for o in obs))
    # W5 the certificate of prime-kernel-lines stays consistent (it would prove S_q = 0 if infeasible)
    E = N - 2
    ok = certificate(lambda RR: {e: c for e, c in Z.items() if RR.wt(e) <= RR.N}, q, E)[0]
    check('W5 q=%d: certificate consistent at E = %d' % (q, E), ok)
    # W6 phi = w(z + y) solves the S_q equation through weight N - 2
    xi = R.log_map(R.phi_map(ZR)); f, wy = xi
    wz = {e: c for e, c in f.items() if e[1] == 0}
    phi = R.subst(wz, [R.add(R.var(1), R.var(q)), R.var(q)])
    res = R.add(R.add(R.mul(f, R.d(phi, 1)), R.mul(wy, R.d(phi, q))), R.mul(phi, R.d(f, 1)), -1)
    check('W6 q=%d: w(z+y) in S_q through weight %d' % (q, N - 2), all(R.wt(e) > N - 2 for e in res))
# W7 mutations, each must be detected
q, N = 3, 18
Z = restriction(q, N); R = Ring((1, q), N)
Zm = dict(Z); Zm[(2, 1)] = Zm[(2, 1)] + 1          # M1: one extra X^2.(X^3/<sigma_1>)-like y-term
k, w, obs = obstruction(R, Zm, N // q)
check('W7 M1 (perturb c_{2,1} by 1) detected: obstruction appears', any(any(o) for o in obs))
dec = decomposition(q, N, C=1)                       # M2: C = 1 breaks the domination inequality
# M2 as frozen for run 1 (q = 3) was NOT detected: at q = 3, C = 1 still dominates (log.md). Kept, reported, not counted.
print('INFO W7 M2 (C = 1 at q = 3), undetected in run 1 and still:', 'detected' if any(m < 0 for m in dec.values()) else 'undetected')
# W8 (frozen after run 1, before its own first run): M2 at q = 2, where e^{1/C} - 1 >= 1 at C = 1
dec2 = decomposition(2, 12, C=1)
check('W8 M2 (C = 1 at q = 2) detected: some free multiplicity negative by size 12', any(m < 0 for m in dec2.values()))
print('%d checks, %d failures, %.0fs' % (n, fails, time.time() - t0))
sys.exit(1 if fails else 0)
