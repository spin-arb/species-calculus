#!/usr/bin/env python3
"""Second-reading witness for library/laws/derivative-exercises.md.

Written independently of research/structural-operations/derivative-exercises/witness.py
(not imported, not copied).  Species are generic: enumerate(U) lists structures on a
finite label set U, structures are nested tuples/frozensets over atoms, and transport
relabels atoms.  Checks:
  A. Z_{F'} = dZ_F/dx1 and the egf / type-series specialisations (Prop. 2.25), and the
     record's §2 table, column by column, including d/dx of the type series.
  B. every isomorphism of the record compared at cycle-index level (both sides built
     from combinators, Z by fixed-point counting over one permutation per cycle type);
  C. two explicit maps re-implemented from the record's prose (Oct' -> L.L(2X), and the
     A'' case split), checked bijective and natural.
Finite checks are evidence, not proofs.
"""
import itertools, math, sys
from fractions import Fraction
from functools import lru_cache

class Star:
    __slots__ = ("k",)
    def __init__(self, k): self.k = k
    def __repr__(self): return "*%d" % self.k
    def __eq__(self, o): return isinstance(o, Star) and o.k == self.k
    def __hash__(self): return hash(("star", self.k))
    def __lt__(self, o): return repr(self) < repr(o)

def relabel(s, m):
    if isinstance(s, (int, Star)):
        return m.get(s, s)
    if isinstance(s, str):
        return s
    if isinstance(s, frozenset):
        return frozenset(relabel(t, m) for t in s)
    if isinstance(s, tuple):
        if s and s[0] == "cyc":
            return ("cyc", canon_cycle(tuple(relabel(t, m) for t in s[1])))
        return tuple(relabel(t, m) for t in s)
    raise TypeError(s)

def key(s):
    return repr(s)

def canon_cycle(seq):
    if not seq: return seq
    rots = [seq[i:] + seq[:i] for i in range(len(seq))]
    return min(rots, key=key)

def set_partitions(U):
    U = list(U)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i+1:]
        yield p + [frozenset([first])]

def subsets(U):
    U = list(U)
    for r in range(len(U)+1):
        for c in itertools.combinations(U, r):
            yield frozenset(c)

# ---- combinators: each species is a function U(frozenset) -> list of structures ----
def X(U): return [("x", next(iter(U)))] if len(U) == 1 else []
def One(U): return [("1",)] if not U else []
def E(U): return [("e", frozenset(U))]
def Eplus(U): return E(U) if U else []
def Ek(k): return lambda U: E(U) if len(U) == k else []
def Lst(U): return [("l",) + p for p in itertools.permutations(sorted(U, key=key))]
def Lplus(U): return Lst(U) if U else []
def Cyc(U):
    if not U: return []
    U = sorted(U, key=key); f = U[0]
    return [("cyc", canon_cycle((f,) + p)) for p in itertools.permutations(U[1:])]
def add(*Fs):
    return lambda U: [("+%d" % i, s) for i, F in enumerate(Fs) for s in F(U)]
def scal(k, F):
    return add(*([F] * k))
def mul(*Fs):
    def P(U):
        if len(Fs) == 1: return [("*", s) for s in Fs[0](U)]
        out = []
        for S in subsets(U):
            for a in Fs[0](S):
                for b in mul(*Fs[1:])(U - S):
                    out.append(("*", a) + b[1:])
        return out
    return P
def comp(F, G):
    """F(G): needs G(empty) empty."""
    def P(U):
        out = []
        for part in set_partitions(U):
            choices = [G(B) for B in part]
            if any(not c for c in choices): continue
            for gs in itertools.product(*choices):
                for f in F(frozenset(gs)):
                    out.append(("o", f))
        return out
    return P
def deriv(F, k=1):
    def P(U):
        stars = frozenset(Star(i) for i in range(1, k+1))
        return [("d", s) for s in F(frozenset(U) | stars)]
    return P

