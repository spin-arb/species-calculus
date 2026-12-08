#!/usr/bin/env python3
"""Witness for library/laws/cartesian-exponential.md.

Species are given degree by degree as explicit S_n-sets: a list of structures on
[n] = {0..n-1} and a transport act(sigma, s), sigma a tuple with sigma[i] the image of i.
G^F[n] is built literally as all functions F[n] -> G[n] (tuples of G-indices over the
F-structure list), transported by conjugation. Every series value is compared with a
count made on explicit structures, never with the formula under test.
"""
import itertools, math, random, sys
from collections import Counter

random.seed(20261208)
CHECKS = Counter()
FAIL = []
COVER = {}

def ok(cond, tag, msg=""):
    CHECKS[tag] += 1
    if not cond:
        FAIL.append((tag, msg))

def perms(n): return list(itertools.permutations(range(n)))
def compose(a, b): return tuple(a[b[i]] for i in range(len(b)))   # (a∘b)(i)=a(b(i))
def inverse(a):
    r = [0]*len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def gens(n):
    if n < 2: return []
    t = list(range(n)); t[0], t[1] = 1, 0
    c = tuple(list(range(1, n)) + [0])
    return [tuple(t), c]
def cycle_type(p):
    seen, ct = set(), Counter()
    for i in range(len(p)):
        if i in seen: continue
        l, j = 0, i
        while j not in seen:
            seen.add(j); j = p[j]; l += 1
        ct[l] += 1
    return ct
def mobius(n):
    r, m, p = 1, n, 2
    while p*p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            r = -r
        p += 1
    if m > 1: r = -r
    return r

class Sp:
    """A species truncated to degrees 0..N: structs(n) -> list, act(n, sigma, s) -> s."""
    def __init__(self, name, structs, act):
        self.name, self._s, self._a, self._cache = name, structs, act, {}
    def S(self, n):
        if n not in self._cache:
            L = list(self._s(n))
            self._cache[n] = (L, {s: i for i, s in enumerate(L)})
        return self._cache[n][0]
    def idx(self, n, s): self.S(n); return self._cache[n][1][s]
    def act(self, n, sig, s): return self._a(n, sig, s)
    def perm(self, n, sig):
        """G[sigma] as a permutation of indices of S(n)."""
        L = self.S(n)
        return tuple(self.idx(n, self.act(n, sig, s)) for s in L)

triv = lambda n, sig, s: s
def kE(k): return Sp(f"{k}E", lambda n: range(k), triv)
E = kE(1)
Zero = kE(0)
One = Sp("1", lambda n: [0] if n == 0 else [], triv)
X = Sp("X", lambda n: [0] if n == 1 else [], triv)
def Ek(k): return Sp(f"E{k}", lambda n: [0] if n == k else [], triv)
Ept = Sp("E•", lambda n: range(n), lambda n, sig, u: sig[u])
L = Sp("L", lambda n: perms(n), lambda n, sig, w: tuple(sig[x] for x in w))
Sperm = Sp("S", lambda n: perms(n), lambda n, sig, p: compose(compose(sig, p), inverse(sig)))
End = Sp("End", lambda n: itertools.product(range(n), repeat=n),
         lambda n, sig, f: compose(compose(sig, f), inverse(sig)) if n else f)
Pow = Sp("℘", lambda n: [frozenset(c) for k in range(n+1) for c in itertools.combinations(range(n), k)],
         lambda n, sig, B: frozenset(sig[x] for x in B))
Pow2 = Sp("℘[2]", lambda n: [frozenset(c) for c in itertools.combinations(range(n), 2)],
          lambda n, sig, B: frozenset(sig[x] for x in B))
EE = Sp("E·E", lambda n: [frozenset(c) for k in range(n+1) for c in itertools.combinations(range(n), k)],
        lambda n, sig, B: frozenset(sig[x] for x in B))   # first block B, second its complement
