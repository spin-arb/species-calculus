#!/usr/bin/env python3
"""Mark calculus witness (species-foundations--mark-calculus).

Species are realised on arbitrary finite label sets by explicit structure lists and transport.
Operations follow their definitions in bll-2013 (sum, product, substitution, derivative, pointing,
Cartesian product, functorial composition). For subgroups K of S_n the mark phi_K = number of
structures fixed by K is computed (left) by brute force on the composite and (right) by the
mark formula of library/laws/mark-calculus.md, using brute-force marks of the operands at the
derived groups. Sections: 1 formulas, 2 derived groups are sections, 3 subgroup classes and
kernel dimensions per class of groups, 4 separating pairs, 5 compatibility corroboration,
6 weighted substitution, 7 the degree-4 pair of series-invariant-hierarchy and two controls.
Run: python3 -I witness.py   (no arguments; prints a transcript and the check count)."""
import itertools, sys
from fractions import Fraction
from math import factorial

CHECKS = [0]; FAILS = []
def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(msg); print('FAIL', msg)

STAR = ('*star*',)

# ---------------------------------------------------------------- species realisations
class Sp:
    def __init__(self, name, structs, tr, weight=None):
        self.name, self.structs, self.tr = name, structs, tr
        self.weight = weight or (lambda s: {0: 1})
    def __repr__(self): return self.name

def subsets(V):
    V = list(V)
    for r in range(len(V) + 1):
        for c in itertools.combinations(V, r): yield frozenset(c)

def set_partitions(V):
    V = list(V)
    if not V: yield []; return
    first, rest = V[0], V[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]

