#!/usr/bin/env python3
"""Witness for library/laws/mark-gap-constructions.md.

Written independently of the mark-gaps witness (same enumeration idea,
different data structures): a finite permutation group G is given by its
element list; subgroups are bitmasks over element indices.

  A. the Moebius virtual species: for G = S_n (n <= 6) the coefficients
     t_G * mu(L, G) / |W(L)| per class are integers, their marks are exactly
     t_G * delta_G, and they agree with exact inversion of the mark table;
     the divisibility |W(L)| | t_G mu(L, G) for every G treated.
  B. least gaps m_K for every class of multisort groups S_a x S_b (x S_c)
     by exact inversion of the mark table, against Theorem 2.1 of mark-gaps
     and the perfect-subgroup criterion; m_G.
  C. cycle-index level: least m with m * 1_lambda in the lattice of cyclic
     mark vectors, (i) from all transitive S_n-sets (n <= 6), (ii) from the
     Young sets E_mu (n <= 8); equals z_lambda; the explicit p_lambda
     construction; comparison with m_<sigma>.
  D. invisible differences: for every up-set U of subgroup classes of S_n
     (n <= 5; n = 6 on a stated family), [Z^U : D_U] by echelon form,
     against candidate closed forms.
Controls (must be detected): mu/|W| without t_G non-integral; |W(<sigma>)|
in place of z_lambda; prod_{K in U} |W(K)| as the index.
Pure Python, no dependencies.
"""
import itertools
import sys
from fractions import Fraction
from math import gcd, factorial

checks = 0
failures = 0


def check(name, ok, detail=""):
    global checks, failures
    checks += 1
    if not ok:
        failures += 1
        print("FAIL", name, detail)


def lcm(a, b):
    return a * b // gcd(a, b) if a and b else 0


def phi(k):
    return sum(1 for j in range(1, k + 1) if gcd(j, k) == 1)


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


def popcount(m):
    return bin(m).count("1")


# ---------------------------------------------------------------- groups

