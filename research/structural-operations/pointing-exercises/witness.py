#!/usr/bin/env python3
"""Finite witnesses for library/laws/pointing.md (investigation structural-operations--pointing-exercises).

Pure Python, exact arithmetic. Run from the repository root: python3 research/structural-operations/pointing-exercises/witness.py
Each section prints its number of checks; any failure raises AssertionError. Nothing from the source is reproduced.

A species is a pair (structs, transport): structs(U) lists the structures on a finite set U of labels,
transport(s, sigma) transports s along a bijection given as a dict (it may be defined on a superset of the
labels of s). An explicit map phi : F -> G is checked to be (i) into G[U], (ii) injective, (iii) onto
(|F[U]| = |G[U]|), and (iv) natural: phi(F[sigma] s) = G[sigma] phi(s) for every permutation sigma of U.
"""
import itertools, math
from fractions import Fraction as Fr
from collections import Counter

STAR = -1  # the external point * of a derivative; labels are ints >= 0
CHECKS = Counter()

def K(x):
    """A total order on labels: ints (STAR = -1 first), then blocks (frozensets) by their sorted contents."""
    return (0, x, ()) if isinstance(x, int) else (1, 0, tuple(sorted(K(y) for y in x)))

def srt(U):
    return sorted(U, key=K)

def ok(cond, sec, msg=''):
    CHECKS[sec] += 1
    assert cond, f'{sec}: {msg}'

def perms(U):
    U = srt(U)
    for p in itertools.permutations(U):
        yield dict(zip(U, p))

def set_partitions(U):
    U = srt(U)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for k in range(len(rest) + 1):
        for comb in itertools.combinations(rest, k):
            block = frozenset((first,) + comb)
            remaining = [x for x in rest if x not in comb]
            for p in set_partitions(remaining):
                yield [block] + p

def subsets(U):
    U = srt(U)
    for k in range(len(U) + 1):
        for c in itertools.combinations(U, k):
            yield frozenset(c)

# ---------------------------------------------------------------- basic species
class Sp:
    def __init__(self, structs, transport, name):
        self.structs, self.transport, self.name = structs, transport, name

E = Sp(lambda U: [frozenset(U)], lambda s, g: frozenset(g[x] for x in s), 'E')
Eplus = Sp(lambda U: [frozenset(U)] if U else [], E.transport, 'E+')
X = Sp(lambda U: [next(iter(U))] if len(U) == 1 else [], lambda s, g: g[s], 'X')
L = Sp(lambda U: list(itertools.permutations(srt(U))), lambda s, g: tuple(g[x] for x in s), 'L')
Lplus = Sp(lambda U: L.structs(U) if U else [], L.transport, 'L+')

def canon_cycle(t):
    if not t:
        return t
    i = t.index(min(t, key=K))
    return t[i:] + t[:i]

def cycles(U):
    U = srt(U)
    if not U:
        return []
    return [(U[0],) + p for p in itertools.permutations(U[1:])]

C = Sp(cycles, lambda s, g: canon_cycle(tuple(g[x] for x in s)), 'C')

def perm_structs(U):  # S: permutations as dicts frozen to sorted tuples of pairs
    U = srt(U)
    return [tuple(zip(U, p)) for p in itertools.permutations(U)]

S = Sp(perm_structs, lambda s, g: tuple(sorted(((g[a], g[b]) for a, b in s), key=lambda p: K(p[0]))), 'S')

def plus(F, G):
    return Sp(lambda U: [(0, s) for s in F.structs(U)] + [(1, s) for s in G.structs(U)],
              lambda s, g: (s[0], (F if s[0] == 0 else G).transport(s[1], g)), f'({F.name}+{G.name})')

def times(F, G):
    def structs(U):
        out = []
        for U1 in subsets(U):
            U2 = frozenset(U) - U1
            for a in F.structs(U1):
                for b in G.structs(U2):
                    out.append((U1, a, b))
        return out
    return Sp(structs, lambda s, g: (frozenset(g[x] for x in s[0]), F.transport(s[1], g), G.transport(s[2], g)),
              f'({F.name}.{G.name})')

