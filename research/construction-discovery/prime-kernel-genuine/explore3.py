import sys
from lib import *
q = int(sys.argv[1]); N = int(sys.argv[2])
R = Ring((1, q), N)
X = R.var(1)
E = Z_E_all(R); L = Z_L_all(R); Ep = drop_const(E); Lp = drop_const(L)
sp = lambda t: species(R, t)
As = {'X+X2': sp([(1, [('X', 1)]), (1, [('X', 2)])]), 'X+E2': sp([(1, [('X', 1)]), (1, [('E', 2)])]), 'L+': Lp, 'X.E': R.mul(X, E), 'E+': Ep,
      'X+X2+X3': sp([(1, [('X', 1)]), (1, [('X', 2)]), (1, [('X', 3)])]), 'X.L(X+X2)': R.mul(X, pleth(R, L, sp([(1, [('X', 1)]), (1, [('X', 2)])])))}
Bs = {'X+C%d' % q: sp([(1, [('X', 1)]), (1, [('C', q)])]), 'X+E%d' % q: sp([(1, [('X', 1)]), (1, [('E', q)])]), 'X+X.C%d' % q: sp([(1, [('X', 1)]), (1, [('X', 1), ('C', q)])]),
      'X+X.E%d' % q: sp([(1, [('X', 1)]), (1, [('X', 1), ('E', q)])])}
for an, A in As.items():
    for bn, B in Bs.items():
        for name, Z in ((an + ' o ' + bn, pleth(R, A, B)), (bn + ' o ' + an, pleth(R, B, A))):
            if not any(e[1] for e in Z): print(name, 'decoupled'); continue
            k, w, obs = obstruction(R, Z, N // q)
            first = next((i + 1 for i, o in enumerate(obs) if any(o)), None)
            print(name, 'k=%d rho=%s' % (k, rho(w, k)), 'first obstructed order', first, 'of', len(obs), flush=True)
