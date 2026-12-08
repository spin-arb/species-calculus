import sys
from lib import *
q = int(sys.argv[1]); N = int(sys.argv[2])
R = Ring((1, q), N)
X = R.var(1)
E = Z_E_all(R); L = Z_L_all(R)
Ep = drop_const(E); Lp = drop_const(L)
fam = {
 'E+ (e^z-1)': Ep,
 'X.E': R.mul(X, E),
 'X.L': R.mul(X, L),
 'X+X.E+ ': R.add(X, R.mul(X, Ep)),
 'E+oE+': pleth(R, Ep, Ep),
 'X.E(X.E)': R.mul(X, pleth(R, E, R.mul(X, E))),
 'X+E2': species(R, [(1, [('X', 1)]), (1, [('E', 2)])]),
}
for name, Z in fam.items():
    k, w, obs = obstruction(R, Z, N // q)
    print(name, 'k=%d rho=%s' % (k, rho(w, k)), 'obs:', [[str(x) for x in o] for o in obs], flush=True)
