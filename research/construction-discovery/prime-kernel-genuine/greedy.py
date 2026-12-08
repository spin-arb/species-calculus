"""Greedy genuine truncations with S_q obstruction zero through order nmax (k = 2).
At size q(n-1)+1 add s copies of X.E_{q(n-1)} (steers the order-n obstruction through
c_{1,n-1}); at size qn add m copies of E_{qn} (each adds 1/(n! q^n) to c_{0,n}).
Prints the species as a list of molecular terms."""
import sys
from math import factorial
from lib import *
q = int(sys.argv[1]); nmax = int(sys.argv[2]); smax = int(sys.argv[3]) if len(sys.argv) > 3 else 200
N = q * nmax + nmax
R = Ring((1, q), N)
X = ('X', 1)
terms = [(1, [X]), (1, [X, X])]
def Z(ts): return species(R, ts)
def obs_n(ts, n):
    k, w, obs = obstruction(R, Z(ts), n)
    assert k == 2
    assert len(obs) >= n, ('precision', len(obs))
    assert not any(any(o) for o in obs[:n - 1]), ('earlier order obstructed', obs)
    return obs[n - 1][0], rho(w, k)
for n in range(1, nmax + 1):
    unit = Fr(1, factorial(n) * q ** n)
    if n == 1:
        o, r = obs_n(terms, 1)
        assert o == 0, o
        continue
    base = [t for t in terms]
    o0, r = obs_n(base, n)
    o1, _ = obs_n(base + [(1, [X, ('E', q * (n - 1))])], n)
    slope = o1 - o0
    chosen = None
    for s in range(1 if n == 2 else 0, smax + 1):   # s >= 1 at n = 2: not decoupled
        need = -(o0 + s * slope)       # required c_{0,n}
        if need >= 0 and (need / unit).denominator == 1:
            chosen = (s, int(need / unit)); break
    print('order', n, 'rho', r, 'O_n(s) =', o0, '+ s *', slope, '-> s, m =', chosen, flush=True)
    if chosen is None: print('STUCK'); break
    s, m = chosen
    if s: terms.append((s, [X, ('E', q * (n - 1))]))
    if m: terms.append((m, [('E', q * n)]))
    o, _ = obs_n(terms, n)
    assert o == 0, o
print('species:', ' + '.join('%d %s' % (c, '.'.join('%s%d' % s for s in sp)) for c, sp in terms))