ZERO = Sp('0', lambda V: [], lambda s, m: s)
ONE = Sp('1', lambda V: [()] if len(V) == 0 else [], lambda s, m: s)
X = Sp('X', lambda V: [V[0]] if len(V) == 1 else [], lambda s, m: m[s])
E = Sp('E', lambda V: [()], lambda s, m: s)
def Ek(k): return Sp(f'E{k}', lambda V: [()] if len(V) == k else [], lambda s, m: s)
Eplus = Sp('E+', lambda V: [()] if len(V) >= 1 else [], lambda s, m: s)
Epoint = Sp('E*', lambda V: list(V), lambda s, m: m[s])
L = Sp('L', lambda V: list(itertools.permutations(V)), lambda s, m: tuple(m[a] for a in s))
Lplus = Sp('L+', lambda V: list(itertools.permutations(V)) if V else [], lambda s, m: tuple(m[a] for a in s))
def _cycles(V):
    V = list(V)
    if not V: return []
    out = []
    for p in itertools.permutations(V[1:]):
        seq = (V[0],) + p
        out.append(frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
    return out
C = Sp('C', _cycles, lambda s, m: frozenset((m[a], m[b]) for a, b in s))
def _perms(V):
    V = list(V)
    return [frozenset(zip(V, p)) for p in itertools.permutations(V)]
S = Sp('S', _perms, lambda s, m: frozenset((m[a], m[b]) for a, b in s))
P = Sp('P', lambda V: list(subsets(V)), lambda s, m: frozenset(m[a] for a in s))
def _graphs(V):
    edges = [frozenset(e) for e in itertools.combinations(list(V), 2)]
    return [frozenset(c) for r in range(len(edges) + 1) for c in itertools.combinations(edges, r)]
G = Sp('G', _graphs, lambda s, m: frozenset(frozenset(m[a] for a in e) for e in s))

def molecular(n, H, name):
    """X^n/H for H a list of permutation tuples of range(n): structures are cosets fH of bijections f:[n]->V."""
    def structs(V):
        if len(V) != n: return []
        seen, out = set(), []
        for f in itertools.permutations(V):
            c = frozenset(tuple(f[h[i]] for i in range(n)) for h in H)
            if c not in seen: seen.add(c); out.append(c)
        return out
    return Sp(name, structs, lambda s, m: frozenset(tuple(m[a] for a in f) for f in s))

def Sum(F, H):
    return Sp(f'({F}+{H})', lambda V: [(0, s) for s in F.structs(V)] + [(1, t) for t in H.structs(V)],
              lambda s, m: (s[0], (F if s[0] == 0 else H).tr(s[1], m)))
def Prod(F, H):
    def structs(V):
        out = []
        for U1 in subsets(V):
            U2 = tuple(v for v in V if v not in U1)
            for f in F.structs(tuple(v for v in V if v in U1)):
                for g in H.structs(U2): out.append((U1, f, g))
        return out
    return Sp(f'({F}.{H})', structs, lambda s, m: (frozenset(m[a] for a in s[0]), F.tr(s[1], m), H.tr(s[2], m)),
              weight=lambda s: pmul(F.weight(s[1]), H.weight(s[2])))
def Cart(F, H):
    return Sp(f'({F}x{H})', lambda V: [(f, g) for f in F.structs(V) for g in H.structs(V)],
              lambda s, m: (F.tr(s[0], m), H.tr(s[1], m)))
def Deriv(F):
    return Sp(f"{F}'", lambda V: F.structs(tuple(V) + (STAR,)), lambda s, m: F.tr(s, {**m, STAR: STAR}))
def Point(F):
    return Sp(f'{F}*', lambda V: [(s, u) for s in F.structs(V) for u in V], lambda s, m: (F.tr(s[0], m), m[s[1]]))
def Subst(F, H):
    def structs(V):
        out = []
        for pi in set_partitions(V):
            blocks = tuple(pi)
            fams = [[(B, g) for g in H.structs(tuple(v for v in V if v in B))] for B in blocks]
            for f in F.structs(blocks):
                for fam in itertools.product(*fams): out.append((frozenset(blocks), f, frozenset(fam)))
        return out
    def tr(s, m):
        bm = {B: frozenset(m[a] for a in B) for B in s[0]}
        return (frozenset(bm.values()), F.tr(s[1], bm), frozenset((bm[B], H.tr(g, m)) for B, g in s[2]))
    def weight(s):
        w = F.weight(s[1])
        for B, g in s[2]: w = pmul(w, H.weight(g))
        return w
    return Sp(f'{F}({H})', structs, tr, weight)
def Box(F, H):
    def structs(V): return F.structs(tuple(H.structs(V)))
    return Sp(f'{F}[]{H}', structs, lambda s, m: F.tr(s, _Lazy(H, m)))
class _Lazy:
    """the bijection G[sigma] of G-structures, applied on demand."""
    def __init__(self, H, m): self.H, self.m = H, m
    def __getitem__(self, g): return self.H.tr(g, self.m)

# ---------------------------------------------------------------- weights (polynomials in t: dict exp -> coeff)
def pmul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items(): out[i + j] = out.get(i + j, 0) + x * y
    return {k: v for k, v in out.items() if v}
def padd(a, b):
    out = dict(a)
    for k, v in b.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}
def ppsi(a, k): return {e * k: c for e, c in a.items()}

# ---------------------------------------------------------------- marks
def fixed(F, V, gens):
    """structures of F on V fixed by every generator (dicts on V)."""
    return [s for s in F.structs(tuple(V)) if all(F.tr(s, g) == s for g in gens)]
def mark(F, V, gens): return len(fixed(F, V, gens))
def wmark(F, V, gens):
    w = {}
    for s in fixed(F, V, gens): w = padd(w, F.weight(s))
    return w

def closure(gens, V):
    """all elements (as dicts) of the group generated by gens acting on V."""
    idt = tuple(V); idx = {v: i for i, v in enumerate(V)}
    gt = [tuple(g[v] for v in V) for g in gens]
    elems = {idt}; frontier = [idt]
    while frontier:
        new = []
        for e in frontier:
            for g in gt:
                h = tuple(g[idx[x]] for x in e)  # g after e
                if h not in elems: elems.add(h); new.append(h)
        frontier = new
    return [dict(zip(V, e)) for e in elems]

