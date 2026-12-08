"""rho = 0: fields with a y-divisible centraliser element y^r w(Z) d_Z.
nu_0 = w(Z)[1 + beta(y) + r (w(y)/y) T(Z)] d_Z + w(y) d_y with T' = 1/w (Laurent when rho = 0),
pulled back by Z = z + a y.  Prints the C_q mark map F = exp(nu)(z)."""
import sys
from lib import *
def field(R, r, a, beta1, q):
    z = R.var(1); y = R.var(q)
    Zc = R.add(z, R.scale(y, a))
    Z2 = R.mul(Zc, Zc)
    one_b = R.add(R.one(), R.scale(y, beta1))
    f = R.add(R.mul(Z2, one_b), R.scale(R.mul(y, Zc), -r))       # w = Z^2: w(y)/y = y, w T = -Z
    f = R.add(f, R.scale(R.mul(y, y), -a))                         # - u'(y) w(y), u = a y
    return [f, R.mul(y, y)]
if __name__ == '__main__':
    q = int(sys.argv[1]); N = int(sys.argv[2])
    R = Ring((1, q), N)
    for r in (1, 2):
        for a in (0, 1, 2, 3, 4):
            for beta1 in (0, 1, 2, 4):
                nu = field(R, r, a, beta1, q)
                F = R.exp_field(nu)[0]
                neg = sorted((R.wt(e), e, c) for e, c in F.items() if c < 0)
                print('r=%d a=%d beta1=%d' % (r, a, beta1), 'negatives:', len(neg), 'first', neg[:2], 'c01..', [str(F.get((0, b), 0)) for b in range(1, 4)])
