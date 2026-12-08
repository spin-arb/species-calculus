"""Witness for the weighted k-sort plethysm (bll-2013 p. 90 (3.14 b'), Prop. 3.11 e').

Written without reading earlier witnesses. Everything is brute force on small k-sets:
  LHS  Z_{F(G_1..G_m)} from fixed points of the substitution species built from its definition;
  RHS  Z_F with y_{j,l} := (Z_{G_j^+})_l, each factor computed from brute-force fixed points
       of G_j with weights raised to the l-th power as ring elements and x_{i,r} -> x_{i,lr}.
Also: the cycle lemma (egf of l-cyclic G-structures = (1/l)(Z_{G^+})_l), the type and
generating series corollaries (a), (b), the boundary G(0) != 0, and negative controls.
Run: python3 witness.py   (exit status 0 iff every check passes and every control fails)
"""
import itertools, sys
from fractions import Fraction as Q
from math import factorial

# ---------- polynomials: dict  monomial(tuple of (var, exp) sorted) -> Fraction ----------
def P(d=None): return dict(d or {})
def const(c): return {(): Q(c)} if c else {}
def var(v, e=1): return {((v, e),): Q(1)}
def padd(a, b):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + c
        if r[m] == 0: del r[m]
    return r
def mmul(m1, m2):
    d = dict(m1)
    for v, e in m2: d[v] = d.get(v, 0) + e
    return tuple(sorted(d.items()))
def xdeg(m): return sum(v[2] * e for v, e in m if v[0] == 'x')
def pmul(a, b, N=None):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = mmul(m1, m2)
            if N is not None and xdeg(m) > N: continue
            r[m] = r.get(m, 0) + c1 * c2
            if r[m] == 0: del r[m]
    return r
def ppow(a, e, N=None):
    r = const(1)
    for _ in range(e): r = pmul(r, a, N)
    return r
def pscale(a, c): return {m: v * c for m, v in a.items()} if c else {}
def trunc(a, N): return {m: c for m, c in a.items() if xdeg(m) <= N}

W = lambda name: var(('w', name))          # weight variable
ONE = const(1)

# ---------- elements, keys, permutations ----------
def key(e):
    if isinstance(e, frozenset): return ('F', tuple(sorted(key(x) for x in e)))
    return ('A', e)

def canon(n):   # canonical k-set of size vector n: groups of base elements (sort, label)
    return tuple(tuple((i, j) for j in range(ni)) for i, ni in enumerate(n))

def perms(groups):
    """all sort-preserving bijections of a grouped set, as dicts"""
    per = [list(itertools.permutations(g)) for g in groups]
    for choice in itertools.product(*per):
        d = {}
        for g, img in zip(groups, choice): d.update(zip(g, img))
        yield d

def cycle_type(sigma, groups):
    """monomial x_{i,r}^{c} over sorts i (positions of groups)"""
    m = {}
    for i, g in enumerate(groups):
        seen = set()
        for e in g:
            if e in seen: continue
            r, f = 0, e
            while True:
                seen.add(f); r += 1; f = sigma[f]
                if f == e: break
            m[('x', i, r)] = m.get(('x', i, r), 0) + 1
    return tuple(sorted(m.items()))

def vecs(k, N, minimum=0):
    for n in itertools.product(range(N + 1), repeat=k):
        if minimum <= sum(n) <= N: yield n

# ---------- species: structs(groups) -> list of (struct, weight); transport(s, map) ----------
class Sing:   # X_i with weight w
    def __init__(s, i, w=ONE): s.i, s.w = i, w
    def structs(s, g):
        if sum(map(len, g)) == 1 and len(g[s.i]) == 1: return [(g[s.i][0], s.w)]
        return []
    def tr(s, x, mp): return mp[x]

class Sum:
    def __init__(s, *Fs): s.Fs = Fs
    def structs(s, g): return [((t, x), w) for t, F in enumerate(s.Fs) for x, w in F.structs(g)]
    def tr(s, x, mp): return (x[0], s.Fs[x[0]].tr(x[1], mp))

def splits(g):
    per = []
    for grp in g:
        opts = []
        for mask in itertools.product((0, 1), repeat=len(grp)):
            opts.append((tuple(e for e, b in zip(grp, mask) if not b), tuple(e for e, b in zip(grp, mask) if b)))
        per.append(opts)
    for ch in itertools.product(*per):
        yield tuple(c[0] for c in ch), tuple(c[1] for c in ch)

