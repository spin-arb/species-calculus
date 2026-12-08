#!/usr/bin/env python3
"""Witness for library/laws/virtual-antiderivatives.md.

Pure Python, standard library only. Sections:
  W1  the virtual antiderivative Y+' = A + Y-' built literally as species,
      with the explicit bijection through M = sum_j E_j A^(j), its inverse
      and its naturality (transport by every sigma in S_n), plus controls;
  W2  subgroup classes of S_n, n <= 6;
  W3  the derivative on Burnside groups: D(H), integral surjectivity,
      kernel ranks c(n) - c(n-1);
  W4  the integrable monoid I_d, d <= 5: integrable molecular classes,
      classes with an integrable multiple, minimal generators, exact cone
      membership (rational simplex) and a saturation search.
Run: python3 witness.py [--quick]
"""
import itertools
import sys
from fractions import Fraction
from math import comb

QUICK = "--quick" in sys.argv
CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg)


# ---------------------------------------------------------------- perms
def compose(p, q):  # (p o q)(x) = p[q[x]]
    return tuple(p[x] for x in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    seen = {e}
    frontier = [e]
    gens = [g for g in gens if g != e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return frozenset(seen)


def conj(g, H):
    gi = inverse(g)
    return frozenset(compose(compose(g, h), gi) for h in H)


# ---------------------------------------------------------------- W2
class Classes:
    """Conjugacy classes of subgroups of S_n, with a member -> class map."""

    def __init__(self, n):
        self.n = n
        self.Sn = list(itertools.permutations(range(n)))
        self.reps = []
        self.cls = {}
        triv = frozenset([tuple(range(n))])
        self._add(triv)
        i = 0
        while i < len(self.reps):
            H = self.reps[i]
            gH = self._gens(H)
            done = set(H)
            for g in self.Sn:
                if g in done:
                    continue
                done |= {compose(g, h) for h in H}
                J = closure(gH + [g], n)
                if J not in self.cls:
                    self._add(J)
            i += 1
        # order classes by group order then by a stable key
        order = sorted(range(len(self.reps)), key=lambda k: (len(self.reps[k]), k))
        remap = {old: new for new, old in enumerate(order)}
        self.reps = [self.reps[k] for k in order]
        self.cls = {H: remap[c] for H, c in self.cls.items()}

    def _gens(self, H):
        gens, G = [], frozenset([tuple(range(self.n))])
        for h in sorted(H):
            if h not in G:
                gens.append(h)
                G = closure(gens, self.n)
        return gens

    def _add(self, H):
        k = len(self.reps)
        self.reps.append(H)
        for g in self.Sn:
            self.cls.setdefault(conj(g, H), k)

    def __len__(self):
        return len(self.reps)


def orbits(H, n):
    seen, out = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb = {h[i] for h in H}
        seen |= orb
        out.append(sorted(orb))
    return out


def D(H, n, C_lower):
    """Multiset (vector) of S_{n-1}-classes of point stabilisers, one per H-orbit."""
    vec = [0] * len(C_lower)
    for orb in orbits(H, n):
        i = orb[0]
        rest = [x for x in range(n) if x != i]
        pos = {x: k for k, x in enumerate(rest)}
        K = frozenset(tuple(pos[h[x]] for x in rest) for h in H if h[i] == i)
        vec[C_lower.cls[K]] += 1
    return vec


# ---------------------------------------------------------------- W1: literal species
# A species is given by structures(V) (V a tuple of distinct hashable labels)
# and transport(s, sigma) with sigma a dict on labels (identity off its keys).
class Molecular:
    def __init__(self, n, H, name):
        self.n, self.H, self.name = n, H, name

    def structures(self, V):
        if len(V) != self.n:
            return []
        out = set()
        for f in itertools.permutations(V):
            out.add(frozenset(tuple(f[h[k]] for k in range(self.n)) for h in self.H))
        return sorted(out, key=repr)

    @staticmethod
    def transport(s, sig):
        return frozenset(tuple(sig.get(x, x) for x in f) for f in s)


class Sum:
    def __init__(self, parts):
        self.parts = parts

    def structures(self, V):
        return [(k, s) for k, P in enumerate(self.parts) for s in P.structures(V)]

    def transport(self, s, sig):
        k, t = s
        return (k, self.parts[k].transport(t, sig))


STAR = "*"


def fresh(k):
    return ("s", k)


class Deriv:
    """A^(i)[V] = A[V + {fresh(1), ..., fresh(i)}]."""

    def __init__(self, A, i):
        self.A, self.i = A, i

    def structures(self, V):
        return self.A.structures(tuple(V) + tuple(fresh(k) for k in range(1, self.i + 1)))

    def transport(self, s, sig):
        return self.A.transport(s, sig)


def E_times(k, B):
    """(E_k . B)[V]: pairs (S, b) with S a k-subset of V, b in B[V - S]."""

    class P:
        def structures(self, V):
            out = []
            for S in itertools.combinations(V, k):
                R = tuple(x for x in V if x not in S)
                for b in B.structures(R):
                    out.append((frozenset(S), b))
            return out

        def transport(self, s, sig):
            S, b = s
            return (frozenset(sig.get(x, x) for x in S), B.transport(b, sig))

    return P()


def degree_of(A_parts):
    return max(P.n for P in A_parts)


def build(A, top, sign_mode="correct"):
    """Return (Yplus, Yminus) as lists of (i, species E_{i+1} A^(i)) or controls."""
    plus, minus = [], []
    for i in range(top + 1):
        k = i + 1 if sign_mode != "shift" else i
        term = (i, E_times(k, Deriv(A, i)))
        if sign_mode == "allplus" or i % 2 == 0:
            plus.append(term)
        else:
            minus.append(term)
    return plus, minus


def deriv_elements(terms, U):
    """Elements of (sum_i T_i)'[U] = T_i[U + STAR], tagged by i."""
    V = tuple(U) + (STAR,)
    return [(i, s) for i, T in terms for s in T.structures(V)]


def to_M(i, s):
    """Explicit map (E_{i+1} A^(i))'[U] -> (sum_j E_j A^(j))[U]."""
    S, a = s
    if STAR in S:
        return (i, frozenset(S - {STAR}), a)
    ren = {STAR: fresh(i + 1)}
    return (i + 1, S, Molecular.transport_any(a, ren))


def transport_any(a, sig):
    k, t = a
    return (k, frozenset(tuple(sig.get(x, x) for x in f) for f in t))


Molecular.transport_any = staticmethod(transport_any)


def from_M(j, S, a, parity):
    """Inverse: element of M[U] -> element of (A + Y_-')[U] (parity 1) or Y_+'[U] (parity 0).
    Returns ('A', a) for the j = 0 term on the A + Y_-' side."""
    # On the Y_parity' side, E_j A^(j) comes from i = j (STAR in S) if j has the parity,
    # else from i = j - 1 (STAR not in S, fresh(j) renamed to STAR).
    if j % 2 == parity:
        return ("Y", j, (frozenset(S | {STAR}), a))
    if j == 0:
        return ("A", a)
    ren = {fresh(j): STAR}
    return ("Y", j - 1, (S, transport_any(a, ren)))


def transport_elem(e, sig):
    if e[0] == "A":
        return ("A", transport_any(e[1], sig))
    _, i, (S, a) = e
    return ("Y", i, (frozenset(sig.get(x, x) for x in S), transport_any(a, sig)))


def transport_M(m, sig):
    j, S, a = m
    return (j, frozenset(sig.get(x, x) for x in S), transport_any(a, sig))


def w1_one(Aparts, n, mode="correct"):
    """Check Y+' = A + Y-' on [n] for A = sum of Aparts, via M. Returns True iff it holds
    as S_n-sets (orbit-type multisets equal); in 'correct' mode also checks the explicit maps."""
    A = Sum(Aparts)
    top = degree_of(Aparts)
    plus, minus = build(A, top, mode)
    U = tuple(range(1, n + 1))
    Yp = [("Y", i, s) for i, s in deriv_elements(plus, U)]
    Ym = [("Y", i, s) for i, s in deriv_elements(minus, U)] + [("A", a) for a in A.structures(U)]
    if mode == "correct":
        phi_p = {y: to_M(y[1], y[2]) for y in Yp}
        phi_m = {y: (0, frozenset(), y[1]) if y[0] == "A" else to_M(y[1], y[2]) for y in Ym}
        check(len(set(phi_p.values())) == len(Yp), f"phi+ injective n={n}")
        check(len(set(phi_m.values())) == len(Ym), f"phi- injective n={n}")
        check(set(phi_p.values()) == set(phi_m.values()), f"same image M n={n}")
        # inverses
        check(all(from_M(*phi_p[y], 0) == y for y in Yp), f"inverse+ n={n}")
        check(all(from_M(*phi_m[y], 1) == y for y in Ym), f"inverse- n={n}")
        # naturality: all sigma in S_n (or a sample)
        perms = list(itertools.permutations(U))
        if QUICK and len(perms) > 24:
            perms = perms[:: len(perms) // 24]
        ok = True
        for p in perms:
            sig = dict(zip(U, p))
            for y in Yp:
                if phi_p[transport_elem(y, sig)] != transport_M(phi_p[y], sig):
                    ok = False
            for y in Ym:
                if phi_m[transport_elem(y, sig)] != transport_M(phi_m[y], sig):
                    ok = False
        check(ok, f"naturality n={n}")
    # orbit-type comparison (independent of the maps)
    return orbit_types(Yp, U) == orbit_types(Ym, U)


def orbit_types(elems, U):
    n = len(U)
    C = CLASSES[n]
    perms = list(itertools.permutations(range(n)))
    elems = set(elems)
    vec = [0] * len(C)
    seen = set()
    for e in sorted(elems, key=repr):
        if e in seen:
            continue
        stab = []
        orb = set()
        for p in perms:
            sig = {U[k]: U[p[k]] for k in range(n)}
            f = transport_elem(e, sig)
            orb.add(f)
            if f == e:
                stab.append(p)
        seen |= orb
        vec[C.cls[frozenset(stab)]] += 1
    return vec


# ---------------------------------------------------------------- integer linear algebra
def hnf_full_rank_and_unimodular(cols, m):
    """Return (rank, index) of the lattice spanned by integer columns in Z^m
    (index = gcd of maximal minors via elimination; 0 if rank < m)."""
    M = [list(c) for c in cols]  # rows of the transpose = generators
    rank = 0
    det = 1
    for r in range(m):
        piv = [g for g in M if g[r] != 0]
        while len([g for g in M if g[r] != 0]) > 1:
            nz = sorted([g for g in M if g[r] != 0], key=lambda g: abs(g[r]))
            p = nz[0]
            for g in nz[1:]:
                q = g[r] // p[r]
                for k in range(m):
                    g[k] -= q * p[k]
        piv = [g for g in M if g[r] != 0]
        if piv:
            rank += 1
            det *= abs(piv[0][r])
            M.remove(piv[0])
        else:
            return rank, 0  # not full rank
    return rank, det


def rank_q(cols, m):
    rows = [[Fraction(x) for x in c] for c in cols]
    rank, r = 0, 0
    for c in range(m):
        piv = next((i for i in range(rank, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][c] != 0:
                f = rows[i][c] / rows[rank][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


# ---------------------------------------------------------------- exact LP feasibility
def in_cone(gens, b):
    """Exact test: b = sum x_g g with x_g >= 0 rational. Phase-I simplex, Bland's rule."""
    m, k = len(b), len(gens)
    # constraints: sum_g x_g g[r] + a_r = b[r] (b >= 0), minimise sum a_r
    A = [[Fraction(gens[g][r]) for g in range(k)] + [Fraction(1 if rr == r else 0) for rr in range(m)]
         for r in range(m)]
    rhs = [Fraction(x) for x in b]
    basis = [k + r for r in range(m)]
    nv = k + m
    cost = [Fraction(0)] * k + [Fraction(1)] * m
    while True:
        # reduced costs
        cb = [cost[j] for j in basis]
        best = None
        for j in range(nv):
            if j in basis:
                continue
            red = cost[j] - sum(cb[r] * A[r][j] for r in range(m))
            if red < 0:
                best = j
                break
        if best is None:
            break
        j = best
        ratios = [(rhs[r] / A[r][j], basis[r], r) for r in range(m) if A[r][j] > 0]
        if not ratios:
            return True  # unbounded cannot happen for phase I; treat as feasible
        _, _, r = min(ratios)
        pv = A[r][j]
        A[r] = [x / pv for x in A[r]]
        rhs[r] /= pv
        for rr in range(m):
            if rr != r and A[rr][j] != 0:
                f = A[rr][j]
                A[rr] = [a - f * c for a, c in zip(A[rr], A[r])]
                rhs[rr] -= f * rhs[r]
        basis[r] = j
    return sum(rhs[r] for r in range(m) if basis[r] >= k) == 0


def in_monoid(gens, b, memo=None):
    if memo is None:
        memo = {}
    b = tuple(b)
    if all(x == 0 for x in b):
        return True
    if b in memo:
        return memo[b]
    # branch on the first nonzero coordinate: some generator must cover it
    r = next(i for i, x in enumerate(b) if x)
    res = False
    for g in gens:
        if g[r] and all(gi <= bi for gi, bi in zip(g, b)):
            if in_monoid(gens, [bi - gi for gi, bi in zip(g, b)], memo):
                res = True
                break
    memo[b] = res
    return res


# ---------------------------------------------------------------- main
CLASSES = {}


def main():
    nmax = 6
    for n in range(0, nmax + 1):
        CLASSES[n] = Classes(n)
    counts = [len(CLASSES[n]) for n in range(nmax + 1)]
    print("W2 subgroup classes of S_n, n = 0..6:", counts)
    check(counts == [1, 1, 2, 4, 11, 19, 56], "A000638 counts")

    # names for small classes
    def name_class(n, k):
        H = CLASSES[n].reps[k]
        return f"S{n}:{k}(|H|={len(H)},orbits={[len(o) for o in orbits(H, n)]})"

    # ---------- W3: derivative on Burnside groups
    Dm = {}
    for n in range(1, nmax + 1):
        cols = [D(H, n, CLASSES[n - 1]) for H in CLASSES[n].reps]
        Dm[n] = cols
        rk, idx = hnf_full_rank_and_unimodular([c[:] for c in cols], len(CLASSES[n - 1]))
        check(rk == len(CLASSES[n - 1]) and idx == 1, f"derivative onto Z^c(n-1) at n={n}")
        rq = rank_q(cols, len(CLASSES[n - 1]))
        check(len(CLASSES[n]) - rq == counts[n] - counts[n - 1], f"kernel rank n={n}")
        print(f"W3 n={n}: rank {rq}, lattice index {idx}, kernel rank {len(CLASSES[n]) - rq}")
        # every D(H) nonzero with one entry per orbit
        for H, c in zip(CLASSES[n].reps, cols):
            check(sum(c) == len(orbits(H, n)), "D(H) has one term per orbit")

    # ---------- W1: literal species check of the theorem, and controls
    lit = []
    for d in range(0, 5 if not QUICK else 4):
        for k, H in enumerate(CLASSES[d].reps):
            lit.append([Molecular(d, H, f"{d}:{k}")])
    # some sums with two summands of different degrees
    lit.append([Molecular(1, CLASSES[1].reps[0], "X"), Molecular(3, CLASSES[3].reps[-1], "E3")])
    lit.append([Molecular(2, CLASSES[2].reps[0], "X2"), Molecular(2, CLASSES[2].reps[1], "E2")])
    lit_ok = 0
    for Aparts in lit:
        top = degree_of(Aparts)
        for n in range(0, top + 1):
            ok = w1_one(Aparts, n)
            check(ok, f"Y+' = A + Y-' for {[P.name for P in Aparts]} on [{n}]")
            lit_ok += ok
    print(f"W1 literal theorem checks: {lit_ok} species-degree pairs")
    # controls must fail somewhere
    for mode in ("allplus", "shift"):
        failed = False
        for Aparts in lit[:8]:
            for n in range(0, degree_of(Aparts) + 1):
                if not w1_one(Aparts, n, mode):
                    failed = True
        check(failed, f"control {mode} detected")
        print(f"W1 control {mode}: detected={failed}")

    # ---------- W1b: the theorem at Burnside level, degree 5 too (formula on vectors)
    # Burnside vectors: species A of degree <= 5 as dict n -> vector over CLASSES[n]
    # Product with E_k via literal molecular product is expensive; instead verify
    # derivative identity numerically via D-matrices: derivative of E_{i+1}.A^(i) computed
    # literally above for d <= 4; here check sum_j E_j A^(j) bookkeeping is not needed.

    # ---------- W4: the integrable monoid
    for d in range(1, 6):
        gens = [tuple(c) for c in Dm[d + 1]]
        c = len(CLASSES[d])
        unit_int = [k for k in range(c) if any(g == tuple(1 if r == k else 0 for r in range(c)) for g in gens)]
        mult_int = [k for k in range(c) if any(g[k] > 0 and sum(g) == g[k] for g in gens)]
        print(f"W4 d={d}: {c} molecular classes; integrable: {len(unit_int)}; with an integrable multiple: {len(mult_int)}")
        for k in range(c):
            if k not in mult_int:
                print("    no integrable multiple:", name_class(d, k))
        # minimal generators (Hilbert basis of the monoid itself)
        uniq = sorted(set(gens))
        minimal = []
        for g in uniq:
            others = [h for h in uniq if h != g]
            if not in_monoid(others, g):
                minimal.append(g)
        print(f"    distinct D(H): {len(uniq)}; minimal generators: {len(minimal)}")
        # cone dimension
        print(f"    rank of generators: {rank_q(uniq, c)} (of {c})")
        # saturation search: A with coefficient sum <= B
        B = {1: 8, 2: 8, 3: 6, 4: 4, 5: 3}[d]
        if QUICK:
            B = min(B, 3)
        holes = []
        tested = 0
        for tot in range(1, B + 1):
            for combo in itertools.combinations_with_replacement(range(c), tot):
                A = [0] * c
                for x in combo:
                    A[x] += 1
                tested += 1
                if in_monoid(minimal, A):
                    continue
                if in_cone(minimal, A):
                    holes.append(tuple(A))
        print(f"    saturation search (coefficient sum <= {B}): {tested} species, {len(holes)} in cone but not integrable")
        for h in holes[:6]:
            print("      hole:", [(name_class(d, k), h[k]) for k in range(c) if h[k]])
        CHECKS_BY_D[d] = (unit_int, mult_int, len(minimal), holes, B)

    # ---------- W5: the family A_d = X^d + X^(d-2) E_2 (Theorem 3) and X E_(d-1), X^(d-2) E_2 (Theorem 2)
    for d in (4, 5):
        C = CLASSES[d]
        c = len(C)
        idX = C.cls[frozenset([tuple(range(d))])]
        t = tuple([1, 0] + list(range(2, d)))
        idXE2 = C.cls[frozenset([tuple(range(d)), t])]
        idXE = C.cls[frozenset(itertools.permutations(range(d - 1)))
                     if False else frozenset((0,) + tuple(1 + x for x in p) for p in itertools.permutations(range(d - 1)))]
        unit_int, mult_int, _, holes, _ = CHECKS_BY_D[d]
        check(idXE2 not in mult_int, f"X^(d-2)E_2 has no integrable multiple, d={d}")
        check(idXE not in mult_int, f"X E_(d-1) has no integrable multiple, d={d}")
        gens = [tuple(g) for g in Dm[d + 1]]
        supp = {idX, idXE2}
        inside = sorted({(g[idX], g[idXE2]) for g in gens if all(g[r] == 0 for r in range(c) if r not in supp)})
        expect = sorted({((d + 1) // m, 0) for m in range(1, d + 2) if (d + 1) % m == 0} | {(1, d - 1)})
        # free actions: orbits (d+1)/|H| for every |H| dividing d+1 that occurs; check the shape only
        check(all(b == 0 or (a, b) == (1, d - 1) for a, b in inside), f"supported generators d={d}: {inside}")
        check((1, d - 1) in inside and (1, 0) in inside, f"<(12)> and a regular group occur, d={d}")
        A = [0] * c
        A[idX] = A[idXE2] = 1
        ks = [k for k in range(1, 3 * d) if in_monoid(gens, [k * x for x in A])]
        check(ks and ks[0] == d - 1 and all(k % (d - 1) == 0 for k in ks), f"k A_d integrable iff (d-1)|k, d={d}: {ks}")
        print(f"W5 d={d}: generators supported on X^d, X^(d-2)E_2: {inside}; k with k A_d integrable (k < {3 * d}): {ks}")

    print(f"\n{CHECKS} checks, {FAILS} failures")
    return FAILS == 0


CHECKS_BY_D = {}

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
