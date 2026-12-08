"""Frozen witness for the rho = 0 Mobius family (written and committed before its first run).

Family: g_a(z) = z/(1 - a z), F(z, y) = (1 + m a y) g_a(z), Phi = (F, g_a(y)) at D = {1, q}.
Claimed element of S_q: phi_m = y^(m-2) ((1 + a y) z + (m - 1) y)^2 / D_m(a y), D_m(t) = prod_{i=1..m} (1 + i t).
Genuine realisation (Lemma 2 of centraliser-prime-kernel-genuine): m0(n) X^n plus
m(j) = q m a^j/(q - 1) copies of X^j . (X^q / C_q), when (q - 1) | m a and m <= (q - 1) a^(q - 1).

W1  map identity phi(F, g(y)) = F_z phi, exact through weight N (m = 2..6, a = 1..3, q = 2, 3).
W2  Lie form: f phi_z + w(y) phi_y - phi f_z = 0 with (f, w) = log Phi (independent route).
W3  lambda: phi(z, 0) = 0 and y^(m-2) || phi for m >= 3; phi(z, 0) = z^2-multiple for m = 2.
W4  genuineness: multiplicities non-negative integers and the restriction recomputed from the
    cycle types of the powers of a q-cycle (permutations) equals F through weight N.
W5  rho = 0 (g_3 = g_2^2) and not decoupled (c_{1,1} != 0).
W6  q = 2, m = a = 3: G = X + 3X^2 + sum_{j>=1} 2 * 3^(j+1) X^j E_2 (no free part beyond size 2).
W7  certificate of prime-kernel-lines (lambda = 1 normalisation): infeasible for m = 3 (no lambda = 1
    element), feasible for m = 2.  Confirmation only.
M1  mutation: s = 1 + (m a + 1) y with the same phi; W1 must fail.
M2  mutation: zeta without the factor (1 + a y); W1 must fail.
M3  mutation: q = 2, m = 3, a = 2 violates m <= (q - 1) a^(q - 1); W4 must find a negative m0.
"""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'centraliser-cycle-index'))
sys.path.insert(0, os.path.join(HERE, '..', 'prime-kernel-lines'))
sys.path.insert(0, os.path.join(HERE, '..', 'prime-kernel-genuine'))
from ci import Ring                      # noqa: E402
from cert import certificate             # noqa: E402
from genuine import cyclic_cycle_types   # noqa: E402

def inv_y(R, A):
    """1/A for A a series with constant term 1 (run 1 had u = 1 - A here, which gives 1/(2 - A))."""
    u = R.add(A, R.one(), -1); r = R.one(); t = R.one()
    for _ in range(R.N + 1):
        t = R.scale(R.mul(t, u), -1)
        if not t: break
        r = R.add(r, t)
    return r

def family(R, m, a, s_shift=0, drop=False):
    q = R.D[1]; z = R.var(1); y = R.var(q)
    g = {}
    for n in range(1, R.N + 1): g = R.add(g, R.scale(R.pw(z, n, {}), Fr(a) ** (n - 1)))
    s = R.add(R.one(), R.scale(y, m * a + s_shift))
    F = R.mul(s, g)
    gy = R.subst(g, [y, {}])
    zeta = R.add(z if drop else R.mul(R.add(R.one(), R.scale(y, a)), z), R.scale(y, m - 1))
    D = R.one()
    for i in range(1, m + 1): D = R.mul(D, R.add(R.one(), R.scale(y, i * a)))
    phi = R.mul(R.mul(R.pw(y, m - 2, {}), R.mul(zeta, zeta)), inv_y(R, D))
    return F, gy, phi

def map_identity(R, F, gy, phi):
    lhs = R.subst(phi, [F, gy])
    rhs = R.mul(R.d(F, 1), phi)
    return not R.add(lhs, rhs, -1)

def decomposition(q, m, a, N):
    out = {}
    for n in range(1, N + 1):
        tot = Fr(0)
        j = n - q
        if j >= 1:
            c = Fr(m * a ** j)
            out[(n, j)] = q * c / (q - 1); tot += c / (q - 1)
        out[(n, n)] = Fr(a) ** (n - 1) - tot
    return out

