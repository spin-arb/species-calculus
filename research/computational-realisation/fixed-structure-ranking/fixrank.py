"""Structures fixed by a permutation, ranked; and uniform isomorphism types.

For the species expressions of ../type-generation/typegen.py (1, X, E, E_k, L,
C, S with +, ., o (G[0] empty), derivative, pointing, cartesian product and
guarded recursion), this module adds

  fix_count(F, lam)          |Fix F[sigma]| for sigma of cycle type lam
                             (lam a sorted tuple of cycle lengths);
  fix_unrank(F, U, sig, r)   the r-th F-structure on the label tuple U that is
                             fixed by the permutation sig (a dict U -> U),
                             0 <= r < fix_count(F, type(sig));
  type_unrank(F, n, R)       for 0 <= R < n! * (number of types of order n),
                             an F-structure on [n]; every isomorphism type is
                             the image of exactly n! values of R;
  random_type(F, n, rng)     type_unrank at a uniform R: a uniformly random
                             isomorphism type (as a representative structure).

Structures, transport and the plain labelled ranking are typegen's; nothing
there is changed.  Every choice made below depends only on positions in U
and on the cycle structure of sig, never on the labels themselves, which is
what makes the ranking natural (library/realisations/fixed-structures.md).
Standard library only.
"""
import os, sys
from math import comb, factorial, gcd
from collections import Counter
from itertools import product as iproduct
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "type-generation"))
import typegen as T
from typegen import comb_unrank, perm_unrank, cyc_norm, lk

MUT = set()        # deliberately wrong rules, switched on by the witness only

# ------------------------------------------------------------------ cycle types
def norm(lam):
    return tuple(sorted(lam))

def cycles_of(U, sig):
    """Cycles of sig, ordered by the position in U of their first element;
    each cycle listed from that element: [x, sig x, sig^2 x, ...]."""
    seen, out = set(), []
    if "cycles-by-label" in MUT: U = sorted(U, key=lk)
    for x in U:
        if x in seen: continue
        c, y = [], x
        while y not in seen:
            seen.add(y); c.append(y); y = sig[y]
        out.append(c)
    return out

def ctype(U, sig):
    return norm(len(c) for c in cycles_of(U, sig))

def zee(lam):
    z = 1
    for i, m in Counter(lam).items(): z *= i ** m * factorial(m)
    return z