def compose(F, G):
    """F(G), G[empty] = empty. A structure: (f, blocks) with blocks a frozenset of (B, g_B) and f an
    F-structure whose labels are the blocks B (frozensets)."""
    def structs(U):
        out = []
        for p in set_partitions(U):
            choices = [[(B, gb) for gb in G.structs(B)] for B in p]
            for fs in F.structs(frozenset(p)):
                for combo in itertools.product(*choices):
                    out.append((fs, frozenset(combo)))
        return out
    def transport(s, g):
        fs, blocks = s
        bmap = {B: frozenset(g[x] for x in B) for B, _ in blocks}
        bmap[STAR] = STAR
        return (F.transport(fs, bmap), frozenset((bmap[B], G.transport(gb, g)) for B, gb in blocks))
    return Sp(structs, transport, f'{F.name}({G.name})')

def deriv(F):
    def tr(s, g):
        h = dict(g); h[STAR] = STAR
        return F.transport(s, h)
    return Sp(lambda U: F.structs(frozenset(U) | {STAR}), tr, F.name + "'")

def point(F):
    return Sp(lambda U: [(s, u) for s in F.structs(U) for u in srt(U)],
              lambda s, g: (F.transport(s[0], g), g[s[1]]), F.name + '*')

def check_iso(F, G, phi, nmax, sec, natural_upto=None):
    natural_upto = nmax if natural_upto is None else natural_upto
    for n in range(nmax + 1):
        U = frozenset(range(n))
        src = F.structs(U)
        tgt = set(G.structs(U))
        img = [phi(s, U) for s in src]
        ok(all(t in tgt for t in img), sec, f'image outside target, n={n}')
        ok(len(set(img)) == len(img), sec, f'not injective, n={n}')
        ok(len(img) == len(tgt), sec, f'cardinalities {len(img)} vs {len(tgt)}, n={n}')
        if n <= natural_upto:
            for g in perms(U):
                for s in src:
                    ok(phi(F.transport(s, g), U) == G.transport(phi(s, U), g), sec, f'not natural n={n}')

# ---------------------------------------------------------------- trees
def trees(U):
    """Labelled trees on U as frozensets of 2-element frozensets (Pruefer decoding)."""
    U = srt(U)
    n = len(U)
    if n == 0:
        return []
    if n == 1:
        return [frozenset()]
    out = []
    for seq in itertools.product(U, repeat=n - 2):
        deg = {v: 1 for v in U}
        for v in seq:
            deg[v] += 1
        edges = []
        for v in seq:
            leaf = min((w for w in U if deg[w] == 1), key=K)
            edges.append(frozenset((leaf, v)))
            deg[leaf] -= 1; deg[v] -= 1
        a, b = [w for w in U if deg[w] == 1]
        edges.append(frozenset((a, b)))
        out.append(frozenset(edges))
    return out

a = Sp(trees, lambda s, g: frozenset(frozenset(g[x] for x in e) for e in s), 'a')
A = point(a)            # rooted trees, Example 2.32: a* = A
V = point(A)            # vertebrates ((T, tail), head), Example 2.34

def path(T, x, y):
    adj = {}
    for e in T:
        p, q = tuple(e)
        adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
    prev = {x: None}; stack = [x]
    while stack:
        v = stack.pop()
        for w in adj.get(v, []):
            if w not in prev:
                prev[w] = v; stack.append(w)
    p = [y]
    while p[-1] != x:
        p.append(prev[p[-1]])
    return p[::-1]

def component(T, v, removed):
    T2 = [e for e in T if e != removed]
    comp = {v}; changed = True
    while changed:
        changed = False
        for e in T2:
            p, q = tuple(e)
            if (p in comp) != (q in comp):
                comp |= {p, q}; changed = True
    return frozenset(comp)

def restrict(T, W):
    return frozenset(e for e in T if e <= W)

# ======================================================================== sections
def sec1_pointing_as_xderiv():
    """Def. 2.31 and F* = X.F' (p. 48): (f, u) -> ({u}, u, F[tau](f)), tau: u -> *, identity elsewhere."""
    for F, nmax in [(E, 5), (L, 5), (C, 5), (S, 4), (a, 5), (compose(E, Eplus), 5)]:
        def phi(s, U, F=F):
            f, u = s
            tau = {x: x for x in U}; tau[u] = STAR
            return (frozenset({u}), u, F.transport(f, tau))
        check_iso(point(F), times(X, deriv(F)), phi, nmax, '1 F* = X.F\'', natural_upto=min(nmax, 4))