class Prod:
    def __init__(s, F, G): s.F, s.G = F, G
    def structs(s, g):
        out = []
        for a, b in splits(g):
            for x, w in s.F.structs(a):
                for y, v in s.G.structs(b): out.append(((x, y), pmul(w, v)))
        return out
    def tr(s, x, mp): return (s.F.tr(x[0], mp), s.G.tr(x[1], mp))

class Cyc:    # cyclic orders on all points (any sorts); weight wf(groups)
    def __init__(s, wf, nonempty=True): s.wf, s.ne = wf, nonempty
    def structs(s, g):
        pts = sorted((e for grp in g for e in grp), key=key)
        if not pts: return [] if s.ne else [((), s.wf(g))]
        first, rest = pts[0], pts[1:]
        return [((first,) + p, s.wf(g)) for p in itertools.permutations(rest)]
    def tr(s, x, mp):
        y = [mp[e] for e in x]
        if not y: return ()
        i = min(range(len(y)), key=lambda j: key(y[j]))
        return tuple(y[i:] + y[:i])

class Lin:    # linear orders on all points; weight wf(order)
    def __init__(s, wf): s.wf = wf
    def structs(s, g):
        pts = [e for grp in g for e in grp]
        return [(p, s.wf(p)) for p in itertools.permutations(pts)]
    def tr(s, x, mp): return tuple(mp[e] for e in x)

class Set:    # one structure per k-set, weight wf(sizes); nonempty optional
    def __init__(s, wf, nonempty=False): s.wf, s.ne = wf, nonempty
    def structs(s, g):
        if s.ne and not any(g): return []
        return [('e', s.wf(tuple(map(len, g))))]
    def tr(s, x, mp): return x

class Graph:  # simple graphs on all points, weight t^{edges}
    def __init__(s, t, nonempty=True): s.t, s.ne = t, nonempty
    def structs(s, g):
        pts = sorted((e for grp in g for e in grp), key=key)
        if s.ne and not pts: return []
        pairs = list(itertools.combinations(pts, 2))
        out = []
        for mask in itertools.product((0, 1), repeat=len(pairs)):
            E = frozenset(frozenset(p) for p, b in zip(pairs, mask) if b)
            out.append((E, ppow(s.t, len(E))))
        return out
    def tr(s, x, mp): return frozenset(frozenset(mp[e] for e in ed) for ed in x)

class Func:   # functions sort a -> sort b, weight s^{|image|}
    def __init__(s, a, b, w): s.a, s.b, s.w = a, b, w
    def structs(s, g):
        if any(len(grp) for i, grp in enumerate(g) if i not in (s.a, s.b)): return []
        A, B = g[s.a], g[s.b]
        out = []
        for img in itertools.product(B, repeat=len(A)):
            out.append((frozenset(zip(A, img)), ppow(s.w, len(set(img)))))
        return out
    def tr(s, x, mp): return frozenset((mp[p], mp[q]) for p, q in x)

class Plus:   # G^+ : drop structures on the empty k-set
    def __init__(s, G): s.G = G
    def structs(s, g): return [] if not any(g) else s.G.structs(g)
    def tr(s, x, mp): return s.G.tr(x, mp)

# ---------- substitution species from the definition (§1.3 of weighted-multisort-operations) ----------
def set_partitions(pts):
    if not pts: yield []; return
    first, rest = pts[0], pts[1:]
    for p in set_partitions(rest):
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

class Subst:
    def __init__(s, F, Gs, k): s.F, s.Gs, s.k = F, Gs, k
    def structs(s, g):
        pts = [e for grp in g for e in grp]
        sort = {e: i for i, grp in enumerate(g) for e in grp}
        out = []
        for part in set_partitions(pts):
            classes = [frozenset(c) for c in part]
            for col in itertools.product(range(len(s.Gs)), repeat=len(classes)):
                per = []
                for C, j in zip(classes, col):
                    cg = tuple(tuple(sorted((e for e in C if sort[e] == i), key=key)) for i in range(s.k))
                    per.append([(C, j, x, w) for x, w in s.Gs[j].structs(cg)])
                outer = tuple(tuple(sorted((C for C, j in zip(classes, col) if j == jj), key=key)) for jj in range(len(s.Gs)))
                fs = s.F.structs(outer)
                if not fs: continue
                for gam in itertools.product(*per):
                    wg = ONE
                    for _, _, _, w in gam: wg = pmul(wg, w)
                    gd = frozenset((C, j, x) for C, j, x, _ in gam)
                    for f, wf in fs: out.append(((gd, f), pmul(wg, wf)))
        return out
    def tr(s, x, mp):
        gd, f = x
        cm, ngd = {}, set()
        for C, j, y in gd:
            D = frozenset(mp[e] for e in C); cm[C] = D
            ngd.add((D, j, s.Gs[j].tr(y, mp)))
        return (frozenset(ngd), s.F.tr(f, cm))

