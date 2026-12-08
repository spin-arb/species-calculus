"""Functorial composition F □ G (bll-2013 Def. 2.40, p. 55), realised.

Adds to the species expressions of ../type-generation/typegen.py and the
fixed-point ranking of ../fixed-structure-ranking/fixrank.py (both loaded
unchanged) one operation, FComp(F, G):

  labelled:  count, enum, transport, unrank, rank      (F on the set G[U],
             G[U] listed in G's natural labelled rank order)
  fixed:     fixrank.fix_count(F□G, lam) = fix_count(F, induced(G, lam)),
             induced(G, lam) the cycle type of G[sigma] from (2.28);
             fixrank.fix_unrank(F□G, U, sig, r) = F's natural ranking at the
             permutation G[sig] of the list G[U]
  types:     fixrank.type_unrank / random_type then work unchanged, so every
             isomorphism type of F□G is hit by exactly n! values of R.

fixrank dispatches counting and unranking through its module-level functions
_fc and _fu; install() wraps them so that FComp is handled first and every
other operation falls through to fixrank's own rules.  Standard library only.
"""
import os, sys
from math import factorial
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "type-generation"))
sys.path.insert(0, os.path.join(HERE, "..", "fixed-structure-ranking"))
import typegen as T
import fixrank as FR
from typegen import lk

MUT = set()        # deliberately wrong rules, switched on by the witness only

# ------------------------------------------------------------------ arithmetic
def mobius(n):
    m, p, r = n, 2, 1
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            r = -r
        p += 1
    return -r if m > 1 else r

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def power_type(lam, d):
    """Cycle type of sigma^d for sigma of cycle type lam: an l-cycle splits into
    gcd(l, d) cycles of length l / gcd(l, d)."""
    from math import gcd
    out = []
    for l in lam:
        g = gcd(l, d)
        out += [l // g] * g
    return FR.norm(out)

def induced(G, lam):
    """Cycle type of G[sigma] on G[n], sigma of type lam: (2.28),
    (G[sigma])_k = (1/k) sum_{d|k} mu(k/d) fix G[sigma^d]."""
    lam = FR.norm(lam)
    memo = G.__dict__.setdefault("_induced", {})
    if lam in memo: return memo[lam]
    g = G.count(sum(lam))
    if "induced-identity" in MUT:            # G[sigma] read as the identity
        memo[lam] = (1,) * g
        return memo[lam]
    out, covered, k = [], 0, 0
    while covered < g and k < g:
        k += 1
        if "mobius-swapped" in MUT:          # mu(d) in place of mu(k/d)
            s = sum(mobius(d) * FR.fix_count(G, power_type(lam, d)) for d in divisors(k))
            ck = max(0, min(s // k, (g - covered) // k))
        else:
            s = sum(mobius(k // d) * FR.fix_count(G, power_type(lam, d)) for d in divisors(k))
            assert s % k == 0, (lam, k, s)
            ck = s // k
        out += [k] * ck
        covered += k * ck
    assert covered == g, (lam, covered, g)
    memo[lam] = FR.norm(out)
    return memo[lam]

# ------------------------------------------------------------------ the operation
class LazyMap:
    """The bijection G[sig] : G[U] -> G[V] as a mapping, computed on demand."""
    __slots__ = ("G", "sig", "memo")
    def __init__(self, G, sig): self.G, self.sig, self.memo = G, sig, {}
    def __getitem__(self, g):
        if g not in self.memo: self.memo[g] = self.G.transport(g, self.sig)
        return self.memo[g]

class FComp(T.Species):
    """F □ G: an F-structure on the set G[U] of all G-structures on U.

    A structure is ("□", U, f) with U the sorted label set: the underlying set
    cannot be read off f when G[U] is empty (e.g. ℘^[2] on one point), and
    substitution needs supports."""
    def __init__(self, F, G):
        super().__init__(); self.F, self.G = F, G
    def glist(self, lab):
        """G[lab] in G's natural labelled rank order (the reference listing)."""
        lab = tuple(lab)
        gs = [self.G.unrank(lab, i) for i in range(self.G.count(len(lab)))]
        if "glist-by-label" in MUT: gs = sorted(gs, key=lk)
        return tuple(gs)
    def _cnt(self, n): return self.F.count(self.G.count(n))
    def enum(self, U): return [("□", T.srt(U), f) for f in self.F.enum(self.glist(U))]
    def support(self, s): return frozenset(s[1])
    def transport(self, s, sig):
        return ("□", T.srt(sig[x] for x in s[1]), self.F.transport(s[2], LazyMap(self.G, sig)))
    def unrank(self, lab, r): return ("□", T.srt(lab), self.F.unrank(self.glist(lab), r))
    def rank(self, lab, s): return self.F.rank(self.glist(lab), s[2])
    def _typ(self, n): raise NotImplementedError   # type listing with Aut: not realised (record §6)

class Pset(T.Prod):
    """℘ = E·E (bll-2013 (2.27)), structures and labelled ranking exactly those of
    typegen's E·E; only the fixed-point count and ranking are specialised:
    a sigma-fixed subset is a union of cycles of sigma, so fix ℘[lam] = 2^len(lam)
    (p. 58), ranked by the bits of r over the cycles in U-order (natural)."""
    def __init__(self): super().__init__(T.E, T.E)

def pset(generic=False):
    """℘; generic=True gives typegen's plain E·E, ranked by fixrank's product rule."""
    return T.E * T.E if generic else Pset()

def pset_k(k):
    """℘^[k] = E_k·E: k-subsets."""
    return T.E_(k) * T.E

def epoint():
    """E^• = X·E, pointed sets: the neutral element of □ (p. 56)."""
    return T.X * T.E

# ------------------------------------------------------------------ fixed points
_fc0, _fu0 = FR._fc, FR._fu

def _fc(F, lam):
    if isinstance(F, Pset):
        return 2 ** len(lam)
    if isinstance(F, FComp):
        return FR.fix_count(F.F, induced(F.G, lam))
    return _fc0(F, lam)

def induced_perm(Fc, U, sig):
    """The reference listing G[U] and the permutation G[sig] of it, as a dict."""
    gs = Fc.glist(U)
    return gs, {g: Fc.G.transport(g, sig) for g in gs}

def _fu(F, U, sig, r):
    if isinstance(F, Pset):
        A = []
        for i, c in enumerate(FR.cycles_of(U, sig)):
            if r >> i & 1: A += c
        B = [x for x in U if x not in set(A)]
        return (".", T.E.unrank(tuple(A), 0), T.E.unrank(tuple(B), 0))
    if isinstance(F, FComp):
        gs, gsig = induced_perm(F, U, sig)
        return ("□", T.srt(U), _fu(F.F, gs, gsig, r))
    return _fu0(F, U, sig, r)

def install():
    FR._fc, FR._fu = _fc, _fu

install()

# ------------------------------------------------------------------ cycle types directly
def cycle_type_of(perm, dom):
    seen, out = set(), []
    for x in dom:
        if x in seen: continue
        l, y = 0, x
        while y not in seen:
            seen.add(y); l += 1; y = perm[y]
        out.append(l)
    return FR.norm(out)

def direct_induced(G, lam):
    """Cycle type of G[sigma] computed on the enumerated G[n] (the oracle for F3)."""
    n = sum(lam)
    sig = FR.std_perm(lam)
    U = tuple(range(n))
    gs = G.enum(U)
    return cycle_type_of({g: G.transport(g, sig) for g in gs}, gs)
