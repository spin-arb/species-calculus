"""The rho = 0 example field nu* = (z^2 + 3yz) d_z + y^2 d_y: y(z + 2y)^2 is a y-divisible element of
S_q; its time-one map F* = exp(nu*)(z) has non-negative coefficients.  Necessary conditions for
F* (or a dilation F*(cz, cy)/c) to be the C_q mark series of a genuine species, by size."""
import sys
from math import factorial
from fractions import Fraction as Fr
from lib import *
def Fstar(R, c=1):
    q = R.D[1]; z = R.var(1); y = R.var(q)
    # dilation by c multiplies a field coefficient of degree d by c^(d-1): here every term has degree 2
    nu = [R.add(R.scale(R.mul(z, z), c), R.scale(R.mul(y, z), 3 * c)), R.scale(R.mul(y, y), c)]
    return R.exp_field(nu)[0]
if __name__ == '__main__':
    q = int(sys.argv[1]); N = int(sys.argv[2]); c = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    R = Ring((1, q), N)
    F = Fstar(R, c)
    for n in range(1, N + 1):
        f0 = F.get((n, 0), 0) * factorial(n)
        fb = [F.get((n - q * b, b), 0) * factorial(n - q * b) * factorial(b) * q ** b for b in range(1, n // q + 1)]
        integral = all(Fr(x).denominator == 1 for x in [f0] + fb)
        cong = integral and all((f0 - x) % q == 0 for x in fb)
        bound = all(x <= f0 for x in fb)
        diag = sum(F.get((n - q * b, b), 0) for b in range(1, n // q + 1)) / (q - 1) <= F.get((n, 0), 0)
        print(n, 'f0 =', f0, 'f_b =', [str(x) for x in fb], 'integral' if integral else 'NON-INTEGRAL', 'cong-mod-q ok' if cong else 'cong FAIL', 'fix<=total' if bound else 'BOUND FAIL', 'diag-mass ok' if diag else 'diag-mass FAIL')