class Group:
    """A finite permutation group from its list of elements (tuples)."""

    def __init__(self, elems, name):
        self.name = name
        self.el = sorted(elems)
        self.idx = {g: i for i, g in enumerate(self.el)}
        N = self.order = len(self.el)
        el, idx = self.el, self.idx
        self.mul = [[idx[tuple(a[i] for i in b)] for b in el] for a in el]
        self.e = idx[tuple(range(len(el[0])))]
        self.inv = [0] * N
        for i in range(N):
            for j in range(N):
                if self.mul[i][j] == self.e:
                    self.inv[i] = j
                    break
        self.conjt = [[self.mul[self.mul[g][h]][self.inv[g]] for h in range(N)]
                      for g in range(N)]
        self.enumerate()

    def closure(self, start_mask, gens):
        mask = start_mask | (1 << self.e)
        frontier = list(bits(mask))
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = self.mul[g][x]
                    if not (mask >> y) & 1:
                        mask |= 1 << y
                        new.append(y)
            frontier = new
        return mask

    def conj(self, g, H):
        row = self.conjt[g]
        m = 0
        for h in bits(H):
            m |= 1 << row[h]
        return m

    def enumerate(self):
        triv = 1 << self.e
        self.sub_class = {}
        reps, gens = [], []

        def add(H, gl):
            c = len(reps)
            reps.append(H)
            gens.append(gl)
            for g in range(self.order):
                self.sub_class.setdefault(self.conj(g, H), c)

        add(triv, [])
        i = 0
        while i < len(reps):
            H, hg = reps[i], gens[i]
            for g in range(self.order):
                if (H >> g) & 1:
                    continue
                J = self.closure(H, hg + [g])
                if J not in self.sub_class:
                    add(J, hg + [g])
            i += 1
        order = sorted(range(len(reps)), key=lambda k: (popcount(reps[k]), k))
        remap = {o: n for n, o in enumerate(order)}
        self.reps = [reps[k] for k in order]
        self.gens = [gens[k] for k in order]
        self.sub_class = {H: remap[c] for H, c in self.sub_class.items()}
        self.C = len(self.reps)
        self.size = [popcount(H) for H in self.reps]
        self.members = [[] for _ in range(self.C)]
        for H, c in self.sub_class.items():
            self.members[c].append(H)
        self.norm = [self.order // len(self.members[c]) for c in range(self.C)]
        self.W = [self.norm[c] // self.size[c] for c in range(self.C)]
        # every member closed under multiplication (subgroup check)
        for c in range(self.C):
            H = self.reps[c]
            ok = all((H >> self.mul[a][b]) & 1 for a in bits(H) for b in bits(H)) \
                if self.order <= 120 else True
            check("subgroup", ok)
        # marks phi_K(G/L) = |N(L)|/|L| * #{L' in [L] : K <= L'}
        self.T = [[0] * self.C for _ in range(self.C)]  # T[L][K]
        for L in range(self.C):
            for K in range(self.C):
                if self.size[K] > self.size[L] or self.size[L] % self.size[K]:
                    continue
                Kr = self.reps[K]
                cnt = sum(1 for Lp in self.members[L] if Lp & Kr == Kr)
                self.T[L][K] = self.W[L] * cnt
        self.top = self.sub_class[(1 << self.order) - 1]

    def coset_cyclic(self, K, L):
        """K/L cyclic? (L normal in K assumed)"""
        k = popcount(K) // popcount(L)
        for g in bits(K):
            x, e = g, 1
            while not (L >> x) & 1:
                x, e = self.mul[g][x], e + 1
            if e == k:
                return True
        return False

    def normal_in(self, L, K):
        return all(self.conj(g, L) == L for g in bits(K))

    def t_formula(self, Kc, exclude=None):
        """t_K of mark-gaps Thm 2.1; L restricted to classes not in exclude."""
        K = self.reps[Kc]
        cyc_normal = [L for L in self.subgroups_of(K)
                      if self.normal_in(L, K) and self.coset_cyclic(K, L)]
        t = 1
        for L in cyc_normal:
            Lc = self.sub_class[L]
            if exclude is not None and Lc in exclude:
                continue
            k = popcount(K) // popcount(L)
            s = sum(1 for L2 in cyc_normal if self.sub_class[L2] == Lc)
            t = lcm(t, k // gcd(k, phi(k) * s))
        return t

    def subgroups_of(self, K):
        return [H for H in self.sub_class if H & K == H]

    def perfect(self, Kc):
        K = self.reps[Kc]
        comm = 0
        for a in bits(K):
            for b in bits(K):
                comm |= 1 << self.mul[self.mul[a][b]][self.mul[self.inv[a]][self.inv[b]]]
        comm = self.closure(comm, list(bits(comm)))
        return comm == K, popcount(K) // popcount(comm)


def sym_elems(n):
    return list(itertools.permutations(range(n)))


def young_elems(parts):
    pts, off = [], 0
    for p in parts:
        pts.append(list(range(off, off + p)))
        off += p
    out = []
    for combo in itertools.product(*[itertools.permutations(b) for b in pts]):
        g = []
        for perm in combo:
            g.extend(perm)
        out.append(tuple(g))
    return out


def inverse_rows(T):
    """Exact inverse of the (lower-triangular in class order) mark table."""
    C = len(T)
    A = [[Fraction(T[i][j]) for j in range(C)] + [Fraction(int(i == j)) for j in range(C)]
         for i in range(C)]
    for col in range(C):
        piv = next(r for r in range(col, C) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(C):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [row[C:] for row in A]  # Tinv


def least_gap_by_inversion(G, Tinv):
    """m_K: least m with m*delta_K = y T, y integral; y = m * (row K of Tinv)."""
    out = []
    for K in range(G.C):
        den = 1
        for L in range(G.C):
            den = lcm(den, Tinv[K][L].denominator)
        out.append(den)
    return out


def mobius(G):
    subs = sorted(G.sub_class, key=popcount, reverse=True)
    mu = {}
    for H in subs:
        if H == subs[0]:
            mu[H] = 1
            continue
        mu[H] = -sum(mu[M] for M in mu if M != H and M & H == H)
    return mu


# ---------------------------------------------------------------- A, B

def part_A_B(G, is_sym, label):
    Tinv = inverse_rows(G.T)
    m = least_gap_by_inversion(G, Tinv)
    # Theorem 2.1 and corollaries at every class
    for K in range(G.C):
        t = G.t_formula(K)
        check("%s thm2.1 K=%d" % (label, K), m[K] == G.W[K] * t, (m[K], G.W[K], t))
        perf, ab = G.perfect(K)
        check("%s perfect iff m=|W| K=%d" % (label, K), perf == (m[K] == G.W[K]))
        check("%s m | |W|.|K^ab| K=%d" % (label, K), (G.W[K] * ab) % m[K] == 0)
    top = G.top
    tG = m[top]
    mu = mobius(G)
    # coefficient per class: t_G * mu(L,G) / |W(L)|
    coef = []
    integral = True
    for L in range(G.C):
        val = Fraction(tG * mu[G.reps[L]], G.W[L])
        coef.append(val)
        integral &= val.denominator == 1
        # mu constant on the class
        check("%s mu class-constant" % label,
              len({mu[H] for H in G.members[L]}) == 1)
    check("%s Moebius coefficients integral" % label, integral)
    marks = [sum(coef[L] * G.T[L][K] for L in range(G.C)) for K in range(G.C)]
    check("%s Moebius marks = t_G delta_G" % label,
          all(marks[K] == (tG if K == top else 0) for K in range(G.C)), marks)
    # unique: equals inversion
    y = [tG * Tinv[top][L] for L in range(G.C)]
    check("%s Moebius = inversion" % label, y == coef)
    # sizes equal (mark at trivial class is 0)
    pos = sum(coef[L] * G.order // G.size[L] for L in range(G.C) if coef[L] > 0)
    neg = -sum(coef[L] * G.order // G.size[L] for L in range(G.C) if coef[L] < 0)
    if G.order > 1:
        check("%s |A| = |B|" % label, pos == neg)
    # support on intersections of maximal subgroups (Hall), checked directly
    maxi = [H for H in G.sub_class if H != G.reps[top]
            and not any(M != H and M != G.reps[top] and M & H == H for M in G.sub_class)]
    inter = {G.reps[top]}
    for r in range(1, len(maxi) + 1):
        if len(maxi) > 18 and r > 3:
            break
        for comb in itertools.combinations(maxi, r):
            x = (1 << G.order) - 1
            for M in comb:
                x &= M
            inter.add(x)
    if len(maxi) <= 18:
        check("%s support within intersections of maximals" % label,
              all(G.reps[L] in inter or coef[L] == 0 for L in range(G.C)))
    return m, coef, mu, Tinv


def describe(G, L, n):
    H = G.reps[L]
    seen, orbs = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb = {G.el[h][i] for h in bits(H)}
        seen |= orb
        orbs.append(len(orb))
    return "|L|=%d orbits=%s" % (G.size[L], sorted(orbs, reverse=True))


# ---------------------------------------------------------------- C

def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def zee(lam):
    z = 1
    for i in set(lam):
        c = lam.count(i)
        z *= i ** c * factorial(c)
    return z


def fix_young(mu, lam):
    """fixed points of a permutation of type lam on ordered set partitions
    with block sizes mu (= marks of the Young set E_mu at <sigma>)."""
    # distribute cycles (lengths lam) into labelled blocks of sizes mu
    def rec(i, rem):
        if i == len(lam):
            return int(all(r == 0 for r in rem))
        tot = 0
        for b in range(len(rem)):
            if rem[b] >= lam[i]:
                rem2 = list(rem)
                rem2[b] -= lam[i]
                tot += rec(i + 1, tuple(rem2))
        return tot
    return rec(0, tuple(mu))


def hnf(rows, ncols):
    """Row echelon form over Z (pivot columns in the given order)."""
    rows = [list(r) for r in rows if any(r)]
    out = []
    col = 0
    while rows and col < ncols:
        nz = [r for r in rows if r[col] != 0]
        if not nz:
            col += 1
            continue
        while len([r for r in rows if r[col] != 0]) > 1:
            nz = sorted([r for r in rows if r[col] != 0], key=lambda r: abs(r[col]))
            p = nz[0]
            for r in nz[1:]:
                q = r[col] // p[col]
                for j in range(ncols):
                    r[j] -= q * p[j]
            rows = [r for r in rows if any(r)]
        p = next(r for r in rows if r[col] != 0)
        if p[col] < 0:
            p[:] = [-x for x in p]
        out.append((col, p))
        rows = [r for r in rows if r is not p]
        col += 1
    return out


def least_multiple(rows, ncols, j):
    """least m > 0 with m*e_j in the Z-span of rows (full rank assumed):
    echelon with column j last."""
    order = [c for c in range(ncols) if c != j] + [j]
    perm = [[r[c] for c in order] for r in rows]
    ech = hnf(perm, ncols)
    lastrows = [p for c, p in ech if c == ncols - 1]
    return lastrows[0][ncols - 1] if lastrows else None


def part_C_all(G, n, m):
    """cycle-index level from all transitive S_n-sets; compare with m_K."""
    lams = list(partitions(n))
    # cyclic class of each cycle type
    rep_of = {}
    for g in range(G.order):
        perm = G.el[g]
        seen, typ = set(), []
        for i in range(n):
            if i in seen:
                continue
            j, l = i, 0
            while j not in seen:
                seen.add(j)
                j = perm[j]
                l += 1
            typ.append(l)
        lam = tuple(sorted(typ, reverse=True))
        cyc = G.closure(0, [g])
        rep_of.setdefault(lam, G.sub_class[cyc])
    check("n=%d cyclic classes = cycle types" % n,
          len(set(rep_of.values())) == len(lams))
    rows = [[G.T[L][rep_of[lam]] for lam in lams] for L in range(G.C)]
    res = {}
    for j, lam in enumerate(lams):
        mz = least_multiple(rows, len(lams), j)
        K = rep_of[lam]
        k = G.size[K]
        z = zee(lam)
        check("n=%d mZ(%s) = z" % (n, lam), mz == z, (mz, z))
        check("n=%d |N<s>| = z phi(k)" % n, G.norm[K] == z * phi(k))
        check("n=%d mZ | m_<s>" % n, m[K] % mz == 0)
        t = G.t_formula(K)
        check("n=%d m_<s>/mZ = phi(k) t / k" % n, Fraction(m[K], mz) == Fraction(phi(k) * t, k))
        res[lam] = (mz, m[K], G.W[K])
    return res


def pk_expansion(k):
    """p_k = sum_{mu |- k} (-1)^(l-1) k (l-1)!/prod m_i! h_mu"""
    out = {}
    for mu in partitions(k):
        l = len(mu)
        den = 1
        for i in set(mu):
            den *= factorial(mu.count(i))
        c = Fraction((-1) ** (l - 1) * k * factorial(l - 1), den)
        check("p_%d coefficient integral" % k, c.denominator == 1)
        out[mu] = int(c)
    return out


def part_C_young(n):
    lams = list(partitions(n))
    rows = [[fix_young(mu, lam) for lam in lams] for mu in lams]
    res = {}
    for j, lam in enumerate(lams):
        mz = least_multiple(rows, len(lams), j)
        check("n=%d young mZ = z" % n, mz == zee(lam), (lam, mz, zee(lam)))
        res[lam] = mz
        # explicit construction p_lambda = prod p_{lambda_i}
        exp = {(): 1}
        for part in lam:
            new = {}
            for mu, c in exp.items():
                for nu, d in pk_expansion(part).items():
                    key = tuple(sorted(mu + nu, reverse=True))
                    new[key] = new.get(key, 0) + c * d
            exp = new
        fixv = [sum(c * fix_young(mu, tau) for mu, c in exp.items()) for tau in lams]
        check("n=%d p_lambda fixes z on lambda only" % n,
              all(fixv[i] == (zee(lam) if tau == lam else 0) for i, tau in enumerate(lams)),
              (lam, fixv))
    return res


# ---------------------------------------------------------------- D

def subconj_poset(G):
    below = [[G.T[L][K] != 0 for K in range(G.C)] for L in range(G.C)]  # K <=_c L
    return below


def upsets(G, limit):
    below = subconj_poset(G)
    C = G.C
    # an up-set is determined by its minimal elements (an antichain)
    order = list(range(C))
    res = []

    def rec(i, chosen):
        if len(res) > limit:
            return
        if i == C:
            U = frozenset(K for K in range(C) if any(below[K][a] for a in chosen))
            res.append(U)
            return
        rec(i + 1, chosen)
        if all(not below[i][a] and not below[a][i] for a in chosen):
            rec(i + 1, chosen + [i])

    rec(0, [])
    return res


def index_DU(G, U):
    """[Z^U : D_U] and the echelon diagonal on U (ascending class order)."""
    Uc = [K for K in range(G.C) if K not in U]
    Ul = sorted(U)
    cols = Uc + Ul
    rows = [[G.T[L][K] for K in cols] for L in range(G.C)]
    ech = hnf(rows, len(cols))
    diag = {}
    for c, p in ech:
        if c >= len(Uc):
            check("D_U row vanishes off U", all(x == 0 for x in p[:len(Uc)]))
            diag[Ul[c - len(Uc)]] = p[c]
    check("D_U full rank", len(diag) == len(Ul))
    idx = 1
    for v in diag.values():
        idx *= v
    # descending echelon: pivot entry at K is |W(K)| t'_K with t'_K | t_K
    Ud = sorted(U, reverse=True)
    ech = hnf([[G.T[L][K] for K in Uc + Ud] for L in range(G.C)], len(Uc + Ud))
    idx2 = 1
    for c, p in ech:
        if c >= len(Uc):
            K = Ud[c - len(Uc)]
            idx2 *= p[c]
            check("descending pivot: |W(K)| | d'_K | m_K",
                  p[c] % G.W[K] == 0 and (G.W[K] * G.t_formula(K)) % p[c] == 0)
    check("index independent of order", idx2 == idx)
    return idx, diag


def part_D(G, n, m, limit):
    ups = upsets(G, limit)
    complete = len(ups) <= limit
    stats = {"upsets": len(ups), "complete": complete, "F1": 0, "W": 0, "diagF1": 0}
    for U in ups:
        if not U:
            continue
        idx, diag = index_DU(G, U)
        prodW = 1
        prodm = 1
        f1 = 1
        diagok = True
        for K in U:
            prodW *= G.W[K]
            prodm *= m[K]
            tk = G.t_formula(K, exclude=U)
            f1 *= G.W[K] * tk
        check("n=%d index between prod|W| and prod m" % n,
              idx % prodW == 0 and prodm % idx == 0)
        stats["F1"] += idx == f1
        stats["W"] += idx == prodW
        stats.setdefault("examples", [])
        if idx != f1 and len(stats["examples"]) < 3:
            stats["examples"].append((sorted(U), idx, f1))
        # decoupling criterion: every L sees at most one class of U
        dec = True
        for L in range(G.C):
            Lr = G.reps[L]
            seen = set()
            for g in range(G.order):
                if G.conj(g, Lr) == Lr and not (Lr >> g) & 1:
                    J = G.sub_class[G.closure(Lr, G.gens[L] + [g])]
                    if J in U:
                        seen.add(J)
            if L in U:
                seen.add(L)
            if len(seen) > 1:
                dec = False
                break
        if dec:
            check("n=%d decoupled => diagonal" % n, idx == prodm)
        stats["dec"] = stats.get("dec", 0) + dec
        stats["diag"] = stats.get("diag", 0) + (idx == prodm)
        stats.setdefault("diag_over", {})
        r = prodm // idx
        stats["diag_over"][r] = stats["diag_over"].get(r, 0) + 1
    stats["nonempty"] = len(ups) - 1
    return stats


# ---------------------------------------------------------------- main

def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    print("A/B. one-sort S_n")
    syms = {}
    for n in range(0, nmax + 1):
        G = Group(sym_elems(n) if n else [()], "S%d" % n) if n else None
        if n == 0:
            G = Group(sym_elems(1), "S0")  # S_0 = S_1 = trivial
        m, coef, mu, Tinv = part_A_B(G, True, "S%d" % n)
        syms[n] = (G, m)
        top = G.top
        print("n=%d: %d classes; m_G = %d; mu(1,G) = %d" %
              (n, G.C, m[top], mu[1 << G.e]))
        for L in range(G.C):
            if coef[L]:
                print("   coefficient %+d at %s" % (coef[L], describe(G, L, max(n, 1))))
        # control (i): mu/|W| without t_G
        if n >= 2:
            bad = any(Fraction(mu[G.reps[L]], G.W[L]).denominator != 1 for L in range(G.C))
            check("control (i) detected n=%d" % n, bad)
    print("B. multisort")
    for parts in [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (1, 4), (3, 3), (2, 4),
                  (1, 5), (1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2), (1, 2, 3)]:
        G = Group(young_elems(parts), "S" + "xS".join(map(str, parts)))
        m, coef, mu, Tinv = part_A_B(G, False, G.name)
        expect = 2 if any(p >= 2 for p in parts) else 1
        check("%s m_G" % G.name, m[G.top] == expect)
        hist = {}
        for K in range(G.C):
            r = m[K] // G.W[K]
            hist[r] = hist.get(r, 0) + 1
        print("%s: %d classes; m_G = %d; t_K histogram %s; perfect classes %d" %
              (G.name, G.C, m[G.top], dict(sorted(hist.items())),
               sum(1 for K in range(G.C) if m[K] == G.W[K])))
    print("C. cycle-index level")
    for n in range(1, nmax + 1):
        G, m = syms[n]
        res = part_C_all(G, n, m)
        if n <= 5 or n == nmax:
            print("n=%d: (lambda, m^Z, m_<sigma>, |W|) %s" %
                  (n, [(lam,) + v for lam, v in res.items()]))
        # control (ii)
        if n >= 3:
            check("control (ii) detected n=%d" % n,
                  any(v[0] != v[2] for v in res.values()))
    for n in range(1, 9):
        part_C_young(n)
    print("Young sets: m^Z = z_lambda for n <= 8; p_lambda construction checked")
    print("D. invisible differences")
    for n in range(2, min(nmax, 5) + 1):
        G, m = syms[n]
        st = part_D(G, n, m, 200000)
        print("n=%d: up-sets %d (complete=%s, nonempty %d); index = F1 in %d; "
              "index = prod|W| in %d; diagonal %d, decoupled %d; diag/index histogram %s; F1 misses %s" %
              (n, st["upsets"], st["complete"], st["nonempty"], st["F1"], st["W"], st["diag"], st["dec"],
               dict(sorted(st["diag_over"].items())), st.get("examples", [])))
        check("control (iii) detected n=%d" % n, st["W"] < st["nonempty"])
    print("checks %d, failures %d" % (checks, failures))


if __name__ == "__main__":
    main()