def sec2_rules_ex238():
    """Ex. 2.38 a-c, explicit maps."""
    sec = '2a (F+G)* = F*+G*'
    for F, G in [(E, C), (L, a)]:
        check_iso(point(plus(F, G)), plus(point(F), point(G)),
                  lambda s, U: (s[0][0], (s[0][1], s[1])), 5, sec, natural_upto=4)
    sec = '2b (F.G)* = F*.G + F.G*'
    for F, G in [(E, C), (L, a), (C, C)]:
        def phi(s, U):
            (U1, f, g), u = s
            return (0, (U1, (f, u), g)) if u in U1 else (1, (U1, f, (g, u)))
        check_iso(point(times(F, G)), plus(times(point(F), G), times(F, point(G))), phi, 5, sec, natural_upto=4)
    sec = '2c (F(G))* = F\'(G).G*'
    for F, G, nmax in [(E, C, 5), (L, Eplus, 5), (C, Lplus, 5), (E, a, 5), (a, Eplus, 5)]:
        def phi(s, U, F=F):
            (fs, blocks), u = s
            B0, g0 = next((B, gb) for B, gb in blocks if u in B)
            tau = {B: B for B, _ in blocks}; tau[B0] = STAR
            rest = frozenset((B, gb) for B, gb in blocks if B != B0)
            U1 = frozenset(U) - B0
            return (U1, (F.transport(fs, tau), rest), (g0, u))
        check_iso(point(compose(F, G)), times(compose(deriv(F), G), point(G)), phi, nmax, sec, natural_upto=4)

def sec3_series_prop233():
    """Prop. 2.33: fix F*[sigma] = fix1(sigma) * fix F[sigma] (equivalent to Z_{F*} = x1 d/dx1 Z_F), and the
    unlabelled count of F* (orbits, by enumeration) equals x d/dx1 Z_F(x, x^2, ...) at x^n."""
    sec = '3 Prop 2.33'
    for F, nmax in [(E, 5), (L, 4), (C, 5), (S, 4), (a, 5), (compose(E, Eplus), 5), (compose(L, Eplus), 4)]:
        Fp = point(F)
        for n in range(nmax + 1):
            U = frozenset(range(n))
            sF, sP = F.structs(U), Fp.structs(U)
            tot_formula = Fr(0)
            for g in perms(U):
                fixF = sum(1 for s in sF if F.transport(s, g) == s)
                fixP = sum(1 for s in sP if Fp.transport(s, g) == s)
                c1 = sum(1 for x in U if g[x] == x)
                ok(fixP == c1 * fixF, sec, f'{F.name} n={n}')
                tot_formula += c1 * fixF
            # orbits of F*[n] by enumeration
            seen, orbits = set(), 0
            for s in sP:
                if s in seen:
                    continue
                orbits += 1
                for g in perms(U):
                    seen.add(Fp.transport(s, g))
            ok(orbits == tot_formula / math.factorial(n), sec, f'unlabelled {F.name} n={n}')
            # (a): labelled count
            ok(len(sP) == n * len(sF), sec)

def sec4_vertebrates():
    """Example 2.34: nu_n = n^n, alpha_n = n^(n-2), a_n = n^(n-1); V = L+(A) explicitly; V and End+ have
    different cycle index (first at n = 2)."""
    sec = '4 Ex 2.34'
    for n in range(1, 7):
        U = frozenset(range(n))
        ok(len(a.structs(U)) == n ** (n - 2) if n >= 2 else len(a.structs(U)) == 1, sec)
        ok(len(A.structs(U)) == n ** (n - 1), sec)
        if n <= 5:
            ok(len(V.structs(U)) == n ** n, sec)
    # V = L+(A): spine t = v0..vk = h; the component of v_i after removing spine edges, rooted at v_i
    LA = compose(Lplus, A)
    def phi(s, U):
        (T, t), h = s
        p = path(T, t, h)
        spine = [frozenset((p[i], p[i + 1])) for i in range(len(p) - 1)]
        T2 = frozenset(e for e in T if e not in spine)
        comps = []
        for v in p:
            W = component(T2, v, None)
            comps.append((W, (restrict(T2, W), v)))
        return (tuple(W for W, _ in comps), frozenset(comps))
    check_iso(V, LA, phi, 5, sec, natural_upto=4)
    # V != End+ although equipotent: fixed points of the transposition on [2]
    g = {0: 1, 1: 0}
    U = frozenset({0, 1})
    fixV = sum(1 for s in V.structs(U) if V.transport(s, g) == s)
    ends = list(itertools.product(range(2), repeat=2))
    fixEnd = sum(1 for f in ends if all(g[f[x]] == f[g[x]] for x in range(2)))
    ok(fixV == 0 and fixEnd == 2, sec, (fixV, fixEnd))