# ---------- cycle index, brute force ----------
def Z(F, k, N, power=1, scale=1, varname='x'):
    """sum_n 1/n! sum_sigma |Fix F[sigma]|_{w^power} x^{type sigma}, x_{i,r} -> var_{i, scale*r}"""
    out = {}
    for n in vecs(k, N):
        g = canon(n)
        ss = F.structs(g)
        nf = 1
        for ni in n: nf *= factorial(ni)
        for sig in perms(g):
            ct = cycle_type(sig, g)
            mono = tuple(sorted(((varname, i, scale * r), e) for (_, i, r), e in ct))
            if scale * sum(r * e for (_, i, r), e in ct) > N and varname == 'x': continue
            for x, w in ss:
                if F.tr(x, sig) == x:
                    out = padd(out, pscale(pmul({mono: Q(1)}, ppow(w, power)), Q(1, nf)))
    return out

def plethysm(ZF, subs, N):
    """ZF in variables ('y', j, l); subs[(j,l)] a polynomial in x; truncate at x-degree N"""
    out = {}
    for m, c in ZF.items():
        term = const(c)
        for v, e in m:
            if v[0] == 'y': term = pmul(term, ppow(subs[(v[1], v[2])], e, N), N)
            else: term = pmul(term, {((v, e),): Q(1)}, N)
            if not term: break
        out = padd(out, term)
    return trunc(out, N)

def inner_series(G, k, N, l, raise_weights=True, remark310=False):
    """(Z_G)_l = Z_{G_{u^l}}(x_{.,l}, x_{.,2l}, ...)  [remark310: substitute weight variables w->w^l instead]"""
    if remark310:
        z = Z(G, k, N, power=1, scale=l)
        out = {}
        for m, c in z.items():
            mm = tuple(sorted(((v, e * l) if v[0] == 'w' else (v, e)) for v, e in m))
            out = padd(out, {mm: c})
        return trunc(out, N)
    return trunc(Z(G, k, N, power=l if raise_weights else 1, scale=l), N)

def rhs(F, Gs, k, N, **kw):
    m = len(Gs)
    ZF = Z(F, m, N, varname='y')
    subs = {}
    for j, G in enumerate(Gs):
        for l in range(1, N + 1):
            subs[(j, l)] = inner_series(Plus(G), k, N, l, **kw)
    return plethysm(ZF, subs, N)

# ---------- checks ----------
FAIL = []; COUNT = [0]
def check(name, ok):
    COUNT[0] += 1
    if not ok: FAIL.append(name); print('FAIL', name)

def coeffs(p): return len(p)

t, s, a, b, c = W('t'), W('s'), W('a'), W('b'), W('c')
onept = padd(ONE, t)                    # 1 + t : not a monomial
two_s = pscale(s, 2)                     # 2s    : monomial with coefficient 2

# inner species, 2 sorts (sort 0 = X, sort 1 = Y); all have G(0) = 0
G_A = Sum(Sing(0, onept), Prod(Sing(0), Sing(1, two_s)))           # X_{1+t} + X.Y_{2s}
G_B = Sum(Sing(1, c), Cyc(lambda g: pmul(a, ONE)))                   # Y_c + C(X+Y)_a
G_C = Graph(t)                                                       # nonempty graphs, weight t^edges
G_D = Func(0, 1, s)                                                  # functions X -> Y, nonempty... (empty domain allowed)
G_D = Plus(G_D)

# outer species
F1_list = {
    'C_t (1 sort)': (Cyc(lambda g: t), 1),
    'L weighted s^len (1 sort)': (Lin(lambda p: ppow(s, len(p))), 1),
    'E_{1+t} (1 sort)': (Set(lambda n: ppow(onept, sum(n))), 1),
    'graphs_t (1 sort)': (Graph(t, nonempty=False), 1),
}
F2_list = {
    'Z1.Z2 weighted b': (Prod(Sing(0), Sing(1, b)), 2),
    'C(Z1+Z2)_a': (Cyc(lambda g: a), 2),
    'functions Z1->Z2, s^image': (Func(0, 1, s), 2),
    'E(Z1+Z2)_{(1+t)^|Z2|}': (Set(lambda n: ppow(onept, n[1])), 2),
    'graphs_t on Z1+Z2 x X_b?': (Graph(t, nonempty=False), 2),
}