def restrict(g, U): return {u: g[u] for u in U}

# ---- mark formulas (right-hand sides)
def f_sum(F, H, V, K): return mark(F, V, K) + mark(H, V, K)
def f_cart(F, H, V, K): return mark(F, V, K) * mark(H, V, K)
def f_deriv(F, V, K): return mark(F, tuple(V) + (STAR,), [{**g, STAR: STAR} for g in K])
def f_point(F, V, K): return mark(F, V, K) * sum(1 for v in V if all(g[v] == v for g in K))
def f_prod(F, H, V, K):
    tot = 0
    for U1 in subsets(V):
        if all(frozenset(g[u] for u in U1) == U1 for g in K):
            U1t = tuple(v for v in V if v in U1); U2t = tuple(v for v in V if v not in U1)
            tot += mark(F, U1t, [restrict(g, U1t) for g in K]) * mark(H, U2t, [restrict(g, U2t) for g in K])
    return tot
def invariant_partitions(V, K):
    for pi in set_partitions(V):
        ps = set(pi)
        if all(frozenset(g[a] for a in B) in ps for g in K for B in pi): yield pi
def f_subst(F, H, V, K, weighted=False, adams=True):
    Kel = closure(K, tuple(V))
    tot = {} if weighted else 0
    for pi in invariant_partitions(V, K):
        blocks = tuple(pi)
        kbar = [{B: frozenset(g[a] for a in B) for B in blocks} for g in K]
        fm = wmark(F, blocks, kbar) if weighted else mark(F, blocks, kbar)
        done, prod = set(), ({0: 1} if weighted else 1)
        for B in blocks:
            if B in done: continue
            orbit = {frozenset(g[a] for a in B) for g in Kel}
            done |= orbit
            Bt = tuple(v for v in V if v in B)
            stab = [restrict(g, Bt) for g in Kel if frozenset(g[a] for a in B) == B]
            if weighted:
                gm = wmark(H, Bt, stab)
                prod = pmul(prod, ppsi(gm, len(orbit)) if adams else gm)
            else:
                prod *= mark(H, Bt, stab)
        tot = padd(tot, pmul(fm, prod)) if weighted else tot + fm * prod
    return tot
def rho(H, V, K):
    labs = tuple(H.structs(tuple(V)))
    return labs, [{s: H.tr(s, g) for s in labs} for g in K]
def f_box(F, H, V, K):
    labs, gens = rho(H, V, K)
    return mark(F, labs, gens)

# ---------------------------------------------------------------- permutation groups on range(n)
def compose(a, b): return tuple(a[b[i]] for i in range(len(a)))  # a after b
def inverse(a):
    r = [0] * len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def gen_closure(gens, n):
    idt = tuple(range(n)); el = {idt}; fr = [idt]
    while fr:
        nw = []
        for e in fr:
            for g in gens:
                h = compose(g, e)
                if h not in el: el.add(h); nw.append(h)
        fr = nw
    return frozenset(el)
def all_subgroups(n):
    Sn = list(itertools.permutations(range(n)))
    triv = frozenset([tuple(range(n))])
    subs = {triv}; frontier = [triv]
    while frontier:
        nw = []
        for H in frontier:
            for g in Sn:
                if g in H: continue
                K = gen_closure(list(H) + [g], n) if len(H) < 8 else gen_closure(_gens(H, n) + [g], n)
                if K not in subs: subs.add(K); nw.append(K)
        frontier = nw
    return subs, Sn
def _gens(H, n):
    """a small generating set of H."""
    gens, cur = [], frozenset([tuple(range(n))])
    for h in sorted(H):
        if h not in cur: gens.append(h); cur = gen_closure(gens, n)
    return gens
def classes(n):
    subs, Sn = all_subgroups(n)
    seen, reps = set(), []
    for H in sorted(subs, key=lambda H: (len(H), sorted(H))):
        if H in seen: continue
        conj = {frozenset(compose(compose(g, h), inverse(g)) for h in H) for g in Sn}
        seen |= conj; reps.append(H)
    return reps, Sn, len(subs)