def sec5_ex239():
    """Ex. 2.39 a: V = A + A.V by cutting off the head; b: n^n = sum_{k=0}^{n-1} C(n,k) k^k (n-k)^(n-k-1), 0^0 = 1."""
    sec = '5a Ex 2.39a'
    target = plus(A, times(A, V))
    def phi(s, U):
        (T, t), h = s
        if t == h:
            return (0, (T, t))
        p = path(T, t, h)
        e = frozenset((p[-2], h))
        Ch = component(T, h, e)
        Ct = frozenset(U) - Ch
        return (1, (Ch, (restrict(T, Ch), h), ((restrict(T, Ct), t), p[-2])))
    check_iso(V, target, phi, 5, sec, natural_upto=4)
    sec = '5b Ex 2.39b'
    for n in range(1, 40):
        rhs = sum(math.comb(n, k) * (k ** k) * (n - k) ** (n - k - 1) for k in range(n))  # Python: 0**0 == 1
        ok(rhs == n ** n, sec, n)
        # the k = 0 term is a_n = n^(n-1), the degenerate vertebrates (needs 0^0 = 1)
        ok(math.comb(n, 0) * 0 ** 0 * n ** (n - 1) == n ** (n - 1), sec)

def sec6_ex240():
    """Ex. 2.40 a: Bal* = Bal^2.E*; b: Oct* + L(2X) = L(X).L(2X). Explicit maps."""
    # Bal = L(E+): ordered set partitions as tuples of frozensets
    def bal(U):
        out = []
        for p in set_partitions(U):
            out += list(itertools.permutations(p))
        return out
    Bal = Sp(bal, lambda s, g: tuple(frozenset(g[x] for x in B) for B in s), 'Bal')
    Ep = point(E)
    tgt = times(times(Bal, Bal), Ep)
    def phi(s, U):
        b, u = s
        i = next(j for j, B in enumerate(b) if u in B)
        before, after = b[:i], b[i + 1:]
        Ub = frozenset().union(*before) if before else frozenset()
        Ua = frozenset().union(*after) if after else frozenset()
        return (Ub | Ua, (Ub, before, after), (b[i], u))
    check_iso(point(Bal), tgt, phi, 5, '6a Ex 2.40a', natural_upto=4)
    # Oct = C(L+): cycles of nonempty lists; canonical rotation puts the tentacle holding the least label first
    def canon_oct(t):
        i = min(range(len(t)), key=lambda j: min(t[j]))
        return t[i:] + t[:i]
    def octs(U):
        out = []
        for p in set_partitions(U):
            if not p:
                continue
            lists = [list(itertools.permutations(sorted(B))) for B in p]
            for choice in itertools.product(*lists):
                first, rest = choice[0], choice[1:]
                for order in itertools.permutations(rest):
                    out.append(canon_oct((first,) + order))
        return out
    Oct = Sp(octs, lambda s, g: canon_oct(tuple(tuple(g[x] for x in T) for T in s)), 'Oct')
    L2X = Sp(lambda U: [tuple(zip(w, c)) for w in itertools.permutations(srt(U))
                        for c in itertools.product((0, 1), repeat=len(U))],
             lambda s, g: tuple((g[x], c) for x, c in s), 'L(2X)')
    src = plus(point(Oct), L2X)
    tgt = times(L, L2X)
    def phi(s, U):
        if s[0] == 1:                       # L(2X) summand: empty first list
            return (frozenset(), (), s[1])
        o, u = s[1]
        j = next(i for i, T in enumerate(o) if u in T)
        T = o[j]; i = T.index(u)
        head = T[:i + 1]                    # prefix and u: a nonempty list
        word = [(x, 0) for x in T[i + 1:]]  # suffix, colour 0
        for T2 in o[j + 1:] + o[:j]:        # the other tentacles, cyclically after T
            word += [(T2[0], 1)] + [(x, 0) for x in T2[1:]]
        return (frozenset(head), head, tuple(word))
    check_iso(src, tgt, phi, 5, '6b Ex 2.40b', natural_upto=4)
    # counts: |Oct[n]| = (n-1)!(2^n - 1)
    for n in range(1, 7):
        ok(len(octs(frozenset(range(n)))) == math.factorial(n - 1) * (2 ** n - 1), '6b Ex 2.40b')

