#!/usr/bin/env python3
"""Finite witness for library/laws/site-pointing.md.

Gamma_{R,Q}[U, V]: functions f from the edge set V to the site set Q[U], with an
R-structure on every fibre f^{-1}(p), p in Q[U] (empty fibres included, so a
site whose fibre is empty needs R[emptyset] nonempty).  Transport along
(sigma, tau): sites move by Q[sigma], edges by tau, fibre structures by R[tau].

Section 1: the site-pointing law  R(Y) . d/dY Gamma  ~  R'(Y) . (Q x_X Gamma)
           checked as an explicit map: into, bijective, inverse, equivariant
           under every (sigma, tau) in S_U x S_V.
Section 2: Ex. 3.30 a ii direct form  d/dY Gamma_mult ~ Q x_X Gamma_mult.
Section 3: cycle index Z_Gamma = sum_sigma x^sigma prod_k Z_R(y_k, y_2k, ...)^{c_k(Q[sigma])} / n!
           against brute-force fixed points.
Section 4: the cycle-index identity Z_R . d/dy1 Z_Gamma = (d/dy1 Z_R) . (Z_Q x_x Z_Gamma)
           and, for Q = p^[2], the operator form (x1^2 d1^2 / 2 + x2 d2).
Section 5: exponential identity R(y) d/dy Gamma(x,y) = R'(y) sum_n q_n gamma_n(y) x^n/n!.

Run: python3 -I witness.py
"""
import itertools
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial

STAR = "*"

# ---------------------------------------------------------------- R species
# An R-structure on a finite set S is (frozenset(S), data); transport maps both.


def r_structs(kind, S):
    S = list(S)
    n = len(S)
    fs = frozenset(S)
    if kind == "1+X":
        return [(fs, None)] if n <= 1 else []
    if kind == "E":
        return [(fs, None)]
    if kind == "E+":
        return [(fs, None)] if n >= 1 else []
    if kind == "L":
        return [(fs, p) for p in itertools.permutations(sorted(S, key=str))]
    if kind == "C":
        if n == 0:
            return []
        out = set()
        for p in itertools.permutations(sorted(S, key=str)):
            out.add(canon_cycle(p))
        return [(fs, c) for c in sorted(out, key=str)]
    if kind == "1+X+E2":  # fibres of size <= 2, unstructured: a non-exponential R
        return [(fs, None)] if n <= 2 else []
    raise ValueError(kind)


def canon_cycle(p):
    if not p:
        return p
    i = min(range(len(p)), key=lambda j: str(p[j]))
    return tuple(p[i:] + p[:i])


def r_transport(kind, rs, tau):
    fs, data = rs
    nfs = frozenset(tau(x) for x in fs)
    if data is None:
        return (nfs, None)
    nd = tuple(tau(x) for x in data)
    if kind == "C":
        nd = canon_cycle(nd)
    return (nfs, nd)


# ---------------------------------------------------------------- Q species (sites)


def q_sites(kind, U):
    U = sorted(U)
    if kind == "P2":  # 2-subsets: graphs
        return [frozenset(c) for c in itertools.combinations(U, 2)]
    if kind == "P3":  # 3-subsets: 3-uniform hypergraphs
        return [frozenset(c) for c in itertools.combinations(U, 3)]
    if kind == "X2E":  # ordered pairs of distinct vertices: digraphs
        return [p for p in itertools.permutations(U, 2)]
    if kind == "P":  # all subsets
        return [frozenset(c) for k in range(len(U) + 1) for c in itertools.combinations(U, k)]
    if kind == "XE":  # single vertices: loops only
        return [(u,) for u in U]
    raise ValueError(kind)


def q_transport(kind, site, sigma):
    if isinstance(site, frozenset):
        return frozenset(sigma(x) for x in site)
    return tuple(sigma(x) for x in site)


# ---------------------------------------------------------------- Gamma_{R,Q}
# A Gamma-structure is a frozenset of (site, rstruct) covering every site exactly once.