def order(e):
    k, x, idt = 1, e, tuple(range(len(e)))
    while x != idt: x = compose(e, x); k += 1
    return k
def is_cyclic(H): return any(order(h) == len(H) for h in H)
def is_abelian(H): return all(compose(a, b) == compose(b, a) for a in H for b in H)
def primes(m): return [p for p in range(2, m + 1) if m % p == 0 and all(p % q for q in range(2, p))]
def is_nilpotent(H):
    N = len(H)
    for p in primes(N):
        pp = 1
        while N % (pp * p) == 0: pp *= p
        cnt = sum(1 for h in H if _ppower(order(h), p))
        if cnt != pp: return False
    return True
def _ppower(k, p):
    while k % p == 0: k //= p
    return k == 1
def derived(H):
    n = len(next(iter(H)))
    comms = {compose(compose(inverse(a), inverse(b)), compose(a, b)) for a in H for b in H}
    return gen_closure(list(comms), n)
def is_solvable(H):
    while len(H) > 1:
        D = derived(H)
        if len(D) == len(H): return False
        H = D
    return True
LEVELS = [('cyclic', is_cyclic), ('abelian', is_abelian), ('nilpotent', is_nilpotent), ('solvable', is_solvable), ('all', lambda H: True)]

def abstract_level(elems_as_dicts, V):
    """properties of a permutation group given as dicts on V, transported to range(|V|)."""
    idx = {v: i for i, v in enumerate(V)}
    H = frozenset(tuple(idx[g[v]] for v in V) for g in elems_as_dicts)
    return tuple(f(H) for _, f in LEVELS)

def as_dicts(H, V=None):
    n = len(next(iter(H))); V = V or tuple(range(n))
    return [dict(zip(V, (V[h[i]] for i in range(n)))) for h in H]

def mark_of_coset_space(K, H, Sn):
    """phi_K(S_n/H) = #{g : g^-1 K g <= H}/|H|."""
    cnt = sum(1 for g in Sn if all(compose(compose(inverse(g), k), g) in H for k in K))
    return Fraction(cnt, len(H))

