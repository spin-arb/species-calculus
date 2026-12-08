import sys, time
from fractions import Fraction as Fr
from ci import Ring, species
from solve import vertical_kernel

SPECIES = {
 'X+E2': ([(1, [('X',1)]), (1, [('E',2)])], 2),
 'X+X2': ([(1, [('X',1)]), (1, [('X',2)])], 2),
 'X+C3': ([(1, [('X',1)]), (1, [('C',3)])], 3),
 'X+XE2': ([(1, [('X',1)]), (1, [('X',1),('E',2)])], 3),
 'X+E2+E3': ([(1, [('X',1)]), (1, [('E',2)]), (1, [('E',3)])], 2),
 'X+3E3': ([(1, [('X',1)]), (3, [('E',3)])], 3),
 'L+': ([(1, [('L+',0)])], 2),
 'X+X2+6E3': ([(1, [('X',1)]), (1, [('X',2)]), (6, [('E',3)])], 2),
 'X+2E2+6E3': ([(1, [('X',1)]), (2, [('E',2)]), (6, [('E',3)])], 2),
 'X+X2+3C3': ([(1, [('X',1)]), (1, [('X',2)]), (3, [('C',3)])], 2),
}

def setup(name, D, Dw):
    terms, k = SPECIES[name]
    R = Ring(D, Dw + k - 1 + max(D))
    ZG = species(R, terms)
    xi = R.log_map(R.phi_map(ZG))
    return R, xi, k

if __name__ == '__main__':
    name = sys.argv[1]; D = eval(sys.argv[2]); mode = sys.argv[3]; m = int(sys.argv[4]) if len(sys.argv) > 4 else None
    for Dw in map(int, sys.argv[5].split(',')) if len(sys.argv) > 5 else [10, 12, 14]:
        t = time.time(); R, xi, k = setup(name, D, Dw)
        nc, lows, _ = vertical_kernel(R, xi, k, Dw, mode, m)
        print(name, D, mode, 'Dw', Dw, 'unknowns', nc, 'kernel lowest weights', lows[:8], 'dim', len(lows), '%.1fs' % (time.time() - t), flush=True)