def canon_cycle(c):
    m = c.index(min(c)); return c[m:] + c[:m]
C = Sp("C", lambda n: [canon_cycle((0,)+p) for p in itertools.permutations(range(1, n))] if n else [],
       lambda n, sig, c: canon_cycle(tuple(sig[x] for x in c)))
EptxEpt = Sp("E•×E•", lambda n: [(a, b) for a in range(n) for b in range(n)],
             lambda n, sig, ab: (sig[ab[0]], sig[ab[1]]))
# Twins (library/laws/derivative-as-restriction.md §2): A = X^3 + 2E3, B = 2X·E2 + C3, Z_A = Z_B
A = Sp("A", lambda n: ([("L", w) for w in perms(3)] + [("E", 0), ("E", 1)]) if n == 3 else [],
       lambda n, sig, s: ("L", tuple(sig[x] for x in s[1])) if s[0] == "L" else s)
B = Sp("B", lambda n: ([("P", i, u) for i in range(2) for u in range(3)] +
                       [("C", c) for c in [(0, 1, 2), (0, 2, 1)]]) if n == 3 else [],
       lambda n, sig, s: ("P", s[1], sig[s[2]]) if s[0] == "P" else ("C", canon_cycle(tuple(sig[x] for x in s[1]))))
X2 = Sp("X²", lambda n: perms(2) if n == 2 else [], lambda n, sig, w: tuple(sig[x] for x in w))
E2 = Ek(2)

def Sum(F, G):
    return Sp(f"({F.name}+{G.name})", lambda n: [(0, s) for s in F.S(n)] + [(1, t) for t in G.S(n)],
              lambda n, sig, p: (0, F.act(n, sig, p[1])) if p[0] == 0 else (1, G.act(n, sig, p[1])))
def Cart(F, G):
    return Sp(f"({F.name}×{G.name})", lambda n: [(s, t) for s in F.S(n) for t in G.S(n)],
              lambda n, sig, p: (F.act(n, sig, p[0]), G.act(n, sig, p[1])))
def Prod(F, G):
    def st(n):
        out = []
        for k in range(n+1):
            for Bc in itertools.combinations(range(n), k):
                Cc = tuple(x for x in range(n) if x not in Bc)
                for s in F.S(k):
                    for t in G.S(n-k):
                        out.append((Bc, s, Cc, t))
        return out
    def ac(n, sig, p):
        Bc, s, Cc, t = p
        nb = tuple(sorted(sig[x] for x in Bc)); nc = tuple(sorted(sig[x] for x in Cc))
        # induced bijections between canonical labellings
        sb = tuple(nb.index(sig[Bc[i]]) for i in range(len(Bc)))
        sc = tuple(nc.index(sig[Cc[i]]) for i in range(len(Cc)))
        return (nb, F.act(len(Bc), sb, s), nc, G.act(len(Cc), sc, t))
    return Sp(f"({F.name}·{G.name})", st, ac)

def Exp(G, F, cap=60000):
    """G^F: functions F[n] -> G[n] as tuples phi with phi[i] = index in G.S(n) of the image of F.S(n)[i]."""
    def st(n):
        f, g = len(F.S(n)), len(G.S(n))
        if g ** f > cap: raise OverflowError
        return list(itertools.product(range(g), repeat=f))
    def ac(n, sig, phi):
        pf = F.perm(n, inverse(sig)); pg = G.perm(n, sig)
        return tuple(pg[phi[pf[i]]] for i in range(len(phi)))   # (σφ)(t) = G[σ] φ(F[σ⁻¹] t)
    return Sp(f"{G.name}^{F.name}", st, ac)

def Fcomp(G, H):
    """Functorial composite G□H, with H[n] identified with [m] by its listing."""
    def st(n): return G.S(len(H.S(n)))
    def ac(n, sig, s): return G.act(len(H.S(n)), H.perm(n, sig), s)
    return Sp(f"{G.name}□{H.name}", st, ac)

