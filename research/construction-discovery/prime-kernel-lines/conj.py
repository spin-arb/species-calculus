"""Conjugates G = K^<-1> o G0 o K at the cycle index on D = {1..N}."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'centraliser-cycle-index'))
from ci import Ring, species

def compose_maps(R, P, Q):
    """(P o Q)[d] = P[d](Q)."""
    return [R.subst(P[i], Q) for i in range(R.n)]

def inverse_map(R, P):
    X = [R.var(d) for d in R.D]
    inv = list(X)
    for _ in range(R.N + 1):
        PI = compose_maps(R, P, inv)
        new = [R.add(inv[i], R.add(PI[i], X[i], -1), -1) for i in range(R.n)]
        if new == inv: break
        inv = new
    return inv

def conjugate(R, G0, K):
    PK = R.phi_map(K); PG = R.phi_map(G0)
    PKi = inverse_map(R, PK)
    # Z_{K^-1 o G0 o K} = Z_{K^-1}(Phi_{G0 o K}) ; Phi_{G0 o K} = Phi_{G0} o Phi_K
    PG0K = compose_maps(R, PG, PK)
    return R.subst(PKi[0], PG0K)

def fixed_counts(R, Z):
    """|G[n]^sigma| = coef * prod_d d^{e_d} e_d! for cycle type e; returns negatives / non-integers."""
    from math import factorial
    bad = []
    for e, c in Z.items():
        m = c
        for d, k in zip(R.D, e): m *= d ** k * factorial(k)
        if m < 0 or m.denominator != 1: bad.append((e, m))
    return bad

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    R = Ring(tuple(range(1, N + 1)), N)
    G0 = species(R, [(1, [('X', 1)]), (1, [('E', 2)])])
    for name, Kt in [('X+C3', [(1, [('X', 1)]), (1, [('C', 3)])]),
                     ('X+E3', [(1, [('X', 1)]), (1, [('E', 3)])]),
                     ('X+3E3-X.E2 (virtual, egf x)', [(1, [('X', 1)]), (3, [('E', 3)]), (-1, [('X', 1), ('E', 2)])])]:
        K = species(R, Kt)
        G = conjugate(R, G0, K)
        bad = fixed_counts(R, G)
        nd = {e: c for e, c in G.items() if any(e[i] for i in range(1, R.n)) and R.D[[i for i in range(R.n) if e[i]][-1]] == 3 and all(e[i] == 0 for i in range(R.n) if R.D[i] not in (1, 3))}
        print(name, 'first bad fixed counts:', sorted(bad, key=lambda t: R.wt(t[0]))[:4], '| {1,3} non-decoupled terms:', sorted(nd.items(), key=lambda t: R.wt(t[0]))[:4])
