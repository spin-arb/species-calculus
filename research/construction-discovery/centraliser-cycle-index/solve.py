"""Truncated vertical problem: phi with nu_xi(phi) = phi * d_1 xi_1 (exact over Q)."""
from fractions import Fraction as Fr
from math import lcm
from ci import Ring

def monomials(R, wmax, wmin=1):
    out = []
    def rec(i, cur, w):
        if i == R.n:
            if wmin <= w <= wmax: out.append(tuple(cur))
            return
        d = R.D[i]; k = 0
        while w + d * k <= wmax:
            cur.append(k); rec(i + 1, cur, w + d * k); cur.pop(); k += 1
    rec(0, [], 0); return out

def support_lcm(R, e):
    l = 1
    for d, k in zip(R.D, e):
        if k: l = lcm(l, d)
    return l

def rref_kernel(cols, rows_of):
    """cols: list of column keys; rows_of[j] = dict row->value for column j.
    Returns kernel basis as list of dict col->Fraction."""
    pivots = {}   # row -> (col index, reduced column vector)
    # Column-wise elimination: build basis of column space, track combos.
    basis = []    # list of (vec dict row->val, combo dict colidx->val, pivot row)
    kernel = []
    for j, c in enumerate(cols):
        v = dict(rows_of[j]); combo = {j: Fr(1)}
        for (bv, bc, pr) in basis:
            if pr in v and v[pr]:
                f = v[pr] / bv[pr]
                for r, x in bv.items():
                    v[r] = v.get(r, 0) - f * x
                    if not v[r]: del v[r]
                for cc, x in bc.items():
                    combo[cc] = combo.get(cc, 0) - f * x
                    if not combo[cc]: del combo[cc]
        if v:
            pr = min(v)  # any nonzero row
            basis.append((v, combo, pr))
        else:
            kernel.append(combo)
    return kernel

def vertical_kernel(R, xi, k, Dw, mode='unconstrained', m=None):
    E = Dw + k - 1
    cols = monomials(R, Dw)
    if mode == 'ideal':
        cols = [e for e in cols if support_lcm(R, e) == m]
    d1xi = R.d(xi[0], 1)
    rows_of = []
    for e in cols:
        ph = {e: Fr(1)}
        out = R.add(R.field(xi, ph), R.mul(ph, d1xi), -1)
        rows_of.append({kk: v for kk, v in out.items() if R.wt(kk) <= E})
    # order columns by descending weight so kernel combos are found; then lowest weights
    order = sorted(range(len(cols)), key=lambda j: -R.wt(cols[j]))
    ker = rref_kernel([cols[j] for j in order], [rows_of[j] for j in order])
    ker = [{cols[order[j]]: v for j, v in kv.items()} for kv in ker]
    # lowest weights: echelonise by ascending weight
    lows = []
    vecs = [dict(v) for v in ker]
    keyorder = sorted(cols, key=lambda e: (R.wt(e), e))
    pos = {e: i for i, e in enumerate(keyorder)}
    reduced = []
    for v in vecs:
        for (pv, lead) in reduced:
            if lead in v and v[lead]:
                f = v[lead] / pv[lead]
                for kk, x in pv.items():
                    v[kk] = v.get(kk, 0) - f * x
                    if not v[kk]: del v[kk]
        if v:
            lead = min(v, key=lambda e: pos[e]); reduced.append((v, lead))
    lows = sorted(R.wt(lead) for v, lead in reduced)
    return len(cols), lows, reduced