# ---------------------------------------------------------------- expectations (formulas 2.22-2.25, Ex. 2.42, 2.43)
def egf_mul(p, q, N):
    """Labelled product of counting sequences (|F[n]|)_n."""
    return [sum(math.comb(n, k) * p[k] * q[n - k] for k in range(n + 1)) for n in range(N)]

def bell(N):
    B = [1]
    for n in range(N - 1):
        B.append(sum(math.comb(n, k) * B[k] for k in range(n + 1)))
    return B

def graphs_count(N):
    return [2 ** math.comb(n, 2) for n in range(N)]

def connected_graphs(N):
    g = graphs_count(N)
    c = [0] * N
    for n in range(1, N):  # g_n = sum_k C(n-1,k-1) c_k g_{n-k}
        c[n] = g[n] - sum(math.comb(n - 1, k - 1) * c[k] * g[n - k] for k in range(1, n))
    return c

def sec7_components():
    """(2.22) by brute force for Par, S, G (n <= 6), and the closed forms (2.23)-(2.25) to n = 30."""
    sec = '7 (2.22)-(2.25), Ex 2.42'
    for n in range(0, 7):
        U = list(range(n))
        parts = list(set_partitions(U))
        avg = Fr(sum(len(p) for p in parts), len(parts))
        B = bell(n + 2)
        ok(avg == (Fr(B[n + 1], B[n]) - 1), sec, ('Par', n))
        cyc = []
        for p in itertools.permutations(U):
            seen, k = set(), 0
            for x in U:
                if x not in seen:
                    k += 1
                    while x not in seen:
                        seen.add(x); x = p[x]
            cyc.append(k)
        ok(Fr(sum(cyc), len(cyc)) == sum(Fr(1, i) for i in range(1, n + 1)), sec, ('S', n))
        if n >= 1:
            edges = list(itertools.combinations(U, 2))
            tot = 0
            for mask in range(1 << len(edges)):
                parent = list(range(n))
                def find(x):
                    while parent[x] != x:
                        parent[x] = parent[parent[x]]; x = parent[x]
                    return x
                for i, (p, q) in enumerate(edges):
                    if mask >> i & 1:
                        parent[find(p)] = find(q)
                tot += len({find(x) for x in U})
            gc = connected_graphs(n + 1)
            formula = Fr(sum(math.comb(n, i) * 2 ** math.comb(n - i, 2) * gc[i] for i in range(1, n + 1)),
                         2 ** math.comb(n, 2))
            ok(Fr(tot, 1 << len(edges)) == formula, sec, ('G', n))
    # (2.22) in counting form, against the closed forms, larger n
    N = 31
    B = bell(N + 1)
    for n in range(N):
        ParC = [0] + [1] * (N - 1)
        num = egf_mul(ParC, B, N)[n]
        ok(Fr(num, B[n]) == Fr(B[n + 1], B[n]) - 1, sec)
        Sc = [0] + [math.factorial(i - 1) for i in range(1, N)]
        Sn = [math.factorial(i) for i in range(N)]
        ok(Fr(egf_mul(Sc, Sn, N)[n], Sn[n]) == sum(Fr(1, i) for i in range(1, n + 1)), sec)