def plethysm_check(label, F, m, Gs, k, N, controls=False):
    lhs = Z(Subst(F, Gs, k), k, N)
    r = rhs(F, Gs, k, N)
    check(f'plethysm {label} N={N}', lhs == r)
    out = [lhs]
    if controls:
        out.append(rhs(F, Gs, k, N, raise_weights=False))
        out.append(rhs(F, Gs, k, N, remark310=True))
    return out, len(lhs)

def main():
    N2 = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    ncoef = 0
    # §1 one outer sort, two inner sorts
    for name, (F, m) in F1_list.items():
        for gname, G in [('X_{1+t}+X.Y_{2s}', G_A), ('Y_c+C(X+Y)_a', G_B), ('graphs_t', G_C)]:
            (lhs, *_), n = plethysm_check(f'{name} o {gname}', F, m, [G], 2, N2 if gname != 'graphs_t' else 3)
            ncoef += n
    # §2 two outer sorts
    for name, (F, m) in F2_list.items():
        for (g1, G1), (g2, G2) in [(('X_{1+t}+X.Y_{2s}', G_A), ('Y_c+C(X+Y)_a', G_B)),
                                   (('Y_c+C(X+Y)_a', G_B), ('functions X->Y', G_D))]:
            (_,), n = plethysm_check(f'{name} o ({g1}, {g2})', F, m, [G1, G2], 2, N2 if 'graphs' not in name else 3)
            ncoef += n
    # §3 three inner sorts (k = 3), outer m = 2 and m = 3
    G3a = Sum(Sing(0, onept), Prod(Sing(1), Sing(2, two_s)))
    G3b = Cyc(lambda g: ppow(a, len(g[2])))
    for name, (F, m) in [('C(Z1+Z2)_a', F2_list['C(Z1+Z2)_a']), ('functions Z1->Z2', F2_list['functions Z1->Z2, s^image'])]:
        (_,), n = plethysm_check(f'k=3 {name}', F, m, [G3a, G3b], 3, 3); ncoef += n
    F3 = Prod(Sing(0), Cyc(lambda g: ppow(t, len(g[2])), nonempty=False))
    (_,), n = plethysm_check('k=3, m=3 Z1.C(Z2+Z3)_{t^|Z3|}', F3, 3, [G3a, G3b, Sing(2, b)], 3, 3); ncoef += n

    # §4 negative controls: weights not raised, and Remark 3.10's variable substitution
    for name, (F, m) in [('C_t', F1_list['C_t (1 sort)']), ('E_{1+t}', F1_list['E_{1+t} (1 sort)'])]:
        (lhs, noraise, rem), _ = plethysm_check(f'control base {name}', F, m, [G_A], 2, N2, controls=True)
        check(f'control: unraised weights must fail ({name})', noraise != lhs)
        check(f'control: Remark 3.10 substitution must fail for 1+t, 2s ({name})', rem != lhs)
    # Remark 3.10 agrees when inner weights are monomials with coefficient 1
    G_mono = Sum(Sing(0, t), Prod(Sing(0), Sing(1, s)))
    F = F1_list['C_t (1 sort)'][0]
    lhs = Z(Subst(F, [G_mono], 2), 2, N2)
    check('Remark 3.10 agrees for coefficient-1 monomial weights', rhs(F, [G_mono], 2, N2, remark310=True) == lhs)
    # control: weights raised but cycle lengths not multiplied (x_{i,r} kept instead of x_{i,lr})
    wrong = plethysm(Z(F, 1, N2, varname='y'), {(0, l): trunc(Z(Plus(G_A), 2, N2, power=l, scale=1), N2) for l in range(1, N2 + 1)}, N2)
    check('control: x_{i,r} not rescaled to x_{i,lr} must fail', wrong != Z(Subst(F, [G_A], 2), 2, N2))

    # §5 boundary G(0) != 0: classes are non-empty, so F(G) = F(G^+) and the formula holds with G^+
    G0 = Sum(Set(lambda n: ppow(c, 1), nonempty=False), Sing(0, onept))   # 1_c + X_{1+t}: G(0) = c
    G0 = Sum(Set(lambda n: c if sum(n) == 0 else {}, nonempty=False), Sing(0, onept))
    for name, (F, m) in [('C_t', F1_list['C_t (1 sort)']), ('E_{1+t}', F1_list['E_{1+t} (1 sort)'])]:
        lhs = Z(Subst(F, [G0], 2), 2, N2)
        check(f'boundary G(0)=c: Z_F(G) = Z_F((Z_G+)_l) ({name})', lhs == rhs(F, [G0], 2, N2))
        check(f'boundary G(0)=c: equals Z_F(G^+) ({name})', lhs == Z(Subst(F, [Plus(G0)], 2), 2, N2))

    # §6 cycle lemma: egf of l-cyclic G-structures equals (1/l)(Z_{G^+})_l
    for gname, G in [('X_{1+t}+X.Y_{2s}', G_A), ('Y_c+C(X+Y)_a', G_B)]:
        for l in (1, 2, 3, 4):
            lhs = cyclic_egf(G, 2, N2, l)
            r = pscale(inner_series(Plus(G), 2, N2, l), Q(1, l))
            check(f'cycle lemma {gname} l={l}', lhs == r)

    # §7 corollaries: type series (b) by orbit counting; generating series (a)
    for name, (F, m) in [('C_t', F1_list['C_t (1 sort)']), ('L_s', F1_list['L weighted s^len (1 sort)'])]:
        S = Subst(F, [G_A], 2)
        lhs_t = type_series(S, 2, N2)
        r = rhs(F, [G_A], 2, N2)
        check(f'type series (b) {name}', lhs_t == specialise_types(r))
        lhs_g = gen_series(S, 2, N2)
        check(f'generating series (a) {name}', lhs_g == specialise_gen(r))
    print(f'checks {COUNT[0]}, cycle-index coefficients compared {ncoef}, failures {len(FAIL)}')
    return 1 if FAIL else 0

