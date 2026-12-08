#!/usr/bin/env python3
"""Witness for library/laws/sort-types-functorial.md.

Types according to a sort through functorial composition, tau_Y(F box G),
for two-sort unweighted inner species G(X, Y) and (possibly weighted,
possibly two-slot) outer species F.  Pure Python, explicit structures.

Sections (as in the record):
  W1  orbit description: tau_Y(F box G) is a natural weight-preserving species
  W2  molecular double-coset formula (S_u-sets up to isomorphism), |G[U]| <= 6
  W3  projection lemma tau_Y(X^u Y^n / H) = y^n X^u / pr(H)
  W4  series: rho-fixed types = (1/n!) sum_theta fix_F(cycle type of G[rho+theta])
  W5  freeness criterion for asymmetric F = L
  W6  oracles: unlabelled graphs and A000666 from tau_Y(P box P2(X+Y))
  W7  dependence: not through tau_Y G (E(X)Y^2 vs E(X)E_2(Y)); not through
      species with equal Z (E.E(Y) twist); the S_6 outer-automorphism pair
  W8  one-sort detection search: permutation character vs cycle-type
      distribution, every S_n-set of size <= GMAX, n <= 5
  N   negative controls (must be rejected)
"""
import itertools as it
import random
import sys
import time
from collections import Counter
from fractions import Fraction
from math import factorial

T0 = time.time()
CHECKS = 0
FAILS = []


def check(ok, msg):
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILS.append(msg)


# ---------------------------------------------------------------- permutations
def perms(n):
    return list(it.permutations(range(n)))


def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def ctype(p):
    seen = [False] * len(p)
    out = []
    for i in range(len(p)):
        if not seen[i]:
            c = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            out.append(c)
    return tuple(sorted(out, reverse=True))


def sign(p):
    return (-1) ** (len(p) - len(ctype(p)))