def sec8_ex243():
    """Ex. 2.43: E(theta) = |G*(H)[n]|/|F[n]|, E(theta^2) = |G**(H)[n]|/|F[n]|, G** = X.G' + X^2.G''.
    Brute force over all F-structures for several (G, H); closed forms for octopuses and permutations."""
    sec = '8 Ex 2.43'
    cases = [(E, C, 6), (E, Eplus, 6), (C, Lplus, 6), (C, X, 6), (L, Eplus, 5), (C, Eplus, 6), (E, a, 5)]
    for G, H, nmax in cases:
        F = compose(G, H)
        G1 = compose(point(G), H)
        G2 = compose(point(point(G)), H)
        for n in range(nmax + 1):
            U = frozenset(range(n))
            sF = F.structs(U)
            if not sF:
                continue
            th = [len(s[1]) for s in sF]
            Eth = Fr(sum(th), len(sF)); Eth2 = Fr(sum(t * t for t in th), len(sF))
            n1, n2 = len(G1.structs(U)), len(G2.structs(U))
            ok(Eth == Fr(n1, len(sF)), sec, (G.name, H.name, n))
            if (G.name, H.name) == ('C', 'L+') and n >= 2:   # octopus closed forms against brute force
                ok(Eth == Fr(n * 2 ** (n - 1), 2 ** n - 1), sec)
                ok(Eth2 - Eth ** 2 == Fr(n * (n + 1) * 2 ** (n - 2), 2 ** n - 1)
                   - Fr(n * n * 4 ** (n - 1), (2 ** n - 1) ** 2), sec)
            ok(Eth2 - Eth ** 2 == Fr(n2, len(sF)) - Fr(n1, len(sF)) ** 2, sec, (G.name, H.name, n))
    # G** = X.G' + X^2.G'' as counts: |G**[n]| = n |G'[n-1]|... check via (XD)^2 = XD + X^2 D^2 on E, C, L
    for G in (E, C, L, a):
        for n in range(0, 6):
            U = frozenset(range(n))
            lhs = len(point(point(G)).structs(U))
            rhs = n * len(G.structs(U)) + n * (n - 1) * len(G.structs(U))
            ok(lhs == n * n * len(G.structs(U)) == rhs, sec)
    # octopuses (G = C, H = L+): tentacles; E = n 2^(n-1)/(2^n - 1), Var closed form
    for n in range(1, 40):
        oct_n = math.factorial(n - 1) * (2 ** n - 1)
        LLp = math.factorial(n) * 2 ** (n - 1)                      # |L+(L+)[n]|
        H2L2 = math.factorial(n) * (n - 1) * 2 ** (n - 2) if n >= 2 else 0   # |(L+)^2 L(L+)^2 [n]|
        Eth = Fr(LLp, oct_n)
        ok(Eth == Fr(n * 2 ** (n - 1), 2 ** n - 1), sec)
        var = Fr(LLp + H2L2, oct_n) - Eth ** 2
        if n >= 2:
            ok(var == Fr(n * (n + 1) * 2 ** (n - 2), 2 ** n - 1) - Fr(n * n * 4 ** (n - 1), (2 ** n - 1) ** 2), sec)
    # permutations (G = E, H = C): Var(cycles) = H_n - H_n^(2)
    for n in range(1, 9):
        U = list(range(n))
        cyc = []
        for p in itertools.permutations(U):
            seen, k = set(), 0
            for x in U:
                if x not in seen:
                    k += 1
                    while x not in seen:
                        seen.add(x); x = p[x]
            cyc.append(k)
        m = Fr(sum(cyc), len(cyc))
        var = Fr(sum(c * c for c in cyc), len(cyc)) - m * m
        ok(var == sum(Fr(1, i) for i in range(1, n + 1)) - sum(Fr(1, i * i) for i in range(1, n + 1)), sec, n)

def stirling2(n, k):
    return sum((-1) ** (k - j) * math.comb(k, j) * j ** n for j in range(k + 1)) // math.factorial(k)

def stirling1(n, k):  # signed: x(x-1)...(x-n+1) = sum_k s(n,k) x^k
    p = [1]
    for i in range(n):
        q = [0] * (len(p) + 1)
        for j, c in enumerate(p):
            q[j + 1] += c; q[j] -= i * c
        p = q
    return p[k] if k < len(p) else 0