def gamma_structs(R, Q, U, V):
    sites = q_sites(Q, U)
    V = sorted(V, key=str)
    out = []
    for f in itertools.product(range(len(sites)), repeat=len(V)):
        fib = defaultdict(list)
        for v, i in zip(V, f):
            fib[i].append(v)
        choices = [r_structs(R, fib[i]) for i in range(len(sites))]
        if any(not c for c in choices):
            continue
        for pick in itertools.product(*choices):
            out.append(frozenset(zip(sites, pick)))
    return out


def gamma_transport(R, Q, g, sigma, tau):
    return frozenset((q_transport(Q, s, sigma), r_transport(R, rs, tau)) for s, rs in g)


def deriv_R(R):
    """R' as an R-kind evaluated on S + {STAR}."""
    return R


# LHS of the law on (U, V): (W, r, g), W subset V, r in R[W], g in Gamma[U, (V - W) + STAR]
def lhs_structs(R, Q, U, V):
    V = list(V)
    out = []
    for k in range(len(V) + 1):
        for W in itertools.combinations(sorted(V, key=str), k):
            rest = [v for v in V if v not in W] + [STAR]
            for r in r_structs(R, W):
                for g in gamma_structs(R, Q, U, rest):
                    out.append(("L", r, g))
    return out


# RHS on (U, V): (s, p, g'), s in R'[B] = R[B + STAR], p in Q[U], g' in Gamma[U, V - B]
def rhs_structs(R, Q, U, V):
    V = list(V)
    out = []
    sites = q_sites(Q, U)
    for k in range(len(V) + 1):
        for B in itertools.combinations(sorted(V, key=str), k):
            rest = [v for v in V if v not in B]
            for s in r_structs(R, list(B) + [STAR]):
                for p in sites:
                    for g in gamma_structs(R, Q, U, rest):
                        out.append(("R", s, p, g))
    return out


def phi(t):
    _, r, g = t
    (p, s), = [(site, rs) for site, rs in g if STAR in rs[0]]
    g2 = frozenset((site, rs) for site, rs in g if site != p) | {(p, r)}
    return ("R", s, p, g2)


def psi(t):
    _, s, p, g2 = t
    (r,), = [[rs for site, rs in g2 if site == p]]
    g = frozenset((site, rs) for site, rs in g2 if site != p) | {(p, s)}
    return ("L", r, g)


def ext(m):
    return lambda x: x if x == STAR else m[x]


def transport_lhs(R, Q, t, sigma, tau):
    _, r, g = t
    return ("L", r_transport(R, r, tau), gamma_transport(R, Q, g, sigma, tau))


def transport_rhs(R, Q, t, sigma, tau):
    _, s, p, g = t
    return ("R", r_transport(R, s, tau), q_transport(Q, p, sigma), gamma_transport(R, Q, g, sigma, tau))


def perms(S):
    S = list(S)
    for p in itertools.permutations(S):
        yield dict(zip(S, p))


FAIL = []
COUNT = Counter()


def check(sec, ok, msg):
    COUNT[sec] += 1
    if not ok:
        FAIL.append((sec, msg))


def section1(cases):
    for R, Q, nmax, mmax in cases:
        for n in range(nmax + 1):
            U = list(range(1, n + 1))
            for m in range(mmax + 1):
                V = ["v%d" % i for i in range(1, m + 1)]
                L = lhs_structs(R, Q, U, V)
                Rs = rhs_structs(R, Q, U, V)
                Lset, Rset = set(L), set(Rs)
                check(1, len(Lset) == len(L) and len(Rset) == len(Rs), f"dup {R} {Q} {n} {m}")
                im = [phi(t) for t in L]
                check(1, set(im) <= Rset and len(set(im)) == len(L) == len(Rset),
                      f"phi not bijective {R} {Q} n={n} m={m}: |L|={len(L)} |R|={len(Rset)}")
                check(1, all(psi(phi(t)) == t for t in L), f"psi.phi {R} {Q} {n} {m}")
                check(1, all(phi(psi(t)) == t for t in Rs), f"phi.psi {R} {Q} {n} {m}")
                ok = True
                for sg in perms(U):
                    for tu in perms(V):
                        s_, t_ = ext(sg), ext(tu)
                        for t in L:
                            if phi(transport_lhs(R, Q, t, s_, t_)) != transport_rhs(R, Q, phi(t), s_, t_):
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        break
                check(1, ok, f"equivariance {R} {Q} {n} {m}")