def closure(gens, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = compose(g, h)
                if k not in G:
                    G.add(k)
                    new.append(k)
        frontier = new
    return frozenset(G)


# ------------------------------------------------------------- weights: t-polys
def padd(a, b):
    r = Counter(a)
    for k, v in b.items():
        r[k] += v
    return Counter({k: v for k, v in r.items() if v})


def pscale(a, c):
    return Counter({k: v * c for k, v in a.items() if v * c})


ONE = Counter({0: 1})


def tpow(k):
    return Counter({k: 1})


# ----------------------------------------------------------- inner species G
# A two-sort species on U = range(u) (sort X) and V = range(n) (sort Y):
# structs(u, n) -> list of hashable structures; move(rho, theta, s) -> s'.
class Inner:
    def __init__(self, name, structs, move):
        self.name, self.structs, self.move = name, structs, move


def _px():
    return Inner("X.E(X+Y) [points of X]",
                 lambda u, n: list(range(u)),
                 lambda r, t, s: r[s])


def _pxy():
    return Inner("E^.(X+Y) [all points]",
                 lambda u, n: [("x", a) for a in range(u)] + [("y", b) for b in range(n)],
                 lambda r, t, s: ("x", r[s[1]]) if s[0] == "x" else ("y", t[s[1]]))


def _xy():
    return Inner("XY.E(X+Y) [an X-Y pair]",
                 lambda u, n: [(a, b) for a in range(u) for b in range(n)],
                 lambda r, t, s: (r[s[0]], t[s[1]]))


def _p2():
    def structs(u, n):
        pts = [("x", a) for a in range(u)] + [("y", b) for b in range(n)]
        return [frozenset(c) for c in it.combinations(pts, 2)]

    def mv(r, t, s):
        return frozenset(("x", r[q]) if c == "x" else ("y", t[q]) for c, q in s)
    return Inner("P^[2](X+Y) [2-subsets]", structs, mv)


def _y2():
    return Inner("E(X).Y^2.E(Y) [ordered pair in V]",
                 lambda u, n: [(a, b) for a in range(n) for b in range(n) if a != b],
                 lambda r, t, s: (t[s[0]], t[s[1]]))


def _e2():
    return Inner("E(X).E_2(Y).E(Y) [2-subset of V]",
                 lambda u, n: [frozenset(c) for c in it.combinations(range(n), 2)],
                 lambda r, t, s: frozenset(t[q] for q in s))


def _fun():
    return Inner("Phi = E(E(X)Y) [functions V -> U]",
                 lambda u, n: list(it.product(range(u), repeat=n)),
                 lambda r, t, s: tuple(r[s[inverse(t)[b]]] for b in range(len(t))))


def _ori():
    # E(X) times orientations of V: for n >= 2 two classes, theta acts by sign
    return Inner("E(X).Ori(Y) [orientation of V, kernel A_n]",
                 lambda u, n: [0, 1] if n >= 2 else [],
                 lambda r, t, s: s if sign(t) == 1 else 1 - s)


INNERS = [_px(), _pxy(), _xy(), _p2(), _y2(), _e2(), _fun(), _ori()]


# ----------------------------------------------------------- outer species F
# One-slot: structs(M) for a list M of points; move(f, mp) with mp a dict.
# weight(f) a t-poly.  Two-slot F2 acts on a pair (M1, M2).
class Outer:
    def __init__(self, name, structs, move, weight, asym=False, cap=10, slots=1):
        self.name, self.structs, self.move, self.weight = name, structs, move, weight
        self.asym, self.cap, self.slots = asym, cap, slots


E_ = Outer("E", lambda M: [()], lambda f, mp: (), lambda f: ONE)
E2_ = Outer("E_2 (2-subsets)", lambda M: [frozenset(c) for c in it.combinations(M, 2)],
            lambda f, mp: frozenset(mp[x] for x in f), lambda f: ONE)
P_t = Outer("P_t (subsets, weight t^|A|)",
            lambda M: [frozenset(c) for k in range(len(M) + 1) for c in it.combinations(M, k)],
            lambda f, mp: frozenset(mp[x] for x in f), lambda f: tpow(len(f)))
L_ = Outer("L (linear orders)", lambda M: list(it.permutations(M)),
           lambda f, mp: tuple(mp[x] for x in f), lambda f: ONE, asym=True, cap=6)


def skey(x):
    """A hash-seed-independent sort key (frozenset repr order is not stable)."""
    if isinstance(x, frozenset):
        return ("S",) + tuple(sorted(skey(y) for y in x))
    if isinstance(x, tuple):
        return ("T",) + tuple(skey(y) for y in x)
    return ("A", repr(x))


def _cyc_canon(seq):
    if not seq:
        return ()
    k = min(range(len(seq)), key=lambda i: skey(seq[i]))
    return tuple(seq[k:] + seq[:k])


C_ = Outer("C (cyclic orders)",
           lambda M: sorted({_cyc_canon(list(p)) for p in it.permutations(M)}, key=skey) if M else [],
           lambda f, mp: _cyc_canon([mp[x] for x in f]), lambda f: ONE, cap=6)
# two slots: relations R subset of M1 x M2, weight t^|R|
REL_t = Outer("Rel_t(T1,T2) (relations M1 x M2, weight t^|R|)",
              lambda MM: [frozenset(c) for k in range(len(MM[0]) * len(MM[1]) + 1)
                          for c in it.combinations([(a, b) for a in MM[0] for b in MM[1]], k)],
              lambda f, mps: frozenset((mps[0][a], mps[1][b]) for a, b in f),
              lambda f: tpow(len(f)), cap=10, slots=2)

OUTERS = [E_, E2_, P_t, L_, C_]


# ------------------------------------------------------------ tau_Y(F box G)
def fbox(F, Gs, u, n):
    """Return (Ms, structs, act) for (F box Gs)[range(u), range(n)].
    act(rho, theta, f) transports f.  None if over the size cap."""
    Ms = [G.structs(u, n) for G in Gs]
    if F.slots == 1:
        if len(Ms[0]) > F.cap:
            return None
        if F is P_t and len(Ms[0]) > 10:
            return None
    else:
        if len(Ms[0]) * len(Ms[1]) > F.cap:
            return None
    arg = Ms[0] if F.slots == 1 else tuple(Ms)
    S = F.structs(arg)

    def act(r, t, f):
        mps = [{m: G.move(r, t, m) for m in M} for G, M in zip(Gs, Ms)]
        return F.move(f, mps[0] if F.slots == 1 else mps)
    return Ms, S, act


def orbits_under(S, movers):
    """Orbits of the group generated by movers (functions) on the finite set S."""
    idx = {s: i for i, s in enumerate(S)}
    parent = list(range(len(S)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for mv in movers:
        for s in S:
            a, b = find(idx[s]), find(idx[mv(s)])
            if a != b:
                parent[a] = b
    orb = {}
    for s in S:
        orb.setdefault(find(idx[s]), []).append(s)
    lab = {}
    for k, (r, ss) in enumerate(sorted(orb.items())):
        for s in ss:
            lab[s] = k
    return lab, len(orb)


def gens(n):
    e = list(range(n))
    out = []
    for i in range(n - 1):
        p = e[:]
        p[i], p[i + 1] = p[i + 1], p[i]
        out.append(tuple(p))
    return out


def tau(F, Gs, u, n):
    """Types according to Y: label map struct -> orbit id, #orbits, act."""
    r = fbox(F, Gs, u, n)
    if r is None:
        return None
    Ms, S, act = r
    eu = tuple(range(u))
    lab, k = orbits_under(S, [lambda f, t=t: act(eu, t, f) for t in gens(n)])
    return Ms, S, act, lab, k


# ------------------------------------------------------------------ W1
def w1(cases):
    for F, Gs, u, n in cases:
        r = tau(F, Gs, u, n)
        if r is None:
            continue
        Ms, S, act, lab, k = r
        en = tuple(range(n))
        # weight constant on orbits
        w = {}
        for s in S:
            ws = tuple(sorted(F.weight(s).items()))
            check(w.setdefault(lab[s], ws) == ws, f"W1 weight not constant {F.name} {u},{n}")
        # transport along every rho is well defined on orbits and functorial
        tr = {}
        for rho in perms(u):
            img = {}
            for s in S:
                o, o2 = lab[s], lab[act(rho, en, s)]
                check(img.setdefault(o, o2) == o2, f"W1 not well defined {F.name} {Gs[0].name} {u},{n}")
            check(sorted(img.values()) == list(range(k)), "W1 not a bijection")
            tr[rho] = img
        for a in perms(u):
            for b in perms(u):
                ab = compose(a, b)
                check(all(tr[ab][o] == tr[a][tr[b][o]] for o in range(k)), "W1 not functorial")
        # S(V) commutes with S(U): the orbit of rho.s is rho applied to the orbit
        for rho in perms(u)[:2]:
            for t in perms(n)[:6]:
                for s in S[:40]:
                    check(lab[act(rho, t, s)] == tr[rho][lab[s]], "W1 rho+theta")


# ------------------------------------------------------------------ subgroups
def sub_class_key(H, u):
    """A conjugacy invariant of H <= S_u; complete for u <= 3."""
    return tuple(sorted(Counter(ctype(h) for h in H).items()))


def stab_set_key(stabs, u):
    return Counter(sub_class_key(H, u) for H in stabs)


def check_complete_invariant(u):
    # the invariant separates conjugacy classes of subgroups of S_u (u <= 3)
    G = perms(u)
    subs = set()
    for a in G:
        for b in G:
            subs.add(closure([a, b], u))
    classes = {}
    for H in subs:
        cl = frozenset(frozenset(compose(compose(g, h), inverse(g)) for h in H) for g in G)
        classes[cl] = sub_class_key(H, u)
    check(len(set(classes.values())) == len(classes), f"invariant incomplete on S_{u}")


# ------------------------------------------------------------------ W2
def w2(cases):
    """Molecular double-coset formula for one-slot F with g = |G[U]| <= 6."""
    done = 0
    bad_control = 0
    for F, Gs, u, n in cases:
        if F.slots != 1:
            continue
        G = Gs[0]
        M = G.structs(u, n)
        g = len(M)
        if g > 6 or g == 0:
            continue
        r = tau(F, Gs, u, n)
        if r is None:
            continue
        _, S, act, lab, k = r
        en = tuple(range(n))
        # direct: S_u-set of types; stabiliser of each type, with weight
        reps = {}
        for s in S:
            reps.setdefault(lab[s], s)
        direct = Counter()
        seen = set()
        for o, s in sorted(reps.items()):
            if o in seen:
                continue
            orb = {lab[act(rho, en, s)] for rho in perms(u)}
            seen |= orb
            stab = frozenset(rho for rho in perms(u) if lab[act(rho, en, s)] == o)
            direct[(sub_class_key(stab, u), tuple(sorted(F.weight(s).items())))] += 1
        # formula: label M, rho_{u,n}: S_u x S_n -> S_g
        idx = {m: i for i, m in enumerate(M)}
        pairs = [(a, b) for a in perms(u) for b in perms(n)]
        rhoG = {(a, b): tuple(idx[G.move(a, b, M[i])] for i in range(g)) for a, b in pairs}
        img = set(rhoG.values())
        Sg = perms(g)
        # S_g-orbits of F[g] (F transported to labels 0..g-1)
        lab_pts = list(range(g))
        FS = F.structs(lab_pts)
        fidx = {f: i for i, f in enumerate(FS)}
        flab, _ = orbits_under(FS, [lambda f, p=p: F.move(f, dict(enumerate(p))) for p in gens(g)])
        orep = {}
        for f in FS:
            orep.setdefault(flab[f], f)
        formula = Counter()
        control = Counter()
        for o, f in orep.items():
            K = frozenset(p for p in Sg if F.move(f, dict(enumerate(p))) == f)
            wt = tuple(sorted(F.weight(f).items()))
            # double cosets img \ S_g / K
            left = set()
            for tt in Sg:
                if tt in left:
                    continue
                D = {compose(compose(x, tt), k_) for x in img for k_ in K}
                left |= D
                tKt = {compose(compose(tt, k_), inverse(tt)) for k_ in K}
                H = [(a, b) for (a, b) in pairs if rhoG[(a, b)] in tKt]
                pr = frozenset(a for a, b in H)
                formula[(sub_class_key(pr, u), wt)] += 1
                ker = frozenset(a for a, b in H if b == en)
                control[(sub_class_key(ker, u), wt)] += 1
        check(direct == formula, f"W2 formula {F.name} {G.name} {u},{n}: {direct} vs {formula}")
        if control != direct:
            bad_control += 1
        done += 1
    return done, bad_control


# ------------------------------------------------------------------ W3
def w3():
    def lemma(u, n, H):
        pairs = [(a, b) for a in perms(u) for b in perms(n)]
        Hs = set(H)

        def mul(x, y):
            return (compose(x[0], y[0]), compose(x[1], y[1]))
        cos = {}
        for x in pairs:
            key = frozenset(mul(x, h) for h in Hs)
            cos.setdefault(key, x)
        C = list(cos)
        cid = {c: i for i, c in enumerate(C)}

        def act(g, c):
            x = cos[c]
            return cid[frozenset(mul(mul(g, x), h) for h in Hs)]
        eu, en = tuple(range(u)), tuple(range(n))
        lab, k = orbits_under(list(range(len(C))), [lambda c, t=t: act((eu, t), C[c]) for t in gens(n)])
        base = lab[cid[frozenset(Hs)]]
        stab = frozenset(a for a in perms(u) if lab[act((a, en), frozenset(Hs))] == base)
        pr = frozenset(a for a, b in Hs)
        check(stab == pr, f"W3 projection lemma {u},{n}")
        # S_u acts transitively on the types
        orb = {lab[act((a, en), frozenset(Hs))] for a in perms(u)}
        check(len(orb) == k, "W3 transitive")

    cnt = 0
    for u, n in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)]:
        G = [(a, b) for a in perms(u) for b in perms(n)]
        subs = set()
        for x in G:
            for y in G:
                subs.add(frozenset(closure_pairs([x, y])))
        for H in subs:
            lemma(u, n, H)
            cnt += 1
    rnd = random.Random(20261208)
    for u, n in [(3, 2), (2, 3)]:
        G = [(a, b) for a in perms(u) for b in perms(n)]
        for _ in range(25):
            H = closure_pairs([rnd.choice(G) for _ in range(rnd.randint(1, 2))])
            lemma(u, n, H)
            cnt += 1
    return cnt


def closure_pairs(gs):
    u, n = len(gs[0][0]), len(gs[0][1])
    e = (tuple(range(u)), tuple(range(n)))
    Gp = {e}
    fr = [e]
    while fr:
        new = []
        for g in fr:
            for h in gs:
                k = (compose(g[0], h[0]), compose(g[1], h[1]))
                if k not in Gp:
                    Gp.add(k)
                    new.append(k)
        fr = new
    return Gp


# ------------------------------------------------------------------ W4
_fixcache = {}


def fix_by_type(F, lam_list):
    """Weighted fixed points of F (on canonical sets) under a permutation of
    the given cycle type(s); one type per slot."""
    key = (F.name, lam_list)
    if key in _fixcache:
        return _fixcache[key]

    def canon(lam):
        p, s = [], 0
        for c in lam:
            p += [s + (j + 1) % c for j in range(c)]
            s += c
        return tuple(p)
    ps = [canon(l) for l in lam_list]
    if F.slots == 1:
        M = list(range(len(ps[0])))
        mp = dict(enumerate(ps[0]))
        S = F.structs(M)
    else:
        M = (list(range(len(ps[0]))), list(range(len(ps[1]))))
        mp = [dict(enumerate(ps[0])), dict(enumerate(ps[1]))]
        S = F.structs(M)
    tot = Counter()
    for f in S:
        if F.move(f, mp) == f:
            tot = padd(tot, F.weight(f))
    _fixcache[key] = tot
    return tot


def w4(cases):
    """rho-fixed types, weighted, against Z_F box Z_G with y_m := y^m;
    negative control: y_m := y (records the exponent sum of cycles instead)."""
    ctrl_rejected = 0
    ctrl_total = 0
    done = 0
    per = {}
    for F, Gs, u, n in cases:
        r = tau(F, Gs, u, n)
        if r is None:
            continue
        Ms, S, act, lab, k = r
        en = tuple(range(n))
        idxs = [{m: i for i, m in enumerate(M)} for M in Ms]
        for rho in perms(u):
            # direct: weight of types fixed by rho
            reps = {}
            for s in S:
                reps.setdefault(lab[s], s)
            direct = Counter()
            for o, s in reps.items():
                if lab[act(rho, en, s)] == o:
                    direct = padd(direct, F.weight(s))
            # formula through cycle types of G[rho + theta] only
            tot = Counter()
            cyc = Counter()
            for th in perms(n):
                lams = tuple(ctype(tuple(idx[G.move(rho, th, m)] for m in M))
                             for G, M, idx in zip(Gs, Ms, idxs))
                fx = fix_by_type(F, lams)
                tot = padd(tot, fx)
                cyc[len(ctype(th))] += 1
                key = (F.name, tuple(G.name for G in Gs), u, ctype(rho))
                per.setdefault(key, {}).setdefault(n, Counter())
                per[key][n] = padd(per[key][n], Counter({(n, kk): v for kk, v in fx.items()}))
                per[key].setdefault(("ctl", n), Counter())
                per[key][("ctl", n)] = padd(per[key][("ctl", n)],
                                            Counter({(len(ctype(th)), kk): v for kk, v in fx.items()}))
            form = Counter({kk: Fraction(v, factorial(n)) for kk, v in tot.items() if v})
            check(Counter({kk: Fraction(v) for kk, v in direct.items()}) == form,
                  f"W4 series {F.name} {[G.name for G in Gs]} {u},{n} rho={rho}")
            done += 1
    # control: as a polynomial in y over all n, replace y^n by y^{c(theta)}
    for key, d in per.items():
        ns = [x for x in d if not isinstance(x, tuple)]
        good = Counter()
        bad = Counter()
        for n in ns:
            for (e, kk), v in d[n].items():
                good[(e, kk)] += Fraction(v, factorial(n))
            for (e, kk), v in d[("ctl", n)].items():
                bad[(e, kk)] += Fraction(v, factorial(n))
        good = Counter({a: b for a, b in good.items() if b})
        bad = Counter({a: b for a, b in bad.items() if b})
        ctrl_total += 1
        if good != bad:
            ctrl_rejected += 1
    return done, ctrl_rejected, ctrl_total


# ------------------------------------------------------------------ W5
def w5(cases):
    done = 0
    for F, Gs, u, n in cases:
        if F is not L_:
            continue
        r = tau(F, Gs, u, n)
        if r is None:
            continue
        Ms, S, act, lab, k = r
        eu = tuple(range(u))
        G = Gs[0]
        M = Ms[0]
        free = (k * factorial(n) == len(S))
        inj = len({tuple(G.move(eu, th, m) for m in M) for th in perms(n)}) == factorial(n)
        check(free == inj, f"W5 freeness {G.name} {u},{n}")
        done += 1
    return done


# ------------------------------------------------------------------ W6
def w6():
    G = _p2()
    got0 = [tau(P_t, [G], 0, n)[4] for n in range(5)]
    got1 = [tau(P_t, [G], 1, n)[4] for n in range(5)]
    check(got0 == [1, 1, 2, 4, 11], f"W6 unlabelled graphs {got0}")
    check(got1 == [1, 2, 6, 20, 90], f"W6 A000666 {got1}")
    # independent count of graphs with loops (symmetric relations) on n nodes
    loops = []
    for n in range(5):
        pairs = [frozenset(c) for c in it.combinations_with_replacement(range(n), 2)]
        S = [frozenset(c) for k in range(len(pairs) + 1) for c in it.combinations(pairs, k)]
        lab, k = orbits_under(S, [lambda f, p=p: frozenset(frozenset(p[x] for x in e) for e in f)
                                  for p in gens(n)])
        loops.append(k)
    check(loops == got1, f"W6 loops {loops}")
    return got0, got1


# ------------------------------------------------------------------ W7
def w7():
    out = {}
    # (a) tau_Y G isomorphic, tau_Y(P box G) not: E(X)Y^2 vs E(X)E_2(Y)
    Ga, Gb = _y2(), _e2()
    for u in range(3):
        for n in range(4):
            # tau_Y G: one type on every U when n = 2 (weight y^2), none otherwise;
            # S_u acts trivially on it in both cases
            ka = orbits_under(Ga.structs(u, n), [lambda s, t=t: Ga.move(tuple(range(u)), t, s) for t in gens(n)])[1]
            kb = orbits_under(Gb.structs(u, n), [lambda s, t=t: Gb.move(tuple(range(u)), t, s) for t in gens(n)])[1]
            check(ka == kb == (1 if n >= 2 else 0), "W7a tau G")
    ta = [tau(P_t, [Ga], u, 2)[4] for u in range(3)]
    tb = [tau(P_t, [Gb], u, 2)[4] for u in range(3)]
    check(ta == [3, 3, 3] and tb == [2, 2, 2], f"W7a P box: {ta} {tb}")
    out["a"] = (ta, tb)
    # (b) S_6 outer automorphism: E^. in degree 6 vs S_6 on cosets of PGL(2,5)
    inf = 5

    def mob(a, b, c, d):
        p = []
        for x in range(6):
            if x == inf:
                y = inf if c == 0 else (a * pow(c, -1, 5)) % 5
            else:
                num, den = (a * x + b) % 5, (c * x + d) % 5
                y = inf if den == 0 else (num * pow(den, -1, 5)) % 5
            p.append(y)
        return tuple(p)
    H = closure([mob(1, 1, 0, 1), mob(2, 0, 0, 1), mob(0, 4, 1, 0)], 6)
    check(len(H) == 120, f"W7b |PGL(2,5)| = {len(H)}")
    check(all(any(h[0] == j for h in H) for j in range(6)), "W7b transitive")
    S6 = perms(6)
    cos = []
    cidx = {}
    for g in S6:
        c = frozenset(compose(g, h) for h in H)
        if c not in cidx:
            cidx[c] = len(cos)
            cos.append(c)
    check(len(cos) == 6, "W7b index 6")

    def twist(g):
        return tuple(cidx[frozenset(compose(g, x) for x in cos[i])] for i in range(6))
    tw = {g: twist(g) for g in S6}
    check(all(tw[compose(a, b)] == compose(tw[a], tw[b]) for a, b in zip(S6[::7], S6[::11])), "W7b hom")
    check(len(set(tw.values())) == 720, "W7b faithful")
    D1 = Counter(ctype(g) for g in S6)
    D2 = Counter(ctype(tw[g]) for g in S6)
    check(D1 == D2, "W7b distributions equal")
    tr = (1, 0, 2, 3, 4, 5)
    check(ctype(tw[tr]) == (2, 2, 2), f"W7b transposition -> {ctype(tw[tr])}")
    # Z differs: fixed points of a transposition 4 vs 0; Z_{P box G} differs too
    # types of F box G equal for every Young species E_lambda (products of E_k)
    # and for P, C, L, E_2 (orbit counts of img(S_6) = S_6 on F[6])
    equal = 0
    for F in (P_t, E2_, C_, L_):
        k1 = Counter()
        k2 = Counter()
        for g in S6:
            k1 = padd(k1, fix_by_type(F, (ctype(g),)))
            k2 = padd(k2, fix_by_type(F, (ctype(tw[g]),)))
        check(k1 == k2, f"W7b types {F.name}")
        f1 = fix_by_type(F, (ctype(tr),))
        f2 = fix_by_type(F, (ctype(tw[tr]),))
        equal += 1
        if F is P_t:
            check(sum(f1.values()) == 32 and sum(f2.values()) == 8, "W7b P fixed at transposition")
    for lam in partitions(6):
        # Young species E_lambda: ordered set partitions with block sizes lam
        fx1 = sum(young_fix(lam, ctype(g)) for g in S6)
        fx2 = sum(young_fix(lam, ctype(tw[g])) for g in S6)
        check(fx1 == fx2, f"W7b Young {lam}")
        equal += 1
    out["b"] = equal
    return out


def partitions(n, m=None):
    if m is None:
        m = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p


def young_fix(lam, mu):
    """Fixed points of a permutation of cycle type mu on ordered set
    partitions with block sizes lam: ways to distribute cycles into blocks."""
    lam = list(lam)

    def rec(i, rem):
        if i == len(mu):
            return 1 if all(r == 0 for r in rem) else 0
        tot = 0
        for j in range(len(rem)):
            if rem[j] >= mu[i]:
                rem[j] -= mu[i]
                tot += rec(i + 1, rem)
                rem[j] += mu[i]
        return tot
    return rec(0, lam)


# ------------------------------------------------------------------ W8
def w8(nmax=5, gmax=8):
    """Every S_n-set of size <= gmax: permutation character vs cycle-type
    distribution of the image.  Report collisions (same distribution,
    different character)."""
    report = {}
    for n in [nmax]:
        G = perms(n)
        subs = set()
        if n <= 4:
            for a in G:
                for b in G:
                    subs.add(closure([a, b], n))
        else:
            seen_gen = set()
            for a in G:
                for b in G:
                    subs.add(closure([a, b], n))
        # conjugacy classes of subgroups of index <= gmax
        classes = []
        seenH = set()
        for H in sorted(subs, key=len):
            if len(G) // len(H) > gmax or H in seenH:
                continue
            conj = {frozenset(compose(compose(g, h), inverse(g)) for h in H) for g in G}
            seenH |= conj
            classes.append(H)
        # class representatives of S_n and their sizes
        reps = {}
        for g in G:
            reps.setdefault(ctype(g), []).append(g)
        cls = sorted(reps)
        # for each transitive set S_n/H, the cycle type of each class rep on cosets

        def action_ctypes(H):
            cos, cidx = [], {}
            for g in G:
                c = frozenset(compose(g, h) for h in H)
                if c not in cidx:
                    cidx[c] = len(cos)
                    cos.append(c)
            out = {}
            for c in cls:
                g = reps[c][0]
                p = tuple(cidx[frozenset(compose(g, x) for x in cos[i])] for i in range(len(cos)))
                out[c] = ctype(p)
            return len(cos), out
        trans = [action_ctypes(H) for H in classes]
        # all multisets of transitive pieces with total size <= gmax
        sets = []

        def rec(i, size, chosen):
            if i == len(trans):
                if chosen:
                    sets.append(tuple(chosen))
                return
            rec(i + 1, size, chosen)
            k = 1
            while size + k * trans[i][0] <= gmax:
                rec(i + 1, size + k * trans[i][0], chosen + [i] * k)
                k += 1
        rec(0, 0, [])
        bykey = {}
        nsets = 0
        for st in sets:
            ct = {}
            for c in cls:
                parts = []
                for i in st:
                    parts += list(trans[i][1][c])
                ct[c] = tuple(sorted(parts, reverse=True))
            char = tuple(ct[c] for c in cls)           # = the permutation character (and Z_G, degree n)
            dist = tuple(sorted(Counter({ct[c]: 0 for c in cls}).items()))
            dd = Counter()
            for c in cls:
                dd[ct[c]] += len(reps[c])
            dist = tuple(sorted(dd.items()))
            bykey.setdefault(dist, set()).add(char)
            nsets += 1
        coll = [v for v in bykey.values() if len(v) > 1]
        report[n] = (len(classes), nsets, len(coll))
    return report


GMAX = {1: 24, 2: 24, 3: 24, 4: 24, 5: 12}


# ------------------------------------------------------------------ controls
def control_i(cases):
    """F applied to the S(V)-orbits of G[U]: must differ from tau(F box G)."""
    differ = 0
    tot = 0
    for F, Gs, u, n in cases:
        if F.slots != 1 or F is E_:
            continue
        r = tau(F, Gs, u, n)
        if r is None:
            continue
        G = Gs[0]
        M = G.structs(u, n)
        lab, k = orbits_under(M, [lambda s, t=t: G.move(tuple(range(u)), t, s) for t in gens(n)])
        alt = len(F.structs(list(range(k))))
        tot += 1
        if alt != r[4]:
            differ += 1
    return differ, tot


# ------------------------------------------------------------------ main
def main():
    for u in (1, 2, 3):
        check_complete_invariant(u)
    cases = []
    for G in INNERS:
        for F in OUTERS:
            for u in range(4):
                for n in range(5):
                    if u + n > 5:
                        continue
                    cases.append((F, [G], u, n))
    two = []
    for G1, G2 in [(_px(), _y2()), (_xy(), _e2()), (_pxy(), _ori())]:
        for u in range(3):
            for n in range(4):
                if u + n <= 4:
                    two.append((REL_t, [G1, G2], u, n))
    allc = cases + two
    t = time.time()
    w1(allc)
    print(f"W1 orbit description: {CHECKS} checks so far ({time.time() - t:.1f}s)")
    c0 = CHECKS
    n2, ctl3 = w2(cases)
    print(f"W2 molecular formula: {n2} cases, {CHECKS - c0} checks; control (iii) differs on {ctl3} of them")
    c0 = CHECKS
    n3 = w3()
    print(f"W3 projection lemma: {n3} subgroups, {CHECKS - c0} checks")
    c0 = CHECKS
    n4, rej, tot = w4(allc)
    print(f"W4 series: {n4} (case, rho) pairs, {CHECKS - c0} checks; control (ii) rejected on {rej} of {tot} series")
    c0 = CHECKS
    n5 = w5(cases)
    print(f"W5 freeness (F = L): {n5} cases")
    g0, g1 = w6()
    print(f"W6 tau_Y(P box P2(X+Y)) on |U|=0: {g0}; |U|=1: {g1} (A000666)")
    o7 = w7()
    print(f"W7 (a) tau_Y(P box E(X)Y^2) = {o7['a'][0]} vs tau_Y(P box E(X)E_2(Y)) = {o7['a'][1]} at y^2; "
          f"(b) S_6 twist: {o7['b']} outer species agree on types")
    d, tot = control_i(cases)
    print(f"N control (i) F[G[U]/S(V)]: differs on {d} of {tot} cases")
    check(d > 0 and rej > 0 and ctl3 > 0, "a negative control was not rejected")
    rep = {}
    for n, gmax in GMAX.items():
        rep[n] = w8(n, gmax)[n] + (gmax,)
    for n, (nc, ns, coll, gmax) in rep.items():
        print(f"W8 n={n}: {nc} transitive classes of index <= {gmax}, {ns} S_n-sets, "
              f"{coll} distribution collisions with different characters")
    print(f"\n{CHECKS} checks, {len(FAILS)} failures, {time.time() - T0:.1f}s")
    for f in FAILS[:20]:
        print("FAIL", f)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