def Atree():
    @lru_cache(None)
    def A(U):
        out = []
        for r in U:
            for f in comp(E, A)(U - {r}):
                out.append(("A", r, f))
        return tuple(out)
    return lambda U: list(A(frozenset(U)))
A = Atree()
F_forest = comp(E, A)
def a_tree(U):
    """unrooted trees as edge sets"""
    U = sorted(U, key=key); n = len(U)
    if n == 0: return []
    if n == 1: return [("t", frozenset())]
    out = set()
    for es in itertools.combinations(itertools.combinations(U, 2), n - 1):
        parent = {u: u for u in U}
        def find(u):
            while parent[u] != u: u = parent[u]
            return u
        ok = True
        for a, b in es:
            ra, rb = find(a), find(b)
            if ra == rb: ok = False; break
            parent[ra] = rb
        if ok: out.add(("t", frozenset(frozenset(e) for e in es)))
    return list(out)

# ---- cycle index by fixed points, one permutation per cycle type ----
def partitions_of(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions_of(n - k, k): yield (k,) + p

def perm_of_type(lam, labels):
    m = {}; i = 0
    for c in lam:
        cyc = labels[i:i+c]; i += c
        for j in range(c): m[cyc[j]] = cyc[(j+1) % c]
    return m

def class_size(lam, n):
    from collections import Counter
    d = 1
    for k, mult in Counter(lam).items(): d *= k**mult * math.factorial(mult)
    return math.factorial(n) // d

def Z(F, n):
    """degree-n part: dict cycle-type -> coefficient (Fraction)"""
    labels = list(range(1, n+1)); U = frozenset(labels)
    S = F(U); Sset = set(S)
    assert len(Sset) == len(S), "duplicate structures"
    out = {}
    for lam in partitions_of(n):
        m = perm_of_type(lam, labels)
        fix = sum(1 for s in S if relabel(s, m) == s)
        for s in S: assert relabel(s, m) in Sset, "transport leaves F[U]"
        if fix: out[lam] = Fraction(class_size(lam, n) * fix, math.factorial(n))
    return out

def dZ1(F, n):
    """degree-n part of dZ_F/dx1 from degree n+1 of Z_F"""
    out = {}
    for lam, c in Z(F, n+1).items():
        c1 = lam.count(1)
        if c1:
            l = list(lam); l.remove(1)
            out[tuple(l)] = out.get(tuple(l), 0) + c * c1
    return {k: v for k, v in out.items() if v}

def egf_coeff(z):  # coefficient of x^n/n! ... return n!*[x1^n]
    return sum(v for lam, v in z.items() if all(p == 1 for p in lam))

def type_coeff(z):  # x_k -> x^k: coefficient of x^n
    return sum(z.values())

CHECKS = 0; FAILS = []
def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond: FAILS.append(label)

# ---- A. Prop 2.25 ----
named = {"C": Cyc, "E": E, "L": Lst, "E2": Ek(2), "X2": mul(X, X), "A": A,
         "Bal": comp(Lst, Eplus), "Oct": comp(Cyc, Lplus), "Par": comp(E, Eplus)}
lim = {"C": 5, "E": 5, "L": 5, "E2": 4, "X2": 4, "A": 4, "Bal": 4, "Oct": 4, "Par": 5}
for name, F in named.items():
    for n in range(0, lim[name] + 1):
        zp = Z(deriv(F), n); dz = dZ1(F, n)
        check(zp == dz, "Prop2.25c %s n=%d" % (name, n))
        check(egf_coeff(zp) == (n+1) * egf_coeff(Z(F, n+1)), "Prop2.25a %s n=%d" % (name, n))
        check(type_coeff(zp) == type_coeff(dz), "Prop2.25b %s n=%d" % (name, n))

# record §2 table, n = 0..5:  coefficients of x^n
def series_coeffs(f, N=6): return [f(n) for n in range(N)]
table = {
  # F: (F'~ claimed, d/dx F~ claimed)
  "C": (lambda n: 1,     lambda n: n + 1),          # 1/(1-x), 1/(1-x)^2
  "E": (lambda n: 1,     lambda n: n + 1),          # 1/(1-x), 1/(1-x)^2
  "L": (lambda n: n + 1, lambda n: (n+1)*(n+2)),    # record: 1/(1-x)^2, 2/(1-x)^3
}
for name in ["C", "E", "L"]:
    F = named[name]
    tilde_prime = [type_coeff(Z(deriv(F), n)) for n in range(6)]
    d_tilde = [(n+1) * type_coeff(Z(F, n+1)) for n in range(6)]
    check(tilde_prime == series_coeffs(table[name][0]), "table F~' %s" % name)
    ok_contrast = d_tilde == series_coeffs(table[name][1])
    print("table contrast column %s: computed d/dx F~ = %s; record's column %s" %
          (name, d_tilde, "agrees" if ok_contrast else "DISAGREES (%s)" % series_coeffs(table[name][1])))
    if name != "L": check(ok_contrast, "table dF~/dx %s" % name)
# correction: for L, d/dx L~ = 1/(1-x)^2 = L~'
check([(n+1) * type_coeff(Z(Lst, n+1)) for n in range(6)] == [n+1 for n in range(6)], "L contrast corrected")
# asymmetric species: type series = egf, so F~' = d/dx F~ ; check on L, L^2, X.L, L(2X)
L2X = comp(Lst, add(X, X))
for name, F in {"L": Lst, "L2": mul(Lst, Lst), "XL": mul(X, Lst), "L2X": L2X}.items():
    for n in range(5):
        check(type_coeff(Z(deriv(F), n)) == (n+1) * type_coeff(Z(F, n+1)), "asym %s n=%d" % (name, n))

# ---- B. isomorphisms at cycle-index level ----
def same_Z(F, G, N, label):
    for n in range(N + 1):
        check(Z(F, n) == Z(G, n), "%s n=%d" % (label, n))
Bal = named["Bal"]; Oct = named["Oct"]
same_Z(deriv(Bal), mul(Bal, Bal, E), 4, "Bal'=Bal^2.E")
same_Z(deriv(Oct), mul(Lst, L2X), 4, "Oct'=L.L(2X)")
same_Z(mul(Lst, comp(Lst, Lplus)), L2X, 5, "L.L(L+)=L(2X)")
same_Z(add(mul(X, deriv(Oct)), L2X), mul(Lst, L2X), 4, "X.Oct'+L(2X)=L.L(2X)")
same_Z(deriv(A), mul(F_forest, comp(Lst, A)), 4, "A'=F.L(A)")
same_Z(deriv(a_tree), F_forest, 4, "a'=F")
same_Z(deriv(a_tree, 2), mul(F_forest, deriv(A)), 3, "a''=F.A'")
Ap = deriv(A)
same_Z(deriv(A, 2), add(mul(Ap, Ap), mul(Ap, Ap, comp(Lst, A))), 3, "A''=(A')^2+(A')^2L(A)")
for n in range(4):
    check(len(deriv(A, 2)(frozenset(range(1, n+1)))) == (n+2)**(n+1), "|A''[n]| n=%d" % n)
EE = mul(E, E)
for k in (1, 2, 3):
    same_Z(deriv(EE, k), scal(2**k, EE), 4 if k < 3 else 3, "(E.E)^(%d)" % k)
    same_Z(deriv(Lst, k), scal(math.factorial(k), mul(*([Lst] * (k+1)))), 4 if k < 3 else 3, "L^(%d)" % k)
# the E_2 reading, for contrast
same_Z(deriv(Ek(2)), X, 3, "E2'=X"); same_Z(deriv(Ek(2), 2), One, 3, "E2''=1")
same_Z(deriv(Ek(2), 3), lambda U: [], 3, "E2'''=0")
# Ex 2.36 for several H (H(0)=0) and F
Hs = {"C": Cyc, "E+": Eplus, "L+": Lplus, "X+X2": add(X, mul(X, X))}
Fs = {"L": Lst, "E": E, "1": One, "XL": mul(X, Lst)}
for hn, H in Hs.items():
    for fn, F in Fs.items():
        EH = comp(E, H)
        same_Z(deriv(mul(EH, F)), add(mul(EH, deriv(F)), mul(EH, deriv(H), F)), 3, "Ex2.36 H=%s F=%s" % (hn, fn))
# omitted hypothesis: with H = 1 + X, E(H)[empty] is not finite: comp() would need infinitely many
# empty blocks; we record only that comp(E, 1+X) on the empty set would need H-structures on empty blocks.
# 'Why E' regrouping with G = Omega (derivative-fixed-points): Omega'=Omega and the regrouping
def Omega(U):
    return [("om", +1), ("om", -1)]
def relabel_om_patch():
    pass
# Omega's transport is by sign, which relabel() cannot express; compute Z_Omega directly instead.
def Z_Omega(n):
    out = {}
    for lam in partitions_of(n):
        sign = (-1) ** sum(c - 1 for c in lam)
        fix = 2 if sign == 1 else 0
        if fix: out[lam] = Fraction(class_size(lam, n) * fix, math.factorial(n))
    return out
def dZ_from(zfun, n):
    out = {}
    for lam, c in zfun(n+1).items():
        c1 = lam.count(1)
        if c1:
            l = list(lam); l.remove(1); out[tuple(l)] = out.get(tuple(l), 0) + c * c1
    return {k: v for k, v in out.items() if v}
for n in range(7):
    check(dZ_from(Z_Omega, n) == Z_Omega(n), "dZ_Omega/dx1 = Z_Omega n=%d" % n)

# ---- C. explicit maps re-implemented from the record's prose ----
def oct_prime_map(s):
    """Oct' structure on U -> (list, coloured word) per record §3(b)"""
    cyc = s[1][1][1]                  # ("d", ("o", ("cyc", tentacles)))
    tents = list(cyc)
    i = next(j for j, t in enumerate(tents) if Star(1) in t[1:])
    T = tents[i][1:]; p = T.index(Star(1))
    head = tuple(T[:p]); word = [(x, "c0") for x in T[p+1:]]
    for t in tents[i+1:] + tents[:i]:
        t = t[1:]; word += [(t[0], "c1")] + [(x, "c0") for x in t[1:]]
    return (head, tuple(word))
def oct_prime_inv(h):
    head, word = h
    tents = []; cur = list(head) + [Star(1)]
    for x, c in word:
        if c == "c1": tents.append(tuple(cur)); cur = [x]
        else: cur.append(x)
    tents.append(tuple(cur))
    return ("d", ("o", ("cyc", canon_cycle(tuple(("l",) + t for t in tents)))))
def coloured_targets(U):
    out = []
    for S in subsets(U):
        for h in itertools.permutations(sorted(S, key=key)):
            rest = sorted(U - S, key=key)
            for w in itertools.permutations(rest):
                for cols in itertools.product(("c0", "c1"), repeat=len(w)):
                    out.append((tuple(h), tuple(zip(w, cols))))
    return out
def relabel_plain(t, m): return relabel(t, m)
for n in range(0, 6):
    U = frozenset(range(1, n+1))
    src = deriv(Oct)(U); tgt = set(coloured_targets(U))
    img = [oct_prime_map(s) for s in src]
    check(set(img) <= tgt and len(set(img)) == len(src) == len(tgt), "Oct' map bijective n=%d" % n)
    check(all(oct_prime_inv(oct_prime_map(s)) == s for s in src), "Oct' inverse n=%d" % n)
    if n <= 4:
        for perm in itertools.permutations(range(1, n+1)):
            m = dict(zip(range(1, n+1), perm))
            check(all(oct_prime_map(relabel(s, m)) == relabel(oct_prime_map(s), m) for s in src),
                  "Oct' natural n=%d" % n)

# A'' case split from the record's prose, on trees encoded as parent maps
def tree_parent(s, par=None, out=None):
    if out is None: out = {}
    _, r, f = s
    out[r] = par
    for child in f[1][1] if False else forest_children(f):
        tree_parent(child, r, out)
    return out
def forest_children(f):
    # f = ("o", ("e", frozenset of A-structures))
    return list(f[1][1])
def root_of(par): return next(v for v, p in par.items() if p is None)
def build(par, r):
    kids = [v for v, p in par.items() if p == r]
    return ("A", r, ("o", ("e", frozenset(build(par, k) for k in kids))))
def subtree_vertices(par, v):
    out = {v}; ch = True
    while ch:
        ch = False
        for u, p in par.items():
            if p in out and u not in out: out.add(u); ch = True
    return out
def path_up(par, v):
    p = [v]
    while par[p[-1]] is not None: p.append(par[p[-1]])
    return p
def a2_map(s):
    par = tree_parent(s[1]); s1, s2 = Star(1), Star(2)
    below = subtree_vertices(par, s1)
    if s2 in below and s2 != s1:
        c = next(u for u in path_up(par, s2) if par[u] == s1)
        sub = subtree_vertices(par, c)
        p1 = {u: par[u] for u in par if u not in sub}
        p2 = {u: (None if u == c else par[u]) for u in sub}
        return ("i", build(p2, c), build(p1, root_of(p1)))   # (hole *2, hole *1)
    path = path_up(par, s1)
    i = next(j for j in range(1, len(path)) if s2 in
             (subtree_vertices(par, path[j]) - subtree_vertices(par, path[j-1])))
    first = {u: (None if u == path[i-1] else par[u]) for u in subtree_vertices(par, path[i-1])}
    side_v = subtree_vertices(par, path[i]) - subtree_vertices(par, path[i-1])
    second = {u: (None if u == path[i] else par[u]) for u in side_v}
    lst = []
    for j in range(i+1, len(path)):
        sv = subtree_vertices(par, path[j]) - subtree_vertices(par, path[j-1])
        lst.append(build({u: (None if u == path[j] else par[u]) for u in sv}, path[j]))
    return ("ii", build(first, path[i-1]), build(second, path[i]), tuple(lst))
def a2_inv(h):
    def pmap(t, p=None, out=None): return tree_parent(t, p, out)
    if h[0] == "i":
        _, t2, t1 = h
        par = pmap(t1); par.update(pmap(t2, Star(1)))
        return ("d", build(par, root_of(pmap(t1))))
    _, t1, t2, lst = h
    par = pmap(t2); par.update(pmap(t1, t2[1]))
    prev = t2[1]
    for t in lst:
        par.update(pmap(t)); par[prev] = t[1]; prev = t[1]
    return ("d", build(par, prev))
for n in range(0, 4):
    U = frozenset(range(1, n+1))
    src = deriv(A, 2)(U)
    imgs = [a2_map(s) for s in src]
    tgt_i = len(mul(Ap, Ap)(U)); tgt_ii = len(mul(Ap, Ap, comp(Lst, A))(U))
    check(len(set(imgs)) == len(src) == tgt_i + tgt_ii, "A'' map injective, counts n=%d" % n)
    check(sum(1 for h in imgs if h[0] == "i") == tgt_i, "A'' case (i) count n=%d" % n)
    check(all(a2_inv(a2_map(s)) == s for s in src), "A'' inverse n=%d" % n)
    for perm in itertools.permutations(range(1, n+1)):
        m = dict(zip(range(1, n+1), perm))
        check(all(a2_map(relabel(s, m)) == relabel(a2_map(s), m) for s in src), "A'' natural n=%d" % n)

print("checks: %d, failures: %d" % (CHECKS, len(FAILS)))
for f in FAILS[:60]: print("FAIL", f)
sys.exit(1 if FAILS else 0)
