"""G = A(X + S) - A(S): A-structures on points and S-blocks with at least one point (genuine)."""
import sys
from lib import *
q = int(sys.argv[1]); N = int(sys.argv[2])
R = Ring((1, q), N)
X = R.var(1)
E = Z_E_all(R); L = Z_L_all(R); Ep = drop_const(E); Lp = drop_const(L)
sp = lambda t: species(R, t)
As = {'X+X2': sp([(1, [('X', 1)]), (1, [('X', 2)])]), 'L+': Lp, 'X.E': R.mul(X, E), 'E+': Ep, 'X+E2': sp([(1, [('X', 1)]), (1, [('E', 2)])]),
      'X+X2+X3': sp([(1, [('X', 1)]), (1, [('X', 2)]), (1, [('X', 3)])])}
Ss = {'C%d' % q: sp([(1, [('C', q)])]), 'E%d' % q: sp([(1, [('E', q)])]), 'X.C%d' % q: sp([(1, [('X', 1), ('C', q)])]), '2C%d' % q: sp([(2, [('C', q)])])}
for an, A in As.items():
    for sn, S in Ss.items():
        Z = R.add(pleth(R, A, R.add(X, S)), pleth(R, A, S), -1)
        name = '%s(X+%s) - %s(%s)' % (an, sn, an, sn)
        if not any(e[1] for e in Z): print(name, 'decoupled'); continue
        k, w, obs = obstruction(R, Z, N // q)
        first = next((i + 1 for i, o in enumerate(obs) if any(o)), None)
        print(name, 'k=%d rho=%s' % (k, rho(w, k)), 'first obstructed order', first, 'of', len(obs), [str(o[0]) for o in obs], flush=True)