def rank(M):
    M = [list(map(Fraction, r)) for r in M]; r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def nullspace(M, ncols):
    M = [list(map(Fraction, r)) for r in M]; r = 0; pivs = []
    for c in range(ncols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        M[r] = [a / M[r][c] for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        pivs.append(c); r += 1
    free = [c for c in range(ncols) if c not in pivs]; basis = []
    for fc in free:
        v = [Fraction(0)] * ncols; v[fc] = Fraction(1)
        for i, pc in enumerate(pivs): v[pc] = -M[i][fc]
        basis.append(v)
    return basis

def gens_dicts(H):
    return [dict(enumerate(g)) for g in _gens(H, len(next(iter(H))))] or [dict(enumerate(range(len(next(iter(H))))))]

# ================================================================ main
def main():
    reps = {}
    for n in range(0, 6):
        if n == 0:
            reps[0] = ([frozenset([()])], [()], 1); continue
        reps[n] = classes(n)
    print('§3 subgroup classes of S_n:', {n: (len(reps[n][0]), reps[n][2]) for n in reps})

    # ---------------- §1 mark formulas, all subgroup classes K <= S_n
    cat = [X, E, Ek(2), L, C, P, S, Epoint, G, Sum(X, Ek(2))]
    inner = [X, Ek(2), Eplus, C, Lplus, Sum(X, Ek(2))]          # G[empty] = empty
    small_box_outer = [E, Epoint, Ek(2), P, X]
    nmax = {'sum': 4, 'cart': 4, 'prod': 4, 'deriv': 4, 'point': 4, 'subst': 4, 'box': 3}
    per = {k: 0 for k in nmax}
    for n in range(0, 5):
        V = tuple(range(n)); Kreps = reps[n][0]
        for H in Kreps:
            K = gens_dicts(H) if n else [{}]
            for F in cat:
                if n <= nmax['deriv']:
                    check(mark(Deriv(F), V, K) == f_deriv(F, V, K), f'deriv {F} n={n}'); per['deriv'] += 1
                if n <= nmax['point']:
                    check(mark(Point(F), V, K) == f_point(F, V, K), f'point {F} n={n}'); per['point'] += 1
                for H2 in cat[:6]:
                    if n > 3 and F.name in ('G', 'S') and H2.name in ('S', 'P', 'L'): continue
                    check(mark(Sum(F, H2), V, K) == f_sum(F, H2, V, K), f'sum {F},{H2}'); per['sum'] += 1
                    check(mark(Cart(F, H2), V, K) == f_cart(F, H2, V, K), f'cart {F},{H2}'); per['cart'] += 1
                    check(mark(Prod(F, H2), V, K) == f_prod(F, H2, V, K), f'prod {F},{H2} n={n}'); per['prod'] += 1
                for H2 in inner:
                    if n == 4 and F.name in ('G', 'S', 'L', 'P') and H2.name in ('L+', 'C'): continue
                    check(mark(Subst(F, H2), V, K) == f_subst(F, H2, V, K), f'subst {F}({H2}) n={n}'); per['subst'] += 1
            if n <= nmax['box']:
                for F in small_box_outer:
                    for H2 in [E, X, Ek(2), Epoint, C, P, L]:
                        if len(H2.structs(V)) > 8 and F.name == 'P': continue
                        check(mark(Box(F, H2), V, K) == f_box(F, H2, V, K), f'box {F}[]{H2} n={n}'); per['box'] += 1
    print('§1 mark formulas checked (operation: checks):', per)

    # ---------------- §2 derived groups are sections and inherit every level
    sect = 0
    for n in range(1, 5):
        V = tuple(range(n))
        for H in reps[n][0]:
            lvK = tuple(f(H) for _, f in LEVELS)
            Kel = as_dicts(H)
            derived_groups = []
            for U1 in subsets(V):
                if U1 and all(frozenset(g[u] for u in U1) == U1 for g in Kel):
                    U1t = tuple(v for v in V if v in U1)
                    derived_groups.append(([restrict(g, U1t) for g in Kel], U1t))
            for pi in invariant_partitions(V, Kel):
                blocks = tuple(pi)
                derived_groups.append(([{B: frozenset(g[a] for a in B) for B in blocks} for g in Kel], blocks))
                for B in blocks:
                    Bt = tuple(v for v in V if v in B)
                    derived_groups.append(([restrict(g, Bt) for g in Kel if frozenset(g[a] for a in B) == B], Bt))
            for H2 in [P, C, L, G] if n <= 3 else [P, C]:
                labs, gens = rho(H2, V, Kel)
                derived_groups.append((gens, labs))
            for els, W in derived_groups:
                lv = abstract_level(els, W)
                check(all(b or not a for a, b in zip(lvK, lv)), f'section level n={n}')
                sect += 1
    print(f'§2 derived groups (restrictions to invariant sets, block actions, block stabilisers, rho images): {sect} checked; each inherits cyclic/abelian/nilpotent/solvable from K')

    # ---------------- §3 kernel dimensions per level
    dims = {}
    for n in range(1, 6):
        Kreps, Sn, _ = reps[n]
        table = [[mark_of_coset_space(K, H, Sn) for H in Kreps] for K in Kreps]
        lv = [tuple(f(K) for _, f in LEVELS) for K in Kreps]
        row = []
        for j, (name, _) in enumerate(LEVELS):
            rows = [table[i] for i in range(len(Kreps)) if lv[i][j]]
            r = rank(rows); check(r == len(rows), f'full rank {name} n={n}')
            row.append((name, len(rows), len(Kreps) - r))
        dims[n] = row
        print(f'§3 n={n}: c(n)={len(Kreps)}; (level, classes, kernel dim):', row)

    # ---------------- §4 separating pairs, as explicit species
    def names(n, Kreps):
        out = []
        for H in Kreps:
            lab = f'X^{n}/[{len(H)}'
            orbs = sorted(len({h[i] for h in H}) for i in set(range(n)))
            out.append(f'{lab};orbit sizes {sorted(set(_orbits(H, n)))}]')
        return out
    pairs = {}
    for n in (3, 4, 5):
        Kreps, Sn, _ = reps[n]
        table = [[mark_of_coset_space(K, H, Sn) for H in Kreps] for K in Kreps]
        lv = [tuple(f(K) for _, f in LEVELS) for K in Kreps]
        for j in range(len(LEVELS) - 1):
            rows_j = [table[i] for i in range(len(Kreps)) if lv[i][j]]
            ns = nullspace(rows_j, len(Kreps))
            sep = [i for i in range(len(Kreps)) if lv[i][j + 1] and not lv[i][j]]
            best = None
            for coeffs in itertools.product(range(-2, 3), repeat=min(len(ns), 4)):
                if not any(coeffs): continue
                v = [sum(c * b[k] for c, b in zip(coeffs, ns)) for k in range(len(Kreps))]
                den = 1
                for x in v: den = den * x.denominator // _gcd(den, x.denominator)
                v = [int(x * den) for x in v]
                g = 0
                for x in v: g = _gcd(g, abs(x))
                v = [x // g for x in v]
                if not any(sum(table[i][k] * v[k] for k in range(len(Kreps))) for i in sep): continue
                size = sum(abs(x) * factorial(n) // len(Kreps[k]) for k, x in enumerate(v))
                if best is None or size < best[0]: best = (size, v)
            if best:
                pairs[(n, LEVELS[j][0], LEVELS[j + 1][0])] = best
    for key, (size, v) in sorted(pairs.items()):
        n = key[0]; Kreps = reps[n][0]
        pos = [(x, _describe(Kreps[k], n)) for k, x in enumerate(v) if x > 0]
        neg = [(-x, _describe(Kreps[k], n)) for k, x in enumerate(v) if x < 0]
        print(f'§4 degree {n}: equal {key[1]} marks, different {key[2]} marks, total size {size}:\n     P = {pos}\n     Q = {neg}')
        # verify from explicit structures (molecular species)
        Pm = _msum([(x, Kreps[k]) for k, x in enumerate(v) if x > 0], n)
        Qm = _msum([(-x, Kreps[k]) for k, x in enumerate(v) if x < 0], n)
        V = tuple(range(n)); j = [l for l, _ in LEVELS].index(key[1]); j2 = j + 1
        diff_at = []
        for K in Kreps:
            lk = tuple(f(K) for _, f in LEVELS); Kg = gens_dicts(K)
            a, b = mark(Pm, V, Kg), mark(Qm, V, Kg)
            if lk[j]: check(a == b, f'pair {key} equal at level')
            elif a != b: diff_at.append((_describe(K, n), a, b))
        check(any(True for _ in diff_at), f'pair {key} separates')
        print(f'     verified on structures; marks differ at {diff_at}')

    # ---------------- §5 compatibility corroboration on the separating pairs
    comp = 0
    for key in sorted(pairs):
        n = key[0]
        if n > 4: continue
        size, v = pairs[key]; Kreps = reps[n][0]
        Pm = _msum([(x, Kreps[k]) for k, x in enumerate(v) if x > 0], n)
        Qm = _msum([(-x, Kreps[k]) for k, x in enumerate(v) if x < 0], n)
        j = [l for l, _ in LEVELS].index(key[1])
        ops = [('deriv', Deriv(Pm), Deriv(Qm), n - 1), ('point', Point(Pm), Point(Qm), n),
               ('x C', Cart(Pm, C), Cart(Qm, C), n), ('. X', Prod(Pm, X), Prod(Qm, X), n + 1),
               ('E2 [] .', Box(Ek(2), Pm), Box(Ek(2), Qm), n), ('. [] E*', Box(Pm, Epoint), Box(Qm, Epoint), n)]
        if n <= 3:
            ops.append(('E2(.)', Subst(Ek(2), Pm), Subst(Ek(2), Qm), 2 * n))
        for name, A, B, m in ops:
            if m > 5: continue
            Vm = tuple(range(m)); level_diff = []
            for K in reps[m][0]:
                lk = tuple(f(K) for _, f in LEVELS); Kg = gens_dicts(K) if m else [{}]
                a, b = mark(A, Vm, Kg), mark(B, Vm, Kg)
                if lk[j]: check(a == b, f'compat {key} {name} K={_describe(K, m)}'); comp += 1
                elif a != b: level_diff.append(_describe(K, m))
            print(f'§5 {key} {name} in degree {m}: equal at every {key[1]} K; differs at {level_diff or "none"}')
    print(f'§5 compatibility checks: {comp}')

    # ---------------- §6 weighted substitution: Adams operations on block orbits
    Pt = Sp('P_t', lambda V: list(subsets(V)) if V else [], lambda s, m: frozenset(m[a] for a in s),
            weight=lambda s: {len(s): 1})
    wchk, naive_fail = 0, 0
    for F in [E, Ek(2), L, C, X, P]:
        for n in range(1, 5):
            V = tuple(range(n))
            for H in reps[n][0]:
                K = gens_dicts(H)
                lhs = wmark(Subst(F, Pt), V, K)
                check(lhs == f_subst(F, Pt, V, K, weighted=True), f'weighted subst {F} n={n}'); wchk += 1
                if lhs != f_subst(F, Pt, V, K, weighted=True, adams=False): naive_fail += 1
    print(f'§6 weighted marks of F(P_t) (t marks chosen elements): {wchk} checks; formula without Adams operation wrong in {naive_fail} cases')

    # ---------------- §7 the degree-4 pair of series-invariant-hierarchy §4, and two controls
    n = 4; Kreps, Sn, _ = reps[n]; V = tuple(range(n))
    E2E2 = Prod(Ek(2), Ek(2)); XE3 = Prod(X, Ek(3)); E2E2c = Subst(Ek(2), Ek(2))
    A7, B7 = Sum(E2E2, Ek(4)), Sum(XE3, E2E2c)
    diff7 = []
    for K in Kreps:
        a, b2 = mark(A7, V, gens_dicts(K)), mark(B7, V, gens_dicts(K))
        if is_cyclic(K): check(a == b2, 'size-7 pair equal Z')
        elif a != b2: diff7.append((_describe(K, n), a, b2))
    check(any(is_abelian(_by_desc(Kreps, d, n)) for d, _, _ in diff7), 'size-7 pair separated by abelian marks')
    print(f'§7 E2.E2 + E4 against X.E3 + E2(E2): equal cyclic marks; differ at {diff7}')
    # Young subgroups (a family of permutation groups, not an abstract class): closed under the
    # derived groups of +, x, ., ', *, but not under rho of functorial composition
    n = 4; Kreps, Sn, _ = reps[n]
    table = [[mark_of_coset_space(K, H, Sn) for H in Kreps] for K in Kreps]
    yrows = [table[i] for i, K in enumerate(Kreps) if _is_young(K, n)]
    dt = next(i for i, K in enumerate(Kreps) if len(K) == 2 and _orbits(K, n) == [2, 2])
    yv = None
    for coeffs in itertools.product(range(-1, 2), repeat=len(nullspace(yrows, len(Kreps)))):
        bvec = [sum(c * x[k] for c, x in zip(coeffs, nullspace(yrows, len(Kreps)))) for k in range(len(Kreps))]
        if sum(table[dt][k] * bvec[k] for k in range(len(Kreps))) == 0: continue
        den = 1
        for x in bvec: den = den * x.denominator // _gcd(den, x.denominator)
        v = [int(x * den) for x in bvec]
        size = sum(abs(x) * 24 // len(Kreps[k]) for k, x in enumerate(v))
        if yv is None or size < yv[0]: yv = (size, v)
    size, v = yv
    Pm = _msum([(x, Kreps[k]) for k, x in enumerate(v) if x > 0], n)
    Qm = _msum([(-x, Kreps[k]) for k, x in enumerate(v) if x < 0], n)
    for K in Kreps:
        if _is_young(K, n): check(mark(Pm, V, gens_dicts(K)) == mark(Qm, V, gens_dicts(K)), 'young pair equal')
    EE = Cart(Epoint, Epoint)
    s2 = [{0: 1, 1: 0}]
    a7, b7 = mark(Box(Pm, EE), (0, 1), s2), mark(Box(Qm, EE), (0, 1), s2)
    check(a7 != b7, 'young marks not compatible with functorial composition')
    print(f'§7 Young-subgroup marks: P = {[(x, _describe(Kreps[k], 4)) for k, x in enumerate(v) if x > 0]}, Q = {[(-x, _describe(Kreps[k], 4)) for k, x in enumerate(v) if x < 0]} (size {size}) agree at every Young subgroup of S4;')
    print(f'     P[](E* x E*) and Q[](E* x E*) differ at the Young subgroup S2 of S2: {a7} vs {b7} (rho(S2) is a double transposition of the 4 pairs)')
    # the same pair under the other operations stays Young-equal (corroboration only)
    for name, A, B, m in [("'", Deriv(Pm), Deriv(Qm), 3), ('*', Point(Pm), Point(Qm), 4), ('x C', Cart(Pm, C), Cart(Qm, C), 4), ('. X', Prod(Pm, X), Prod(Qm, X), 5)]:
        for K in reps[m][0]:
            if _is_young(K, m): check(mark(A, tuple(range(m)), gens_dicts(K)) == mark(B, tuple(range(m)), gens_dicts(K)), f'young {name}')
    print("§7 the same pair stays equal at Young subgroups after ', *, x C, . X (checked)")
    # marks at the full symmetric groups only: not subgroup-closed, and not compatible with differentiation
    F1, F2 = Prod(X, Ek(2)), ZERO
    check(all(mark(F1, tuple(range(m)), gens_dicts(frozenset(itertools.permutations(range(m))))) == 0 for m in range(1, 4)), 'X.E2 has no S_n-invariant structure')
    a = mark(Deriv(F1), (0, 1), [{0: 1, 1: 0}])
    check(a == 1, "(X.E2)' has an S_2-invariant structure")
    print(f"§7 X.E2 and 0 agree at every full symmetric group S_m; their derivatives differ at S_2 ({a} vs 0)")

    print(f'TOTAL checks: {CHECKS[0]}, failures: {len(FAILS)}')
    return 1 if FAILS else 0

def _gcd(a, b):
    while b: a, b = b, a % b
    return a
def _orbits(H, n):
    seen, out = set(), []
    for i in range(n):
        if i in seen: continue
        o = {h[i] for h in H}; seen |= o; out.append(len(o))
    return sorted(out)
def _describe(H, n):
    lv = [name for name, f in LEVELS if f(H)][0]
    return f'S{n}>[order {len(H)}, orbits {_orbits(H, n)}, {lv}]'
def _by_desc(Kreps, d, n):
    return next(K for K in Kreps if _describe(K, n) == d)
def _is_young(H, n):
    orbs = []; seen = set()
    for i in range(n):
        if i in seen: continue
        o = {h[i] for h in H}; seen |= o; orbs.append(len(o))
    size = 1
    for o in orbs: size *= factorial(o)
    return len(H) == size
def _msum(terms, n):
    F = ZERO
    for mult, H in terms:
        M = molecular(n, sorted(H), f'X{n}/{len(H)}')
        for _ in range(mult): F = Sum(F, M)
    return F

if __name__ == '__main__':
    sys.exit(main())