def sec9_ex241():
    """Ex. 2.41 a: F^(*n) = sum over set partitions pi of [n] of X^|pi| . F^(|pi|), explicit natural map;
    hence sum_k S(n,k) X^k F^(k). b: X^n D^n = sum_k s(n,k) (XD)^k, as an identity of coefficient vectors
    (orthogonality of Stirling numbers) and on counts; positive (cancellation-free) form on counts."""
    sec = '9a Ex 2.41a'
    def derivk(F, k):
        stars = [-(j + 1) for j in range(k)]  # *_1..*_k as -1..-k
        def tr(s, g):
            h = dict(g)
            for t in stars:
                h[t] = t
            return F.transport(s, h)
        return Sp(lambda U: F.structs(frozenset(U) | set(stars)), tr, F.name + f'^({k})')
    def pointn(F, n):
        return Sp(lambda U: [(s, w) for s in F.structs(U) for w in itertools.product(srt(U), repeat=n)],
                  lambda s, g: (F.transport(s[0], g), tuple(g[x] for x in s[1])), F.name + f'*{n}')
    Lk = lambda k: Sp(lambda U: list(itertools.permutations(srt(U))) if len(U) == k else [],
                      lambda s, g: tuple(g[x] for x in s), f'X^{k}')
    for F, n, nmax in [(E, 2, 4), (E, 3, 4), (L, 2, 4), (C, 3, 4), (a, 2, 4)]:
        pis = [tuple(sorted(tuple(sorted(B)) for B in p)) for p in set_partitions(range(n))]
        terms = None
        for pi in pis:
            t = times(Lk(len(pi)), derivk(F, len(pi)))
            terms = t if terms is None else plus(terms, t)
        def nest(i, s, m=len(pis)):
            # plus(plus(plus(t0,t1),t2),t3): t0 = (0,(0,(0,s))), t1 = (0,(0,(1,s))), t2 = (0,(1,s)), t3 = (1,s)
            if m == 1:
                return s
            out = (1, s) if i > 0 else (0, s)
            depth = m - 1 - max(i, 1)
            for _ in range(depth):
                out = (0, out)
            return out
        def phi(st, U, F=F, n=n, pis=pis):
            f, w = st
            firsts = []
            for x in w:
                if x not in firsts:
                    firsts.append(x)
            pi = tuple(sorted(tuple(i for i in range(n) if w[i] == x) for x in firsts))
            blocks = sorted(pi)              # ordered by least element
            pts = tuple(w[B[0]] for B in blocks)
            tau = {x: x for x in U}
            for j, x in enumerate(pts):
                tau[x] = -(j + 1)
            return nest(pis.index(pi), (frozenset(pts), pts, F.transport(f, tau)))
        check_iso(pointn(F, n), terms, phi, nmax, sec, natural_upto=3)
    # S(n,k) counts the partitions of [n] into k blocks
    for n in range(0, 9):
        cnt = Counter(len(p) for p in set_partitions(range(n)))
        for k in range(n + 1):
            ok(cnt.get(k, 0) == stirling2(n, k), sec)
    sec = '9b Ex 2.41b'
    for n in range(0, 13):
        for j in range(n + 1):  # sum_k s(n,k) S(k,j) = delta_{nj}
            ok(sum(stirling1(n, k) * stirling2(k, j) for k in range(j, n + 1)) == (1 if j == n else 0), sec)
    # on counts: |X^n F^(n) [m]| = m!/(m-n)! |F[m]|; |(XD)^k F [m]| = m^k |F[m]|
    for F in (E, L, C, a):
        for m in range(0, 6):
            fm = len(F.structs(frozenset(range(m))))
            for n in range(0, 6):
                lhs = math.perm(m, n) * fm
                pos = sum(abs(stirling1(n, k)) * m ** k * fm for k in range(n + 1) if (n - k) % 2 == 0)
                neg = sum(abs(stirling1(n, k)) * m ** k * fm for k in range(n + 1) if (n - k) % 2 == 1)
                ok(lhs == pos - neg and lhs + neg == pos, sec)

if __name__ == '__main__':
    for f in [sec1_pointing_as_xderiv, sec2_rules_ex238, sec3_series_prop233, sec4_vertebrates, sec5_ex239,
              sec6_ex240, sec7_components, sec8_ex243, sec9_ex241]:
        f()
    for k in sorted(CHECKS):
        print(f'{k}: {CHECKS[k]} checks')
    print('total', sum(CHECKS.values()), 'checks, 0 failures')
