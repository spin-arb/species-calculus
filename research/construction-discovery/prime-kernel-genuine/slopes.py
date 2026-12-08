import sys
from lib import *
q = int(sys.argv[1]); n = int(sys.argv[2])
N = q * n + n + 1
R = Ring((1, q), N)
X = ('X', 1)
base = [(1, [X]), (1, [X, X]), (1, [X, ('E', q)])]
def O(ts):
    k, w, obs = obstruction(R, species(R, ts), n)
    if k != 2 or len(obs) < n or any(any(o) for o in obs[:n-1]) or rho(w, k) == 0: return None
    return obs[n - 1][0]
o0 = O(base); print('base', o0)
import itertools
parts = lambda m: [p for p in [[('E', m)], [('C', m)], [X, ('E', m - 1)], [X, ('C', m - 1)], [('E', 2), ('E', m - 2)], [('E', 2), ('C', m - 2)], [X, X, ('E', m - 2)], [X, X, ('C', m - 2)], [X] * m, [('E', 3), ('E', m - 3)], [('C', 3), ('E', m - 3)], [X, ('E',2), ('C', m-3)]] if all(s[1] >= 1 for s in p)]
for m in range(2, q * n):
    for p in parts(m):
        o = O(base + [(1, p)])
        if o is None: print(m, p, 'breaks lower order / rho'); continue
        o2 = O(base + [(2, p)])
        print(m, '.'.join('%s%d' % s for s in p), 'dO =', o - o0, 'second diff', (o2 - o) - (o - o0) if o2 is not None else None)