def section2(cases):
    # d/dY Gamma_mult ~ Q x_X Gamma_mult : delete the marked edge, remember its site
    for Q, nmax, mmax in cases:
        for n in range(nmax + 1):
            U = list(range(1, n + 1))
            for m in range(mmax + 1):
                V = ["v%d" % i for i in range(1, m + 1)]
                L = gamma_structs("E", Q, U, V + [STAR])
                Rs = [(p, g) for p in q_sites(Q, U) for g in gamma_structs("E", Q, U, V)]

                def f(g):
                    (p,), = [[site for site, rs in g if STAR in rs[0]]]
                    return (p, frozenset((site, (rs[0] - {STAR}, None)) for site, rs in g))

                def h(t):
                    p, g = t
                    return frozenset((site, ((rs[0] | {STAR}) if site == p else rs[0], None)) for site, rs in g)

                im = [f(g) for g in L]
                check(2, set(im) == set(Rs) and len(set(im)) == len(L) == len(Rs), f"mult bij {Q} {n} {m}")
                check(2, all(h(f(g)) == g for g in L), f"mult inv {Q} {n} {m}")
                ok = all(f(gamma_transport("E", Q, g, ext(sg), ext(tu))) ==
                         (q_transport(Q, f(g)[0], ext(sg)), gamma_transport("E", Q, f(g)[1], ext(sg), ext(tu)))
                         for sg in perms(U) for tu in perms(V) for g in L)
                check(2, ok, f"mult equivariance {Q} {n} {m}")


# ---------------------------------------------------------------- series
# Polynomials: dict monomial -> Fraction; monomial = (xtuple, ytuple) of exponents of
# x_1.. x_N, y_1.. y_M (fixed lengths).
NX, NY = 6, 6


def cyc_type(perm, elems):
    seen, ct = set(), [0] * (max(len(elems), 1) + 1)
    for e in elems:
        if e in seen:
            continue
        k, x = 0, e
        while x not in seen:
            seen.add(x)
            x = perm(x)
            k += 1
        ct[k] += 1
    return ct


def mono(ctx, cty):
    xs = tuple((ctx[i] if i < len(ctx) else 0) for i in range(1, NX + 1))
    ys = tuple((cty[i] if i < len(cty) else 0) for i in range(1, NY + 1))
    return (xs, ys)


