"""Positive control: a virtual species, not decoupled at 3, rho = 1, with S_3 != 0."""
import sys
from fractions import Fraction as Fr
from cert import certificate
from ci import species
from conj import conjugate
X=('X',1)
def Gvirt(R):
    G0 = species(R, [(1,[X]),(1,[('E',2)])])
    K = species(R, [(1,[X]),(3,[('E',3)]),(-1,[X,('E',2)])])
    return conjugate(R, G0, K)
if __name__ == '__main__':
    Emax = int(sys.argv[1])
    for E in (6, 10, 14, 18, 22, Emax):
        ok, k, w, f, sol = certificate(Gvirt, 3, E)
        okm, *_ = certificate(Gvirt, 3, E, drop_wy=True)
        print('E=%d'%E, 'certificate', 'consistent' if ok else 'INFEASIBLE', '| mutation (drop w(y) d_y):', 'consistent' if okm else 'INFEASIBLE', flush=True)
