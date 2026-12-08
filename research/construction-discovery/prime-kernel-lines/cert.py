"""Exact finite certificate for S_q(G) at D = {1, q} (rule frozen in log.md).

Unknowns: coefficients of phi of weight <= E-1 (z weight 1, y weight q).
Equations: weight <= E of  f phi_z + w(y) phi_y - phi f_z = 0,
plus phi(z, 0) = w(z) through weight E-1.  Infeasible => no lambda = 1 element.
"""
import sys
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'centraliser-cycle-index'))
from ci import Ring, species

def nu_xi(G_terms, q, E):
    R = Ring((1, q), E + 2)
    ZG = G_terms(R) if callable(G_terms) else species(R, G_terms)
    xi = R.log_map(R.phi_map(ZG))
    return R, xi

def k_of(R, xi):
    w = {e[0]: c for e, c in xi[0].items() if e[1] == 0}
    return min(w), w

def monos(q, wmax):
    return [(a, b) for b in range(wmax // q + 1) for a in range(wmax - q * b + 1)]

def solve_affine(eqs, unknowns):
    """eqs: list of (dict var->coef, rhs). Gaussian elimination over Q.
    Returns (consistent, solution dict or None, rank)."""
    rows = [(dict(c), r) for c, r in eqs]
    piv = []  # (var, row)
    sol_rows = []
    for c, r in rows:
        for v, (pc, pr) in sol_rows:
            if v in c and c[v]:
                f = c[v]
                for vv, x in pc.items():
                    c[vv] = c.get(vv, 0) - f * x
                    if not c[vv]: del c[vv]
                r -= f * pr
        if not c:
            if r != 0: return False, None, len(sol_rows)
            continue
        v = min(c); f = c[v]
        c = {vv: x / f for vv, x in c.items()}; r = r / f
        # back-substitute into existing rows
        new = []
        for v2, (pc, pr) in sol_rows:
            if v in pc and pc[v]:
                g = pc[v]
                for vv, x in c.items():
                    pc[vv] = pc.get(vv, 0) - g * x
                    if not pc[vv]: del pc[vv]
                pr -= g * r
            new.append((v2, (pc, pr)))
        sol_rows = new + [(v, (c, r))]
    return True, {v: (pc, pr) for v, (pc, pr) in sol_rows}, len(sol_rows)

def certificate(G_terms, q, E, lam=1, drop_wy=False, top=1, nonlog=False):
    R, xi = nu_xi(G_terms, q, E)
    if nonlog:
        ZG = G_terms(R) if callable(G_terms) else species(R, G_terms)
        P = R.phi_map(ZG); xi = [R.add(P[0], R.var(1), -1), R.add(P[1], R.var(q), -1)]
    f, wy = xi[0], ({} if drop_wy else xi[1])
    k, w = k_of(R, xi)
    unk = monos(q, E - top)
    # operator applied to each basis monomial
    df = R.d(f, 1)
    eqs = {}
    for e in unk:
        ph = {(e[0], e[1]): Fr(1)}
        out = R.add(R.add(R.mul(f, R.d(ph, 1)), R.mul(wy, R.d(ph, q))), R.mul(ph, df), -1)
        for kk, v in out.items():
            if R.wt(kk) <= E:
                eqs.setdefault(kk, {})[e] = eqs.setdefault(kk, {}).get(e, 0) + v
    system = [(c, Fr(0)) for c in eqs.values()]
    for a in range(1, E - top + 1):
        system.append(({(a, 0): Fr(1)}, lam * w.get(a, Fr(0))))
    ok, sol, rank = solve_affine(system, unk)
    return ok, k, w, f, sol

def rho(w, k):
    """residue of 1/w."""
    a = [w.get(k + i, Fr(0)) / w[k] for i in range(k)]
    # 1/w = z^-k / w_k * 1/(1 + sum a_i z^i); need coefficient of z^{k-1} of inverse
    inv = [Fr(1)] + [Fr(0)] * (k - 1)
    for n in range(1, k):
        inv[n] = -sum(a[i] * inv[n - i] for i in range(1, n + 1))
    return inv[k - 1] / w[k]

if __name__ == '__main__':
    import time
    tests = {
        'X+E2+E4': [(1, [('X', 1)]), (1, [('E', 2)]), (1, [('E', 4)])],
        'X+E2+X.C3': [(1, [('X', 1)]), (1, [('E', 2)]), (1, [('X', 1), ('C', 3)])],
        'X+E2+X2.C3': [(1, [('X', 1)]), (1, [('E', 2)]), (1, [('X', 2), ('C', 3)])],
        'X+E2 (decoupled at 3)': [(1, [('X', 1)]), (1, [('E', 2)])],
    }
    for name, G in tests.items():
        for E in range(6, int(sys.argv[1]) + 1, 2):
            t = time.time()
            ok, k, w, f, _ = certificate(G, 3, E)
            print(name, 'q=3 E=%d' % E, 'consistent' if ok else 'INFEASIBLE', 'k=%d' % k, 'rho=%s' % rho(w, k), '%.1fs' % (time.time() - t), flush=True)
            if not ok: break
