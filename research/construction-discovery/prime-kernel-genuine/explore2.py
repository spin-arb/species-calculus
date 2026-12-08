"""q = 3, k = 2: how the order-2 obstruction depends on genuine size-2..5 data."""
import itertools, random
from lib import *
q = 3; N = 8
R = Ring((1, q), N)
X = ('X', 1)
def sp(t): return species(R, t)
mol = {
 2: {'X2': [(1, [X, X])], 'E2': [(1, [('E', 2)])]},
 3: {'X3': [(1, [X, X, X])], 'XE2': [(1, [X, ('E', 2)])]},   # no y-term allowed at size 3 (order 1)
 4: {'X4': [(1, [X]*4)], 'XC3': [(1, [X, ('C', 3)])], 'XE3': [(1, [X, ('E', 3)])], 'E4': [(1, [('E', 4)])], 'C4': [(1, [('C', 4)])], 'E2E2': [(1, [('E', 2), ('E', 2)])]},
 5: {'X5': [(1, [X]*5)], 'X2C3': [(1, [X, X, ('C', 3)])], 'E2C3': [(1, [('E', 2), ('C', 3)])], 'E5': [(1, [('E', 5)])], 'E2E3': [(1, [('E', 2), ('E', 3)])]},
}
Zm = {n: {k: sp(v) for k, v in d.items()} for n, d in mol.items()}
def build(choice):
    Z = dict(R.var(1))
    for n, c in choice.items():
        for k, m in c.items():
            if m: Z = R.add(Z, R.scale(Zm[n][k], m))
    return Z
random.seed(1)
rows = []
for trial in range(400):
    ch = {n: {k: random.choice([0, 0, 1, 2, 3]) for k in Zm[n]} for n in Zm}
    if not any(ch[2].values()): continue
    Z = build(ch)
    k, w, obs = obstruction(R, Z, 2)
    if k != 2 or any(obs[0]): continue
    rows.append((obs[1][0], ch))
rows.sort(key=lambda t: t[0])
print('min O2', rows[0]); print('max O2', rows[-1])
print('count with O2 <= 0 (so c_{0,2} = -O2 >= 0 possible):', sum(1 for r in rows if r[0] <= 0), 'of', len(rows))