def Der(F):
    """F′[n] = F[n+1], S_n acting on the first n points, the new point n fixed."""
    return Sp(F.name + "′", lambda n: F.S(n+1), lambda n, sig, s: F.act(n+1, tuple(sig) + (n,), s))

def fix(F, n, sig): return sum(1 for s in F.S(n) if F.act(n, sig, s) == s)
def orbits(F, n):
    Lst = F.S(n); par = list(range(len(Lst)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for g in gens(n):
        p = F.perm(n, g)
        for i, j in enumerate(p): par[find(i)] = find(j)
    return len({find(i) for i in range(len(Lst))})
def power(sig, k):
    r = tuple(range(len(sig)))
    for _ in range(k): r = compose(sig, r)
    return r

# ---------------------------------------------------------------- §1 transport
def sec1_transport(pairs, N):
    for G, F in pairs:
        H = Exp(G, F)
        for n in range(N+1):
            try: S = H.S(n)
            except OverflowError: continue
            ok(len(S) == len(G.S(n)) ** len(F.S(n)), "sec1_card", f"{H.name} {n}")
            ok(len(set(S)) == len(S), "sec1_card")
            P = perms(n)
            sample = S if len(S) <= 300 else random.sample(S, 300)
            for phi in sample:
                ok(H.act(n, tuple(range(n)), phi) == phi, "sec1_identity", H.name)
                for _ in range(3 if n > 1 else 1):
                    a, b = random.choice(P), random.choice(P)
                    ok(H.act(n, compose(a, b), phi) == H.act(n, a, H.act(n, b, phi)), "sec1_functor", H.name)
                    ok(H.act(n, a, phi) in H._cache[n][1], "sec1_closed", H.name)

# ---------------------------------------------------------------- §2 adjunction
def equivariant_maps(Asp, Bsp, n, limit=None):
    """All S_n-equivariant maps A[n] -> B[n], as tuples of B-indices (orbit-representative construction)."""
    LA = Asp.S(n); gp = [Asp.perm(n, g) for g in gens(n)]; gq = [Bsp.perm(n, g) for g in gens(n)]
    # orbit reps with BFS words to every element
    rep_of, word = {}, {}
    reps = []
    for i in range(len(LA)):
        if i in rep_of: continue
        reps.append(i); rep_of[i] = i; word[i] = []; frontier = [i]
        while frontier:
            nxt = []
            for x in frontier:
                for k, p in enumerate(gp):
                    y = p[x]
                    if y not in rep_of: rep_of[y] = i; word[y] = word[x] + [k]; nxt.append(y)
            frontier = nxt
    allp = perms(n)
    stabs = {r: [s for s in allp if Asp.perm(n, s)[r] == r] for r in reps}
    choices = [[b for b in range(len(Bsp.S(n))) if all(Bsp.perm(n, s)[b] == b for s in stabs[r])] for r in reps]
    count = math.prod(len(c) for c in choices)
    out = []
    if limit is None or count <= limit:
        for ch in itertools.product(*choices):
            img = dict(zip(reps, ch)); m = []
            for x in range(len(LA)):
                b = img[rep_of[x]]
                for k in word[x]: b = gq[k][b]
                m.append(b)
            out.append(tuple(m))
    return count, out

def is_equivariant(Asp, Bsp, n, m):
    for g in gens(n):
        pa, pb = Asp.perm(n, g), Bsp.perm(n, g)
        if any(m[pa[i]] != pb[m[i]] for i in range(len(m))): return False
    return True

def sec2_adjunction(triples, N):
    for H, F, G in triples:
        HF, GF = Cart(H, F), Exp(G, F)
        for n in range(N+1):
            try: GF.S(n)
            except OverflowError: continue
            c1, maps1 = equivariant_maps(HF, G, n, limit=4000)
            c2, maps2 = equivariant_maps(H, GF, n, limit=4000)
            ok(c1 == c2, "sec2_hom_count", f"{H.name},{F.name},{G.name},{n}: {c1} vs {c2}")
            # curry every equivariant h: H×F -> G and check equivariance, evaluation, round trip
            LH, LF = H.S(n), F.S(n)
            for h in maps1[:400]:
                lam = tuple(GF.idx(n, tuple(h[HF.idx(n, (x, t))] for t in LF)) for x in LH)
                ok(is_equivariant(H, GF, n, lam), "sec2_curry_equivariant")
                back = tuple(GF.S(n)[lam[LH.index(x)]][LF.index(t)] for (x, t) in HF.S(n))
                ok(back == h, "sec2_eval_roundtrip")
            for k in maps2[:400]:
                un = tuple(GF.S(n)[k[LH.index(x)]][LF.index(t)] for (x, t) in HF.S(n))
                ok(is_equivariant(HF, G, n, un), "sec2_uncurry_equivariant")
        # evaluation ev: G^F × F -> G is equivariant
        for n in range(N+1):
            try: GF.S(n)
            except OverflowError: continue
            P = Cart(GF, F)
            if len(P.S(n)) > 200000: continue
            ev = tuple(phi[F.idx(n, t)] for (phi, t) in P.S(n))
            ok(is_equivariant(P, G, n, ev), "sec2_eval_natural", f"{GF.name} {n}")

# ---------------------------------------------------------------- §3 natural isomorphisms
def check_iso(Ssp, Tsp, fwd, n, tag, inv=None):
    """fwd: structure of S -> structure of T. Check bijection and naturality on all of S_n (or generators)."""
    LS, LT = Ssp.S(n), Tsp.S(n)
    img = [fwd(s) for s in LS]
    ok(len(LS) == len(LT), tag + "_card", f"n={n} {len(LS)} vs {len(LT)}")
    ok(all(t in Tsp._cache[n][1] for t in img), tag + "_image", f"n={n}")
    ok(len(set(img)) == len(img), tag + "_injective", f"n={n}")
    for g in (perms(n) if n <= 3 else gens(n)):
        for s in (LS if len(LS) <= 400 else random.sample(LS, 400)):
            ok(fwd(Ssp.act(n, g, s)) == Tsp.act(n, g, fwd(s)), tag + "_natural", f"n={n}")
    if inv is not None:
        for s in LS[:2000]: ok(inv(fwd(s)) == s, tag + "_inverse")

def sec3_laws(N):
    # G^E ≅ G
    for G in [L, C, Pow, Ept, kE(3), Sperm]:
        GE = Exp(G, E)
        for n in range(N+1):
            check_iso(GE, G, lambda phi, n=n, G=G: G.S(n)[phi[0]], n, "sec3_G^E", inv=lambda g, n=n, G=G: (G.idx(n, g),))
    # E^F ≅ E and G^0 ≅ E: exactly one structure, fixed
    for F in [L, Pow, C, Ept]:
        for n in range(N+1):
            ok(len(Exp(E, F).S(n)) == 1, "sec3_E^F")
    for G in [L, Pow, C, Zero]:
        for n in range(N+1):
            ok(len(Exp(G, Zero).S(n)) == 1, "sec3_G^0")
    # 1^F: one structure exactly where F[n] = ∅; 0^F likewise
    for F in [X, Ek(2), Ept]:
        for n in range(N+1):
            ok(len(Exp(Zero, F).S(n)) == (1 if not F.S(n) else 0), "sec3_0^F")
    # G^{F+H} ≅ G^F × G^H
    for G, F, H in [(kE(2), Ept, X), (Ept, Ek(2), Ept), (C, Ek(2), E), (L, X, Ept), (Pow, Ept, E)]:
        S_, T_ = Exp(G, Sum(F, H)), Cart(Exp(G, F), Exp(G, H))
        for n in range(N+1):
            try: S_.S(n); T_.S(n)
            except OverflowError: continue
            nf = len(F.S(n))
            check_iso(S_, T_, lambda phi, nf=nf: (phi[:nf], phi[nf:]), n, "sec3_sum_exponent")
    # (G×K)^F ≅ G^F × K^F
    for G, K, F in [(kE(2), Ept, Ept), (C, Ept, E), (Ept, Ept, Ek(2)), (L, kE(2), X)]:
        GK = Cart(G, K); S_, T_ = Exp(GK, F), Cart(Exp(G, F), Exp(K, F))
        for n in range(N+1):
            try: S_.S(n); T_.S(n)
            except OverflowError: continue
            LGK = GK.S(n); LG, LK = G.S(n), K.S(n)
            check_iso(S_, T_, lambda phi, LGK=LGK, LG=LG, LK=LK:
                      (tuple(LG.index(LGK[i][0]) for i in phi), tuple(LK.index(LGK[i][1]) for i in phi)), n, "sec3_cart_base")
    # (G^F)^H ≅ G^{F×H}
    for G, F, H in [(kE(2), Ept, Ept), (Ept, Ept, E), (kE(2), E, Ept), (Ept, X, Ept), (kE(2), Ek(2), Ept)]:
        GF = Exp(G, F); S_, FH = Exp(GF, H), Cart(F, H); T_ = Exp(G, FH)
        for n in range(N+1):
            try: S_.S(n); T_.S(n)
            except OverflowError: continue
            LF, LH, LFH, LGF = F.S(n), H.S(n), FH.S(n), GF.S(n)
            check_iso(S_, T_, lambda Phi, LF=LF, LH=LH, LFH=LFH, LGF=LGF:
                      tuple(LGF[Phi[LH.index(h)]][LF.index(t)] for (t, h) in LFH), n, "sec3_curry_exponent")
    # G^{F·H} ≇ G^F·G^H and (G·K)^F ≇ G^F·K^F in general: cardinality counterexamples
    G2 = kE(2)
    a = [len(Exp(G2, Prod(Ept, Ept)).S(n)) for n in range(4)]
    b = [len(Prod(Exp(G2, Ept), Exp(G2, Ept)).S(n)) for n in range(4)]
    ok(a != b, "sec3_no_product_exponent_law", f"{a} {b}")
    CHECKS["info"] += 0
    print("  2E^(E•·E•) cardinalities", a, " (2E^E•)·(2E^E•)", b)
    a = [len(Exp(Prod(E, E), Ept).S(n)) for n in range(4)]
    b = [len(Prod(Exp(E, Ept), Exp(E, Ept)).S(n)) for n in range(4)]
    ok(a != b, "sec3_no_product_base_law", f"{a} {b}")
    print("  (E·E)^E• cardinalities", a, " E^E•·E^E•", b)

def sec4_examples(N):
    # End ≅ E•^E•, identity on functions U -> U
    S_ = Exp(Ept, Ept)
    for n in range(N+1):
        check_iso(End, S_, lambda f: tuple(f), n, "sec4_End")
    # ℘ ≅ (2E)^E• and E·E ≅ (2E)^E• (characteristic function of the first block)
    T_ = Exp(kE(2), Ept)
    for n in range(N+1):
        check_iso(Pow, T_, lambda Bs, n=n: tuple(1 if u in Bs else 0 for u in range(n)), n, "sec4_Pow")
    # E^k ≅ (kE)^E•: k-tuples of disjoint blocks covering U, i.e. colourings by [k]
    E3 = Prod(E, Prod(E, E))
    T3 = Exp(kE(3), Ept)
    def col(p, n):
        B1, _, rest, (B2, _, B3, _) = p
        c = [None]*n
        for u in B1: c[u] = 0
        for i in B2: c[rest[i]] = 1
        for i in B3: c[rest[i]] = 2
        return tuple(c)
    for n in range(min(N, 5)+1):
        check_iso(E3, T3, lambda p, n=n: col(p, n), n, "sec4_E^3")
    # (2E)^F ≅ ℘□F, characteristic functions of subsets of F[U]
    for F in [Ept, Pow2, L, C, EptxEpt, A, B]:
        S_, T_ = Fcomp(Pow, F), Exp(kE(2), F)
        for n in range(N+1):
            try: S_.S(len(F.S(n))) if False else None; T_.S(n)
            except OverflowError: continue
            m = len(F.S(n))
            check_iso(S_, T_, lambda Bs, m=m: tuple(1 if i in Bs else 0 for i in range(m)), n, "sec4_PowFcomp")
    # simple graphs ℘□℘[2] = (2E)^℘[2]; digraphs with loops ℘□(E•×E•) = (2E)^(E•×E•)  (covered above)
    # constant base: (kE)^F ≅ E^k □ F: colourings of F-structures
    for F in [Ept, Pow2, C]:
        S_, T_ = Fcomp(E3, F), Exp(kE(3), F)
        for n in range(N+1):
            try: T_.S(n)
            except OverflowError: continue
            m = len(F.S(n))
            check_iso(S_, T_, lambda p, m=m: col(p, m), n, "sec4_kE")

def sec5_other_ops(N):
    # (G^F)□H = (G□H)^(F□H): same structures, same transport
    for G, F, H in [(Ept, Ept, Pow2), (kE(2), Ept, Ept), (Ept, kE(2), C), (L, X, Ept), (kE(2), Pow2, Ept)]:
        S_, T_ = Fcomp(Exp(G, F), H), Exp(Fcomp(G, H), Fcomp(F, H))
        for n in range(N+1):
            try: S_.S(n); T_.S(n)
            except OverflowError: continue
            ok(S_.S(n) == T_.S(n), "sec5_fcomp_sets")
            for g in perms(n) if n <= 3 else gens(n):
                for s in S_.S(n)[:500]:
                    ok(S_.act(n, g, s) == T_.act(n, g, s), "sec5_fcomp_transport")
    # (G^F)′ = (G′)^(F′): same structures, same transport
    for G, F in [(Ept, Ept), (kE(2), Pow2), (L, X), (kE(2), C), (C, Ept)]:
        S_, T_ = Der(Exp(G, F)), Exp(Der(G), Der(F))
        for n in range(N):
            try: S_.S(n); T_.S(n)
            except OverflowError: continue
            ok(S_.S(n) == T_.S(n), "sec5_derivative_sets")
            for g in perms(n):
                for s in S_.S(n)[:300]:
                    ok(S_.act(n, g, s) == T_.act(n, g, s), "sec5_derivative_transport")
    # (G^F)□E• ≅ G^F (E• is the □-unit, bll-2013 p. 56): checked through the composite law above with H=E•
    # restriction: G_A^{F_A} = (G^F)_A + E_{not A}
    for G, F in [(Ept, Ept), (kE(2), Pow2), (L, C)]:
        Aset = {1, 3}
        GA = Sp(G.name + "_A", lambda n, G=G: G.S(n) if n in Aset else [], G._a)
        FA = Sp(F.name + "_A", lambda n, F=F: F.S(n) if n in Aset else [], F._a)
        for n in range(N+1):
            try: c = len(Exp(GA, FA).S(n)); d = len(Exp(G, F).S(n))
            except OverflowError: continue
            ok(c == (d if n in Aset else 1), "sec5_restriction")
            if n not in Aset: ok(fix(Exp(GA, FA), n, tuple(range(n))) == 1, "sec5_restriction")

# ---------------------------------------------------------------- §6 series
def cyc_counts(F, n, sig):
    """Cycle counts c_k(F[sigma]) from fixed points of powers (Prop. 2.42)."""
    out = {}
    order = 1
    for k, v in cycle_type(sig).items(): order = order * k // math.gcd(order, k)
    m = len(F.S(n))
    for k in range(1, max(m, 1) + 1):
        c = sum(mobius(k // d) * fix(F, n, power(sig, d)) for d in range(1, k+1) if k % d == 0)
        assert c % k == 0
        if c: out[k] = c // k
    return out

def formula_fix(G, F, n, sig, mutate=None):
    cc = cyc_counts(F, n, sig)
    if mutate == "fix_only":    # fix_G(σ)^{|F|}: ignores how F[σ] cycles
        return fix(G, n, sig) ** len(F.S(n))
    if mutate == "fixF_exponent":   # fix_G(σ)^{fix_F(σ)}: only fixed F-structures
        return fix(G, n, sig) ** fix(F, n, sig)
    return math.prod(fix(G, n, power(sig, k)) ** c for k, c in cc.items())

def sec6_series(pairs, N):
    mut_detect = Counter()
    for G, F in pairs:
        H = Exp(G, F)
        for n in range(N+1):
            try: H.S(n)
            except OverflowError: continue
            by_type = {}
            for sig in perms(n):
                direct = fix(H, n, sig)
                ok(direct == formula_fix(G, F, n, sig), "sec6_fix_formula", f"{H.name} n={n} {sig}")
                for m in ("fix_only", "fixF_exponent"):
                    if direct != formula_fix(G, F, n, sig, m): mut_detect[(m, H.name)] = 1
                key = tuple(sorted(cycle_type(sig).items()))
                by_type.setdefault(key, set()).add(direct)
            # fix depends only on cycle type (Z is well defined)
            ok(all(len(v) == 1 for v in by_type.values()), "sec6_class_function")
            for sig in perms(n):
                ok(exp_marks(G, F, n, gen_closure(n, [sig])) == fix(H, n, sig), "sec6_exp_marks_vs_literal")
            ok(exp_marks(G, F, n, perms(n)) == marks(H, n, perms(n)), "sec6_exp_marks_vs_literal")
            COVER[(H.name, n)] = len(H.S(n))
            # Burnside: types = orbit count
            ok(sum(fix(H, n, s) for s in perms(n)) == math.factorial(n) * orbits(H, n), "sec6_types_burnside")
    for m in ("fix_only", "fixF_exponent"):
        k = sum(1 for (mm, _) in mut_detect if mm == m)
        ok(k > 0, "sec6_mutation_detected", m)
        print(f"  mutation {m}: exposed by {k} of {len(pairs)} pairs")

def marks(Ssp, n, subgroup):
    return sum(1 for s in Ssp.S(n) if all(Ssp.act(n, g, s) == s for g in subgroup))

def gen_closure(n, gs):
    K = {tuple(range(n))}; fr = list(K)
    while fr:
        nx = []
        for a in fr:
            for g in gs:
                b = compose(g, a)
                if b not in K: K.add(b); nx.append(b)
        fr = nx
    return sorted(K)

def exp_marks(G, F, n, K):
    """|Fix_K(G^F[n])| counted without building G^F: K-equivariant maps F[n] -> G[n],
    one free choice in G[n]^{Stab_K(t)} per K-orbit of F[n] (explicit orbits and stabilisers)."""
    LF = F.S(n); seen = set(); total = 1
    for i, t in enumerate(LF):
        if i in seen: continue
        orb = {F.act(n, k, t) for k in K}
        seen |= {F.idx(n, u) for u in orb}
        stab = [k for k in K if F.act(n, k, t) == t]
        total *= sum(1 for g in G.S(n) if all(G.act(n, k, g) == g for k in stab))
    return total

def sec7_obstructions():
    # (a) type series of F does not determine that of G^F: X² and E2 both have one type in degree 2
    ok(orbits(X2, 2) == orbits(E2, 2) == 1, "sec7_types_F")
    t1, t2 = orbits(Exp(kE(2), X2), 2), orbits(Exp(kE(2), E2), 2)
    ok((t1, t2) == (3, 2), "sec7_types_F", f"{t1} {t2}")
    print(f"  types of (2E)^X² and (2E)^E2 in degree 2: {t1}, {t2}")
    # (b) type series of G does not determine: G = X², E2, F = E•
    t1, t2 = orbits(Exp(X2, Ept), 2), orbits(Exp(E2, Ept), 2)
    ok((t1, t2) == (3, 1), "sec7_types_G", f"{t1} {t2}")
    print(f"  types of (X²)^E• and (E2)^E• in degree 2: {t1}, {t2}")
    # (c) Z_A = Z_B (cycle-index twins) yet A^A ≇ A^B and B^A ≇ B^B: marks at S3 differ
    for sig in perms(3):
        ok(fix(A, 3, sig) == fix(B, 3, sig), "sec7_twins_Z")
    S3 = perms(3)
    res = {}
    for G in (A, B):
        for F in (A, B):
            res[(G.name, F.name)] = exp_marks(G, F, 3, S3)
            # Z equal: fixed points of each σ (cyclic subgroup <σ>) agree for F = A and F = B,
            # and agree with the cycle-index formula
            for sig in S3:
                K = gen_closure(3, [sig])
                v = exp_marks(G, F, 3, K)
                ok(v == exp_marks(G, A if F is B else B, 3, K), "sec7_twins_sameZ")
                ok(v == formula_fix(G, F, 3, sig), "sec7_twins_formula")
            c, _ = equivariant_maps(F, G, 3, limit=0)
            ok(c == res[(G.name, F.name)], "sec7_global_sections_are_nat", f"{c}")
    ok(res[("A", "A")] != res[("A", "B")] and res[("B", "A")] != res[("B", "B")], "sec7_twins_marks", str(res))
    print(f"  S3-fixed points (= natural maps F -> G) of G^F, keyed (G, F): {res}")
    # (d) subspecies of F <-> natural maps F -> 2E, 2^(types) in each degree
    for F in [L, C, Pow, Ept, Pow2, A, B, Sperm]:
        for n in range(5):
            c, _ = equivariant_maps(F, kE(2), n, limit=0)
            ok(c == 2 ** orbits(F, n), "sec7_subspecies")
    # (e) E is terminal: exactly one natural map F -> E in each degree
    for F in [L, C, Pow, A]:
        for n in range(4):
            c, _ = equivariant_maps(F, E, n, limit=0)
            ok(c == 1, "sec7_terminal")

if __name__ == "__main__":
    N = 4
    pairs = [(Ept, Ept), (kE(2), Ept), (kE(2), Pow2), (kE(3), Ept), (Ept, Pow2), (L, E), (C, Ept),
             (kE(2), C), (Ept, X), (Ept, Ek(2)), (kE(2), EptxEpt), (Pow, Ept), (Ept, C), (L, Ept), (kE(2), L),
             (A, A), (A, B), (B, A), (B, B), (Sperm, E), (One, Ept), (Zero, Ept), (Ept, Zero), (E, L)]
    print("sec1"); sec1_transport(pairs, N)
    print("sec2"); sec2_adjunction([(Ept, Ept, kE(2)), (kE(2), Ept, Ept), (Ept, Ek(2), Ept), (C, Ept, kE(2)),
                                     (Ept, X, Ept), (Pow2, E, Ept), (Ept, Ept, Ept), (A, kE(2), Ept), (L, Ept, kE(2))], 3)
    print("sec3"); sec3_laws(N)
    print("sec4"); sec4_examples(N)
    print("sec5"); sec5_other_ops(N)
    print("sec6"); sec6_series(pairs, N)
    print("sec7"); sec7_obstructions()
    print("  sec6 literal G^F degrees covered:", sorted(COVER))
    total = sum(CHECKS.values())
    for k in sorted(CHECKS): print(f"  {k}: {CHECKS[k]}")
    print(f"TOTAL {total} checks, {len(FAIL)} failures")
    for f in FAIL[:30]: print("  FAIL", f)
    sys.exit(1 if FAIL else 0)
