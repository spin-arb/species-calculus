"""Fibrewise Mobius family, a = 1, h = id: zhat = gamma(y) z + tau(y), fibre map
zhat -> zhat/(alpha - K zhat), alpha = (1 - y)^-r.  With D = alpha - K tau = K gamma the
z^j coefficient of F is E(y) for every j >= 1 and F(0, y) = P(y).  Search kappa = 1/K and
gamma among (1 - c y)^e and report nonnegative (E, P)."""
import itertools
from ser import *
def EP(r, kap, gam):
    al = pw(add(ONE, T, -1), -r)
    K = inv(kap)
    gg = comp(gam, G); alg = comp(al, G); Kg = comp(K, G)
    E = div(al, mul(mul(K, K), mul(gam, gg)))
    P = add(add(E, ONE), div(add(inv(K), div(alg, Kg)), gg), -1)
    return E, P
fam = []
for c in [Fr(x, 2) for x in range(-6, 7)]:
    for e in [-3, -2, -1, Fr(-1, 2), Fr(1, 2), 1, 2, 3]:
        fam.append(((c, e), pw(add(ONE, sc(T, c)), e) if c else ONE))
seen = set()
for r in [1, 2, 3]:
    for (pk, kap), (pg, gam) in itertools.product(fam, fam):
        E, P = EP(r, kap, gam)
        if all(x >= 0 for x in E) and all(x >= 0 for x in P) and any(P):
            key = (r, tuple(E[:6]), tuple(P[:6]))
            if key in seen: continue
            seen.add(key)
            print('r', r, 'kappa (1+c y)^e', pk, 'gamma', pg, 'E', [str(x) for x in E[:7]], 'P', [str(x) for x in P[:7]])