def padd(a, b, c=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


def pmul(a, b, ydeg=None):
    out = {}
    for (ax, ay), av in a.items():
        for (bx, by), bv in b.items():
            ky = tuple(i + j for i, j in zip(ay, by))
            if ydeg is not None and sum((i + 1) * e for i, e in enumerate(ky)) > ydeg:
                continue
            k = (tuple(i + j for i, j in zip(ax, bx)), ky)
            out[k] = out.get(k, 0) + av * bv
    return {k: v for k, v in out.items() if v}


def dy1(a):
    out = {}
    for (ax, ay), v in a.items():
        if ay[0]:
            k = (ax, (ay[0] - 1,) + ay[1:])
            out[k] = out.get(k, 0) + v * ay[0]
    return out


def zdeg(mon):
    return sum((i + 1) * e for i, e in enumerate(mon[0])), sum((i + 1) * e for i, e in enumerate(mon[1]))


def brute_Z_gamma(R, Q, nmax, mmax):
    Z = {}
    for n in range(nmax + 1):
        U = list(range(1, n + 1))
        for m in range(mmax + 1):
            V = ["v%d" % i for i in range(1, m + 1)]
            G = gamma_structs(R, Q, U, V)
            for sg in perms(U):
                for tu in perms(V):
                    fx = sum(1 for g in G if gamma_transport(R, Q, g, ext(sg), ext(tu)) == g)
                    if fx:
                        k = mono(cyc_type(ext(sg), U), cyc_type(ext(tu), V))
                        Z[k] = Z.get(k, 0) + Fraction(fx, factorial(n) * factorial(m))
    return Z


def brute_Z_R_in_y(R, mmax, shift=False):
    """Z_R (or Z_{R'} if shift) in y-variables."""
    Z = {}
    for m in range(mmax + 1):
        V = ["v%d" % i for i in range(1, m + 1)]
        S = r_structs(R, V + [STAR]) if shift else r_structs(R, V)
        for tu in perms(V):
            fx = sum(1 for s in S if r_transport(R, s, ext(tu)) == s)
            if fx:
                k = mono([0], cyc_type(ext(tu), V))
                Z[k] = Z.get(k, 0) + Fraction(fx, factorial(m))
    return Z


def plethy_y(Zr, k, mmax):
    """Z_R(y_k, y_2k, ...) truncated to y-degree mmax."""
    out = {}
    for (ax, ay), v in Zr.items():
        ny = [0] * NY
        ok = True
        for i, e in enumerate(ay):
            if e:
                j = (i + 1) * k
                if j > NY:
                    ok = False
                    break
                ny[j - 1] += e
        if ok and sum((i + 1) * e for i, e in enumerate(ny)) <= mmax:
            kk = (ax, tuple(ny))
            out[kk] = out.get(kk, 0) + v
    return out


def formula_Z_gamma(R, Q, nmax, mmax):
    Zr = brute_Z_R_in_y(R, mmax)
    Z = {}
    one = {((0,) * NX, (0,) * NY): Fraction(1)}
    for n in range(nmax + 1):
        U = list(range(1, n + 1))
        sites = q_sites(Q, U)
        for sg in perms(U):
            qperm = {s: q_transport(Q, s, ext(sg)) for s in sites}
            ct = cyc_type(lambda s: qperm[s], sites) if sites else [0]
            term = dict(one)
            for k, c in enumerate(ct):
                if k == 0 or c == 0:
                    continue
                pk = plethy_y(Zr, k, mmax)
                for _ in range(c):
                    term = pmul(term, pk, mmax)
            xm = mono(cyc_type(ext(sg), U), [0])[0]
            for (ax, ay), v in term.items():
                kk = (xm, ay)
                Z[kk] = Z.get(kk, 0) + v / factorial(n)
    return {k: v for k, v in Z.items() if v}


def q_fix_count(Q, n_ct):
    """fix Q[sigma] for one sigma of the given x-cycle type."""
    U, perm, nxt = [], {}, 1
    for k, c in enumerate(n_ct, start=1):
        for _ in range(c):
            cyc = list(range(nxt, nxt + k))
            nxt += k
            U += cyc
            for i, e in enumerate(cyc):
                perm[e] = cyc[(i + 1) % k]
    return sum(1 for s in q_sites(Q, U) if q_transport(Q, s, lambda x: perm[x]) == s)


def section3(cases):
    for R, Q, nmax, mmax in cases:
        B = brute_Z_gamma(R, Q, nmax, mmax)
        F = formula_Z_gamma(R, Q, nmax, mmax)
        check(3, B == F, f"Z formula {R} {Q} n<={nmax} m<={mmax}: diff {set(B.items()) ^ set(F.items())}")


def section4(cases):
    for R, Q, nmax, mmax in cases:
        Zg = brute_Z_gamma(R, Q, nmax, mmax)
        Zr = brute_Z_R_in_y(R, mmax)
        Zr1 = brute_Z_R_in_y(R, mmax, shift=True)
        trunc = lambda P: {k: v for k, v in P.items() if zdeg(k)[1] <= mmax - 1}
        check(4, trunc(Zr1) == trunc(dy1(Zr)), f"Z_R' = d1 Z_R {R}")
        # Z_Q x_x Z_Gamma: multiply each coefficient by fix Q[sigma]
        QxG = {k: v * q_fix_count(Q, k[0]) for k, v in Zg.items()}
        QxG = {k: v for k, v in QxG.items() if v}
        lhs = pmul(Zr, dy1(Zg))
        rhs = pmul(Zr1, QxG)  # Z_{R'} computed from R[B + *] directly
        # compare up to y-degree mmax - 1 (dy1 of a truncation is exact there)
        check(4, trunc(lhs) == trunc(rhs), f"Z identity {R} {Q}")
        if Q == "P2":
            # operator (x1^2 d1^2 / 2 + x2 d2) applied to Z_Gamma equals Z_Q x_x Z_Gamma
            op = {}
            for (ax, ay), v in Zg.items():
                c = Fraction(ax[0] * (ax[0] - 1), 2) + ax[1]
                if c:
                    op[(ax, ay)] = v * c
            check(4, op == QxG, f"operator form {R}")


def section5(cases):
    for R, Q, nmax, mmax in cases:
        # exponential series coefficients gamma_n(y) as polynomials in y via |Gamma[n, m]|
        def gcount(n, m):
            return len(gamma_structs(R, Q, list(range(1, n + 1)), ["v%d" % i for i in range(1, m + 1)]))
        rc = [len(r_structs(R, ["v%d" % i for i in range(1, m + 1)])) for m in range(mmax + 2)]
        for n in range(nmax + 1):
            q = len(q_sites(Q, list(range(1, n + 1))))
            g = [Fraction(gcount(n, m), factorial(m)) for m in range(mmax + 1)]
            Ry = [Fraction(rc[m], factorial(m)) for m in range(mmax + 1)]
            Rpy = [Fraction(rc[m + 1], factorial(m)) for m in range(mmax + 1)]
            dg = [g[m + 1] * (m + 1) for m in range(mmax)]
            for d in range(mmax):
                lhs = sum(Ry[i] * dg[d - i] for i in range(d + 1))
                rhs = q * sum(Rpy[i] * g[d - i] for i in range(d + 1))
                check(5, lhs == rhs, f"exp identity {R} {Q} n={n} y^{d}")


def section6():
    """Controls: the plain deletion law d/dY Gamma_R ~ Q x_X Gamma_R (Ex. 3.30 a ii's shape)
    fails for R other than E, so the factor R(Y), R'(Y) is needed: compare cardinalities."""
    for R, U, V in [("1+X", [1, 2, 3], ["v1"]), ("L", [1, 2, 3], ["v1"]), ("C", [1, 2], ["v1", "v2"])]:
        a = len(gamma_structs(R, "P2", U, V + [STAR]))
        b = len(q_sites("P2", U)) * len(gamma_structs(R, "P2", U, V))
        check(6, a != b, f"control {R}: {a} vs {b} should differ")


def main():
    quick = "--quick" in sys.argv
    law_cases = [
        ("1+X", "P2", 4, 2), ("E", "P2", 4, 2), ("L", "P2", 3, 3), ("C", "P2", 3, 2),
        ("E+", "P2", 3, 3), ("1+X+E2", "P2", 3, 3),
        ("1+X", "P3", 4, 2), ("E", "X2E", 3, 2), ("L", "X2E", 3, 2),
        ("1+X", "P", 3, 2), ("E", "XE", 3, 3), ("1+X", "XE", 3, 3), ("L", "XE", 3, 3),
    ]
    if quick:
        law_cases = law_cases[:2]
    section1(law_cases)
    section2([("P2", 4, 2), ("X2E", 3, 2), ("P3", 4, 2)])
    series_cases = [
        ("1+X", "P2", 4, 3), ("E", "P2", 4, 3), ("L", "P2", 3, 3), ("C", "P2", 3, 3),
        ("1+X", "X2E", 3, 3), ("E+", "P2", 3, 3), ("1+X+E2", "P3", 4, 3), ("C", "XE", 3, 3),
    ]
    if quick:
        series_cases = series_cases[:1]
    section3(series_cases)
    section4(series_cases)
    section5(series_cases + [("1+X", "P", 4, 4), ("L", "X2E", 4, 3)])
    section6()
    for sec in sorted(COUNT):
        print(f"section {sec}: {COUNT[sec]} checks")
    print(f"total {sum(COUNT.values())} checks, {len(FAIL)} failures")
    for f in FAIL[:20]:
        print("FAIL", f)
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