def partitions(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield p + (k,)

def units(d):
    return [u for u in range(d) if gcd(u, d) == 1] if d > 1 else [0]

def power(sig, k, dom):
    out = {}
    for x in dom:
        y = x
        for _ in range(k): y = sig[y]
        out[x] = y
    return out

def euler_phi(d):
    return len(units(d))

# ------------------------------------------------------------------ counting
def fix_count(F, lam):
    lam = norm(lam)
    memo = F.__dict__.setdefault("_fixc", {})
    if lam not in memo:
        memo[lam] = None
        memo[lam] = _fc(F, lam)
    if memo[lam] is None:
        raise RecursionError("unguarded recursion in fix_count")
    return memo[lam]

def _fc(F, lam):
    n = sum(lam)
    if isinstance(F, T.One): return 1 if n == 0 else 0
    if isinstance(F, T.Xs): return 1 if lam == (1,) else 0
    if isinstance(F, T.Ek): return 1 if F.ok(n) else 0
    if isinstance(F, T.Ls): return factorial(n) if all(l == 1 for l in lam) else 0
    if isinstance(F, T.Cs):
        if n == 0 or len(set(lam)) != 1: return 0
        d, k = lam[0], len(lam)
        nu = 1 if "C-one-unit" in MUT else euler_phi(d)
        return nu * factorial(k - 1) * d ** (k - 1)
    if isinstance(F, T.Ss):
        v = 1
        for l, m in Counter(lam).items(): v *= l ** m * factorial(m)
        return v
    if isinstance(F, T.Sum): return fix_count(F.F, lam) + fix_count(F.G, lam)
    if isinstance(F, T.Cart): return fix_count(F.F, lam) * fix_count(F.G, lam)
    if isinstance(F, T.Point): return fix_count(F.F, lam) * lam.count(1)
    if isinstance(F, T.Der): return fix_count(F.F, lam + (1,))
    if isinstance(F, T.Rec): return fix_count(F.body, lam)
    if isinstance(F, T.Prod):
        tot = 0
        for mu, rest, w in _splits(lam):
            f = fix_count(F.F, mu)                 # F first: guarded recursion
            if f: tot += w * f * fix_count(F.G, rest)
        return tot
    if isinstance(F, T.Comp):
        tot = 0
        for nu in block_types(F, lam):
            a = asm(F, lam, nu)
            if a: tot += a * fix_count(F.F, nu)
        return tot
    raise TypeError(F)

def _splits(lam):
    """(mu, lam - mu, prod C(m_l, k_l)) over sub-multisets mu of lam, in a fixed order."""
    cnt = sorted(Counter(lam).items())
    for ks in iproduct(*[range(m + 1) for _, m in cnt]):
        mu, rest, w = [], [], 1
        for (l, m), k in zip(cnt, ks):
            mu += [l] * k; rest += [l] * (m - k); w *= comb(m, k)
        yield norm(mu), norm(rest), w

def _selections(avail, ell):
    """Selection vectors: how many further cycles of each length m (ell | m) join
    an anchored orbit of blocks of length ell.  avail: sorted [(m, available)]."""
    cand = [(m, a) for m, a in avail if m % ell == 0]
    for ks in iproduct(*[range(a + 1) for _, a in cand]):
        yield [(m, k) for (m, _), k in zip(cand, ks)], [a for _, a in cand]

def _anchor_terms(lam, L0, ells):
    """Terms of the anchored decomposition of an assembly on cycles lam whose
    first cycle has length L0 and whose anchored orbit of blocks has length
    ell in ells: (ell, sel, weight, rho, lam').  weight counts the further
    cycles joining and their residues; rho is the cycle type of sig^ell on
    the anchored block; lam' the cycles left for the other orbits."""
    rest = list(lam); rest.remove(L0)
    avail = sorted(Counter(rest).items())
    for ell in sorted(set(ells)):
        if L0 % ell: continue
        for sel, avs in _selections(avail, ell):
            K = sum(k for _, k in sel)
            w = 1
            for (m, k), a in zip(sel, avs): w *= comb(a, k)
            if "comp-no-residues" not in MUT: w *= ell ** K
            rho = norm([L0 // ell] + [m // ell for m, k in sel for _ in range(k)])
            lam2 = list(rest)
            for m, k in sel:
                for _ in range(k): lam2.remove(m)
            yield ell, sel, w, rho, norm(lam2)

def asm_table(F, lam, whole=True):
    """{nu: number of sig-fixed G-assemblies on a set where sig has cycle type
    lam (a sig-invariant partition with a G-structure on each block, the
    family fixed by sig) whose induced permutation of the blocks has type nu}.
    whole=False leaves out the one-block assembly with nu = (1,), whose G-factor
    is G on the whole set; the recursion only ever asks for strictly smaller
    sets with whole=True, which keeps guarded recursion guarded."""
    lam = norm(lam)
    memo = F.__dict__.setdefault("_asm_fix", {})
    key = (lam, whole)
    if key in memo:
        if memo[key] is None: raise RecursionError("unguarded")
        return memo[key]
    memo[key] = None
    if not lam:
        res = {(): 1}
    else:
        res = Counter()
        n = sum(lam)
        for ell, sel, w, rho, lam2 in _anchor_terms(lam, lam[0], range(1, lam[0] + 1)):
            if not whole and ell == 1 and sum(rho) == n: continue
            sub = asm_table(F, lam2, True)
            if not sub: continue
            g = fix_count(F.G, rho)
            if not g: continue
            for nu2, a in sub.items():
                res[norm(nu2 + (ell,))] += w * g * a
        res = {k: v for k, v in res.items() if v}
    memo[key] = res
    return res

def asm(F, lam, nu):
    """One entry of the table; the one-block entry is computed on its own."""
    lam, nu = norm(lam), norm(nu)
    if nu == (1,) and lam:
        return asm_table(F, lam, False).get(nu, 0) + fix_count(F.G, lam)
    return asm_table(F, lam, False).get(nu, 0)

def block_types(F, lam):
    """Cycle types nu of block permutations with fix F[nu] > 0 and an assembly."""
    nus = set(asm_table(F, lam, False))
    if lam and fix_count(F.F, (1,)): nus.add((1,))
    if not lam: nus = {()}
    return sorted(nu for nu in nus if fix_count(F.F, nu))

# ------------------------------------------------------------------ unranking
def fix_unrank(F, U, sig, r):
    U = tuple(U)
    lam = ctype(U, sig)
    c = fix_count(F, lam)
    if not 0 <= r < c: raise IndexError((r, c))
    return _fu(F, U, sig, r)

def _fu(F, U, sig, r):
    n = len(U)
    if isinstance(F, (T.One, T.Xs, T.Ek)): return F.unrank(U, 0)
    if isinstance(F, T.Ls): return F.unrank(U, r)              # sig = id here
    if isinstance(F, T.Cs): return _unrank_C(U, sig, r)
    if isinstance(F, T.Ss): return _unrank_S(U, sig, r)
    if isinstance(F, T.Sum):
        f = fix_count(F.F, ctype(U, sig))
        return ("+", 0, _fu(F.F, U, sig, r)) if r < f else ("+", 1, _fu(F.G, U, sig, r - f))
    if isinstance(F, T.Cart):
        g = fix_count(F.G, ctype(U, sig))
        q, i = divmod(r, g)
        return ("x", _fu(F.F, U, sig, q), _fu(F.G, U, sig, i))
    if isinstance(F, T.Point):
        fixed = [x for x in U if sig[x] == x]
        q, i = divmod(r, len(fixed))
        return ("p", _fu(F.F, U, sig, q), fixed[i])
    if isinstance(F, T.Der):
        s2 = dict(sig); s2[F.star] = F.star
        return ("d", _fu(F.F, U + (F.star,), s2, r))
    if isinstance(F, T.Rec): return _fu(F.body, U, sig, r)
    if isinstance(F, T.Prod): return _unrank_prod(F, U, sig, r)
    if isinstance(F, T.Comp): return _unrank_comp(F, U, sig, r)
    raise TypeError(F)

def _unrank_C(U, sig, r):
    cyc = cycles_of(U, sig)
    d, k = len(cyc[0]), len(cyc)
    us = [1] if "C-one-unit" in MUT else units(d)
    per = factorial(k - 1) * d ** (k - 1)
    ui, r = divmod(r, per)
    u = us[ui]
    pr, r = divmod(r, d ** (k - 1))
    offs = []
    for _ in range(k - 1):
        r, o = divmod(r, d); offs.append(o)
    p = [1 + i for i in perm_unrank(k - 1, pr)]
    tau = lambda x, e: _pw(sig, x, (u * e) % d if d > 1 else 0)
    ys = [cyc[0][0]] + [tau(cyc[p[j]][0], offs[j]) for j in range(k - 1)]
    seq, x = [], ys[0]
    gam = {}
    for i in range(d):
        for j in range(k):
            a = tau(ys[j], i)
            b = tau(ys[j + 1], i) if j + 1 < k else tau(ys[0], i + 1)
            gam[a] = b
    for _ in range(len(U)):
        seq.append(x); x = gam[x]
    return ("C", cyc_norm(tuple(seq)))

def _pw(sig, x, e):
    for _ in range(e): x = sig[x]
    return x

def _unrank_S(U, sig, r):
    cyc = cycles_of(U, sig)
    by = {}
    for c in cyc: by.setdefault(len(c), []).append(c)
    pi = {}
    for l in sorted(by):
        cs = by[l]; m = len(cs)
        r, pr = divmod(r, factorial(m))
        perm = perm_unrank(m, pr)
        for i in range(m):
            r, o = divmod(r, l)
            src, dst = cs[i], cs[perm[i]]
            for t in range(l):
                pi[src[t]] = dst[(t + o) % l]
    return ("S", tuple(sorted(pi.items(), key=lambda ab: lk(ab[0]))))

def _restrict(sig, W):
    return {x: sig[x] for x in W}

def _unrank_prod(F, U, sig, r):
    cyc = cycles_of(U, sig)
    lam = ctype(U, sig)
    by = {}
    for c in cyc: by.setdefault(len(c), []).append(c)
    for mu, rest, w in _splits(lam):
        f = fix_count(F.F, mu)
        if not f: continue
        g = fix_count(F.G, rest)
        blk = w * f * g
        if r < blk:
            ci, rr = divmod(r, f * g)
            rf, rg = divmod(rr, g)
            chosen = []
            km = Counter(mu)
            for l in sorted(by):
                cs = by[l]
                ci, j = divmod(ci, comb(len(cs), km[l]))
                for i in comb_unrank(len(cs), km[l], j): chosen += cs[i]
            ch = set(chosen)
            U1 = tuple(x for x in U if x in ch)
            U2 = tuple(x for x in U if x not in ch)
            return (".", _fu(F.F, U1, _restrict(sig, U1), rf), _fu(F.G, U2, _restrict(sig, U2), rg))
        r -= blk
    raise IndexError

def _unrank_asm(F, U, sig, nu, r):
    """The r-th sig-fixed assembly on U whose block permutation has type nu:
    a list of orbits, each a list [gamma_B, sig.gamma_B, ...] of G-structures."""
    if not U:
        assert not nu and r == 0
        return []
    cyc = cycles_of(U, sig)
    lam = ctype(U, sig)
    c0 = cyc[0]
    L0 = len(c0)
    for ell, sel, w, rho, lam2 in _anchor_terms(lam, L0, nu):
        nu2 = list(nu); nu2.remove(ell); nu2 = norm(nu2)
        a = asm(F, lam2, nu2)
        if not a: continue
        g = fix_count(F.G, rho)
        blk = w * g * a
        if not blk: continue
        if r >= blk:
            r -= blk; continue
        rsel, rr = divmod(r, g * a)
        rg, ra = divmod(rr, a)
        # which further cycles join, then their residues mod ell
        others = {}
        for c in cyc[1:]: others.setdefault(len(c), []).append(c)
        joined = []
        for m, k in sel:
            rsel, j = divmod(rsel, comb(len(others.get(m, [])), k))
            joined += [others[m][i] for i in comb_unrank(len(others.get(m, [])), k, j)]
        B = set(c0[::ell])
        for c in joined:
            e = 0
            if "comp-no-residues" not in MUT:
                rsel, e = divmod(rsel, ell)
            B |= set(c[e::ell])
        Bt = tuple(x for x in U if x in B)
        W = set(c0).union(*[set(c) for c in joined])
        sl = power(sig, ell, Bt)
        gB = _fu(F.G, Bt, sl, rg)
        orbit, gcur = [gB], gB
        for _ in range(ell - 1):
            gcur = F.G.transport(gcur, sig); orbit.append(gcur)
        R = tuple(x for x in U if x not in W)
        return [orbit] + _unrank_asm(F, R, _restrict(sig, R), nu2, ra)
    raise IndexError

def _unrank_comp(F, U, sig, r):
    lam = ctype(U, sig)
    for nu in block_types(F, lam):
        f = fix_count(F.F, nu)
        a = asm(F, lam, nu)
        blk = f * a
        if r < blk:
            ra, rf = divmod(r, f)
            orbits = _unrank_asm(F, U, sig, nu, ra)
            gs = [g for o in orbits for g in o]
            pos = {x: i for i, x in enumerate(U)}
            first = {g: min(pos[x] for x in F.G.support(g)) for g in gs}
            gs.sort(key=lambda g: first[g])
            bar = {}
            for o in orbits:
                for i, g in enumerate(o): bar[g] = o[(i + 1) % len(o)]
            return ("o", _fu(F.F, tuple(gs), bar, rf))
        r -= blk
    raise IndexError

# ------------------------------------------------------------------ uniform types
def std_perm(lam):
    """The permutation of [n] of cycle type lam on consecutive intervals."""
    sig, off = {}, 0
    for l in sorted(lam, reverse=True):
        for i in range(l): sig[off + i] = off + (i + 1) % l
        off += l
    return sig

def type_weights(F, n):
    """[(lam, n!/z_lam, fix F[lam])] for the partitions with fix F[lam] > 0."""
    out = []
    for lam in partitions(n):
        f = fix_count(F, lam)
        if f: out.append((norm(lam), factorial(n) // zee(lam), f))
    return out

def type_total(F, n):
    """n! times the number of isomorphism types of order n (Burnside)."""
    return sum(c * f for _, c, f in type_weights(F, n))

def type_unrank(F, n, R, weights=None):
    if weights is None: weights = type_weights(F, n)
    for lam, c, f in weights:
        w = f if "sampler-no-zee" in MUT else c * f
        if R < w:
            return fix_unrank(F, tuple(range(n)), std_perm(lam), R % f)
        R -= w
    raise IndexError

def random_type(F, n, rng, weights=None):
    if weights is None: weights = type_weights(F, n)
    tot = sum((f if "sampler-no-zee" in MUT else c * f) for _, c, f in weights)
    return type_unrank(F, n, rng.randrange(tot), weights)