def cyclic_egf(G, k, N, l):
    """direct enumeration of (sigma, kappa, gamma): kappa a sigma-stable partition into l classes
    permuted as one l-cycle, gamma compatible; weight prod u * x^{type sigma}; sum / n!"""
    out = {}
    for n in vecs(k, N, 1):
        g = canon(n); pts = [e for grp in g for e in grp]
        sort = {e: i for i, grp in enumerate(g) for e in grp}
        nf = 1
        for ni in n: nf *= factorial(ni)
        parts = [p for p in set_partitions(pts) if len(p) == l]
        for sig in perms(g):
            ct = cycle_type(sig, g)
            for p in parts:
                cls = [frozenset(C) for C in p]
                img = [frozenset(sig[e] for e in C) for C in cls]
                if set(img) != set(cls): continue
                # one cycle of length l on classes
                C0 = cls[0]; orb = [C0]; D = frozenset(sig[e] for e in C0)
                while D != C0: orb.append(D); D = frozenset(sig[e] for e in D)
                if len(orb) != l: continue
                per = []
                for C in cls:
                    cg = tuple(tuple(sorted((e for e in C if sort[e] == i), key=key)) for i in range(k))
                    per.append([(C, x, w) for x, w in G.structs(cg)])
                for gam in itertools.product(*per):
                    gd = {C: x for C, x, _ in gam}
                    if all(G.tr(gd[C], sig) == gd[frozenset(sig[e] for e in C)] for C in cls):
                        wt = ONE
                        for _, _, w in gam: wt = pmul(wt, w)
                        out = padd(out, pscale(pmul({ct: Q(1)}, wt), Q(1, nf)))
    return out

def type_series(F, k, N):
    """sum over n of total weight of orbits of F[n] under S_n, in X_i^{n_i}"""
    out = {}
    for n in vecs(k, N):
        g = canon(n); ss = F.structs(g); ps = list(perms(g))
        seen = set()
        mono = tuple(sorted((('X', i), ni) for i, ni in enumerate(n) if ni))
        for x, w in ss:
            if x in seen: continue
            orb = {F.tr(x, p) for p in ps}; seen |= orb
            out = padd(out, pmul({mono: Q(1)}, w))
    return out

def specialise_types(p):
    out = {}
    for m, c in p.items():
        d = {}
        for v, e in m:
            if v[0] == 'x': d[('X', v[1])] = d.get(('X', v[1]), 0) + v[2] * e
            else: d[v] = d.get(v, 0) + e
        out = padd(out, {tuple(sorted(d.items())): c})
    return out

def gen_series(F, k, N):
    out = {}
    for n in vecs(k, N):
        g = canon(n); nf = 1
        for ni in n: nf *= factorial(ni)
        mono = tuple(sorted((('X', i), ni) for i, ni in enumerate(n) if ni))
        for x, w in F.structs(g): out = padd(out, pscale(pmul({mono: Q(1)}, w), Q(1, nf)))
    return out

def specialise_gen(p):
    out = {}
    for m, c in p.items():
        if any(v[0] == 'x' and v[2] != 1 for v, e in m): continue
        mm = tuple(sorted(((('X', v[1]) if v[0] == 'x' else v), e) for v, e in m))
        out = padd(out, {mm: c})
    return out

if __name__ == '__main__':
    sys.exit(main())
