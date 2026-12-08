"""Greedy genuine truncations, k = 2: at each order n >= 2 try s copies of a steering
molecule of size q(n-1)+1 (several kinds), then E_{qn} copies to set c_{0,n}."""
import sys
from math import factorial
from lib import *
q = int(sys.argv[1]); nmax = int(sys.argv[2]); smax = int(sys.argv[3])
N = q * nmax + nmax
R = Ring((1, q), N)
X = ('X', 1)
terms = [(1, [X]), (1, [X, X])]
def obs(ts, n):
    k, w, ob = obstruction(R, species(R, ts), n)
    if k != 2 or rho(w, k) == 0 or len(ob) < n or any(any(o) for o in ob[:n - 1]): return None
    return ob[n - 1][0]
def steer(n):
    m = q * (n - 1)
    return [[X, ('E', m)], [X] + [('C', q)] * (n - 1), [X, ('C', q)] + ([('E', m - q)] if m > q else [])]
for n in range(2, nmax + 1):
    unit = Fr(1, factorial(n) * q ** n)
    best = None
    for st in steer(n):
        for s in range(1 if n == 2 else 0, smax + 1):
            o = obs(terms + ([(s, st)] if s else []), n)
            if o is None: continue
            need = -o
            if need >= 0 and (need / unit).denominator == 1:
                best = (s, st, int(need / unit)); break
        if best: break
    print('order', n, '->', best, flush=True)
    if not best: print('STUCK'); break
    s, st, mE = best
    if s: terms.append((s, st))
    if mE: terms.append((mE, [('E', q * n)]))
    assert obs(terms, n) == 0
print('species:', ' + '.join('%d %s' % (c, '.'.join('%s%d' % s for s in sp)) for c, sp in terms))