def restriction(q, m, a, N):
    Z = {}
    for (n, j), mult in decomposition(q, m, a, N).items():
        if j == n:
            Z[(n, 0)] = Z.get((n, 0), 0) + mult; continue
        types = cyclic_cycle_types(q, j, 1)
        for ct in types:
            if set(ct) <= {1, q}:
                e = (ct.get(1, 0), ct.get(q, 0))
                Z[e] = Z.get(e, 0) + mult * Fr(1, len(types))
    return {e: c for e, c in Z.items() if c}

results = []
def check(name, ok, info=''):
    results.append((name, ok)); print(('PASS' if ok else 'FAIL'), name, info)

if __name__ == '__main__':
    N = 22
    for q in (2, 3):
        R = Ring((1, q), N)
        for m in range(2, 7):
            for a in (1, 2, 3):
                F, gy, phi = family(R, m, a)
                check(f'W1 q={q} m={m} a={a}', map_identity(R, F, gy, phi))
    for q, m, a in [(2, 3, 1), (2, 4, 2), (3, 3, 1), (3, 5, 2)]:
        R = Ring((1, q), N)
        F, gy, phi = family(R, m, a)
        f, w = R.log_map(R.phi_map(F))
        out = R.add(R.add(R.mul(f, R.d(phi, 1)), R.mul(w, R.d(phi, q))), R.mul(phi, R.d(f, 1)), -1)
        check(f'W2 q={q} m={m} a={a}', not out and bool(phi))
    for q in (2, 3):
        R = Ring((1, q), N)
        for m in range(2, 7):
            F, gy, phi = family(R, m, 2)
            low = min(e[1] for e in phi)
            if m == 2:
                ok = all(c == 0 for e, c in phi.items() if e[1] == 0 and e[0] != 2) and phi.get((2, 0), 0) != 0
            else:
                ok = low == m - 2 and phi.get((2, m - 2), 0) != 0
            check(f'W3 q={q} m={m}', ok)
    for q, m, a in [(2, 3, 3), (3, 3, 2), (5, 3, 4), (2, 4, 4), (3, 5, 4)]:
        Nw = 30 if q == 2 else 31
        assert (m * a) % (q - 1) == 0 and m <= (q - 1) * a ** (q - 1)
        dec = decomposition(q, m, a, Nw)
        okint = all(v >= 0 and v.denominator == 1 for v in dec.values())
        R = Ring((1, q), Nw)
        F, gy, phi = family(R, m, a)
        Zr = restriction(q, m, a, Nw)
        Fd = {e: c for e, c in F.items()}
        check(f'W4 q={q} m={m} a={a}', okint and Zr == Fd, f'(sizes <= {Nw})')
        g2, g3 = F.get((2, 0), 0), F.get((3, 0), 0)
        check(f'W5 q={q} m={m} a={a}', g3 == g2 * g2 and F.get((1, 1), 0) != 0 and g2 != 0)
    dec = decomposition(2, 3, 3, 30)
    ok = dec[(1, 1)] == 1 and dec[(2, 2)] == 3 and all(dec[(n, n)] == 0 for n in range(3, 31)) \
        and all(dec[(n, n - 2)] == 2 * 3 ** (n - 1) for n in range(3, 31))
    check('W6 q=2 m=a=3 closed form', ok)
    def Gser(m, a):
        def f(R):
            return family(R, m, a)[0]
        return f
    ok3 = certificate(Gser(3, 1), 2, 12)[0]
    ok2 = certificate(Gser(2, 1), 2, 12)[0]
    check('W7 certificate: m=3 infeasible, m=2 feasible (q=2, a=1, E=12)', (not ok3) and ok2)
    # mutations
    R = Ring((1, 2), N)
    F, gy, phi = family(R, 3, 1, s_shift=1)
    check('M1 detected (shifted s breaks W1)', not map_identity(R, F, gy, phi))
    F, gy, phi = family(R, 3, 1, drop=True)
    check('M2 detected (zeta without 1 + ay breaks W1)', not map_identity(R, F, gy, phi))
    dec = decomposition(2, 3, 2, 12)
    check('M3 detected (a too small gives negative m0)', any(v < 0 for v in dec.values()))
    nf = sum(1 for _, ok in results if not ok)
    print(f'{len(results)} checks, {nf} failures')
