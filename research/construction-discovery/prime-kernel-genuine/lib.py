"""Shared helpers: cycle indices of composite species restricted to D = {1, q}, the
per-order normal-form obstruction (Theorem 1 run as an algorithm), and the
certificate of prime-kernel-lines (imported unchanged)."""
import os, sys
from fractions import Fraction as Fr
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'prime-kernel-lines'))
sys.path.insert(0, os.path.join(HERE, '..', 'centraliser-cycle-index'))
from ci import Ring, species            # noqa: E402
from cert import certificate, rho       # noqa: E402

def Z_E_all(R):
    """Z_E = exp(sum_d x_d / d) restricted to D, truncated."""
    s = {}
    for d in R.D: s = R.add(s, R.scale(R.var(d), Fr(1, d)))
    r = R.one(); t = R.one()
    for j in range(1, R.N + 1):
        t = R.scale(R.mul(t, s), Fr(1, j)); r = R.add(r, t)
    return r

def Z_L_all(R):
    """Z_L = 1/(1 - x_1)."""
    r = R.one(); t = R.one()
    for _ in range(R.N): t = R.mul(t, R.var(1)); r = R.add(r, t)
    return r

def pleth(R, A, B):
    """Z_{A o B} = Z_A(Phi_B)."""
    return R.subst(A, R.phi_map(B))

def drop_const(A):
    return {k: c for k, c in A.items() if any(k)}

def obstruction(R, ZG, nmax):
    """Run the proof of Theorem 1 (prime-kernel record) as an algorithm on the
    field nu = log Phi_G at D = (1, q).  Returns (k, w, list of obstruction vectors
    per y-order n = 1..nmax): the coefficients of z^0..z^{k-2} of the y^n residual,
    which must vanish for a lambda = 1 element.  When an order is obstructed, the
    algorithm records it and continues with the solvable part (so later orders are
    'conditional' on earlier ones being zero)."""
    q = R.D[1]
    xi = R.log_map(R.phi_map(ZG))
    f, wy = xi[0], xi[1]
    w = {e[0]: c for e, c in f.items() if e[1] == 0}
    k = min(w)
    Zc = dict(R.var(1)); beta = {}
    obs = []
    for n in range(1, nmax + 1):
        # residual nu(Z) - (1 + beta(y)) w(Z)
        nuZ = R.add(R.mul(f, R.d(Zc, 1)), R.mul(wy, R.d(Zc, q)))
        wZ = R.subst({(a, 0): c for a, c in w.items()}, [Zc, R.var(q)])
        bt = R.one()
        for j, c in beta.items(): bt = R.add(bt, R.scale(R.pw(R.var(q), j, {}), c))
        res = R.add(nuZ, R.mul(bt, wZ), -1)
        V = R.N - (k - 1) * (n - 1)          # residual exact through weight V
        if q * n + k - 2 > V: break          # not enough precision for order n
        Rn = {e[0]: c for e, c in res.items() if e[1] == n and R.wt(e) <= V}
        # lower orders must already vanish (through the exact weight)
        assert not any(e[1] < n and c and R.wt(e) <= V for e, c in res.items()), 'lower order not cleared'
        obs.append([Rn.get(j, Fr(0)) for j in range(k - 1)])
        if any(obs[-1]): break   # first obstruction: S_q has no lambda = 1 element
        # solve L(u) - beta_n w = -Rn on the part z^{k-1}..: work with Laurent series of (u/w)'
        zmax = V - q * n
        # 1/w as Laurent coefficients: w = z^k * W(z)
        L_ = zmax + 2 * k + 2
        W = [w.get(k + i, Fr(0)) for i in range(L_)]
        inv = [Fr(1) / W[0]] + [Fr(0)] * (L_ - 1)
        for m in range(1, L_):
            inv[m] = -sum(W[i] * inv[m - i] for i in range(1, m + 1)) / W[0]
        inv2 = [sum(inv[i] * inv[m - i] for i in range(m + 1)) for m in range(L_)]  # 1/W^2
        # residue of (-Rn + b w)/w^2 = coefficient z^{-1}: (-Rn) * z^{-2k} inv2 and b * z^{-k} inv
        def coef_neg(m):  # coefficient of z^m in -Rn(z) z^{-2k} inv2
            return sum(-Rn.get(a, Fr(0)) * inv2[m + 2 * k - a] for a in range(0, m + 2 * k + 1) if 0 <= m + 2 * k - a < len(inv2))
        r_res = coef_neg(-1)
        rho_ = inv[k - 1]
        if rho_ == 0:
            obs[-1].append(r_res); b = Fr(0)   # rho = 0: the residue is a further obstruction
            if r_res: break
        else:
            b = -r_res / rho_
        beta[n] = b
        # integrate: (u/w) = sum_m coef(m) z^{m+1}/(m+1), m != -1, using only m >= -k-1 ... (lower poles are the obstruction, dropped)
        Uw = {}
        for m in range(-k - 1, zmax - k + 1):
            if m == -1: continue
            c = coef_neg(m) + (b * inv[m + k] if m + k >= 0 else 0)
            if c: Uw[m + 1] = c / (m + 1)
        # u = w * Uw
        u = {}
        for e1, c1 in Uw.items():
            for a, c2 in w.items():
                if e1 + a >= 0 and e1 + a <= zmax: u[e1 + a] = u.get(e1 + a, 0) + c1 * c2
        for a, c in u.items():
            if c and a + q * n <= V - (k - 1): Zc[(a, n)] = Zc.get((a, n), 0) + c
    return k, w, obs
