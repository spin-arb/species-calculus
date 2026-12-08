"""Explicit check of a counterexample to Conjecture 7 at n = 5 (graph-equation-n5).

Independent of orbit_types.py and of the solver: standard library only, explicit
G x S_k-sets, fixed points counted point by point.

F agrees with Gamma (labelled simple graphs on 5 vertices with k labelled edges, i.e.
injections [k] -> P2[5]) at every level except k = 4, where the G x S_4-orbit of
labelled paths P5 (stabiliser <(23)(45)> acting freely on the four edges) is replaced by
two copies of (G x S_4)/K_{C4,reg}, C4 = <(2345)> acting regularly on the labels.

Checks, for E_3 and E_4 (the only equations that involve F_4):
  1. every set involved is free in S_k (no point fixed by (1, theta), theta != 1);
  2. for every subgroup L of S_5 (up to conjugacy) and every homomorphism psi: L -> S_k
     (up to S_k-conjugacy), the graph subgroup K_{L,psi} has the same number of fixed
     points on Res F_{k+1} + F_k x [k] as on Q x F_k.
By 1, every subgroup meeting 1 x S_k non-trivially fixes nothing on either side; every
other subgroup is some K_{L,psi}.  So 2 gives isomorphism of G x S_k-sets (Burnside).
  3. F_4 and Gamma_4 differ at K_{C4,reg}.
  4. Z_F - Z_Gamma = x_1 x_4 y_4 (cycle types of vertex and edge permutations).
Control: the same checks for Gamma itself at k = 2..5, and a mutation (one copy of
X_{C4,reg} instead of two, with the path orbit kept) that must fail.
"""
import itertools
import sys
import time

N = 5
EL = list(itertools.permutations(range(N)))
E = tuple(range(N))


def mul(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def closure(gens, e):
    S = {e}
    fr = [e]
    while fr:
        nw = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in S:
                    S.add(y)
                    nw.append(y)
        fr = nw
    return frozenset(S)


def cycle(s):
    """parse '(2345)(..)' with 1-based points into a permutation of range(N)"""
    p = list(range(N))
    for part in s.strip("()").split(")("):
        if not part:
            continue
        pts = [int(c) - 1 for c in part]
        for i, x in enumerate(pts):
            p[x] = pts[(i + 1) % len(pts)]
    return tuple(p)


EDGES = [frozenset(p) for p in itertools.combinations(range(N), 2)]
EIDX = {e: i for i, e in enumerate(EDGES)}
QPERM = {g: tuple(EIDX[frozenset(g[i] for i in e)] for e in EDGES) for g in EL}
q = len(EDGES)


# ---------------------------------------------------------------- subgroups of S_5 up to conjugacy
def all_subgroups():
    cyc = {closure([g], E) for g in EL}
    subs = set(cyc)
    fr = list(subs)
    while fr:
        nw = []
        for H in fr:
            for C in cyc:
                if not C <= H:
                    J = closure(list(H | C), E)
                    if J not in subs:
                        subs.add(J)
                        nw.append(J)
        fr = nw
    return subs


def conj(g, H):
    gi = inv(g)
    return frozenset(mul(mul(g, h), gi) for h in H)


def class_reps(subs):
    reps, seen = [], set()
    for H in sorted(subs, key=lambda H: (len(H), sorted(H))):
        if H in seen:
            continue
        reps.append(H)
        for g in EL:
            seen.add(conj(g, H))
    return reps


def gens_of(H):
    gs = []
    cur = frozenset([E])
    for h in sorted(H):
        if h not in cur:
            gs.append(h)
            cur = closure(gs, E)
    assert cur == H
    return gs


def homs(H, gs, k):
    """all homomorphisms H -> S_k, as images of gs, up to S_k-conjugacy"""
    Sk = list(itertools.permutations(range(k)))
    ek = tuple(range(k))
    out = {}
    for imgs in itertools.product(Sk, repeat=len(gs)):
        # extend along words: BFS over H, check well-defined
        val = {E: ek}
        fr = [E]
        ok = True
        while fr and ok:
            nw = []
            for x in fr:
                for g, s in zip(gs, imgs):
                    y = mul(x, g)
                    v = mul(val[x], s)
                    if y in val:
                        if val[y] != v:
                            ok = False
                            break
                    else:
                        val[y] = v
                        nw.append(y)
                if not ok:
                    break
            fr = nw
        if not ok:
            continue
        key = min(tuple(mul(mul(t, s), inv(t)) for s in imgs) for t in Sk)
        out.setdefault(key, imgs)
    return list(out.values())


# ---------------------------------------------------------------- explicit sets
# A point of a G x S_k-set is a hashable; act(pt, g, s) gives (g, s).pt
def gamma_points(k):
    return list(itertools.permutations(range(q), k))


def gamma_act(pt, g, s):
    # (g, s).beta = g o beta o s^-1 : new[s[i]] = g(beta[i])
    r = [0] * len(pt)
    qp = QPERM[g]
    for i, b in enumerate(pt):
        r[s[i]] = qp[b]
    return tuple(r)


class Induced:
    """X_{L,psi} = (G x Bij([k],[k])) / L, (g, b) ~ (g h^-1, psi(h) o b)"""

    def __init__(self, L, psi, k, tag):
        self.L, self.psi, self.k, self.tag = list(L), psi, k, tag
        self.Linv = [(inv(h), psi[h]) for h in self.L]

    def canon(self, g, b):
        best = None
        for hi, ph in self.Linv:
            c = (mul(g, hi), mul(ph, b))
            if best is None or c < best:
                best = c
        return (self.tag,) + best

    def points(self):
        seen = set()
        for g in EL:
            for b in itertools.permutations(range(self.k)):
                seen.add(self.canon(g, b))
        return list(seen)

    def act(self, pt, g, s):
        _, x, b = pt
        # (g, s).(x, b) = (g x, b o s^-1)
        return self.canon(mul(g, x), mul(b, inv(s)))


def hom_table(L, gs, imgs, k):
    val = {E: tuple(range(k))}
    fr = [E]
    while fr:
        nw = []
        for x in fr:
            for g, s in zip(gs, imgs):
                y = mul(x, g)
                if y not in val:
                    val[y] = mul(val[x], s)
                    nw.append(y)
        fr = nw
    return val


def path_free():
    return [cycle("(23)(45)")]


def is_path_graph(edge_ids):
    es = [EDGES[i] for i in edge_ids]
    deg = [0] * N
    for e in es:
        for v in e:
            deg[v] += 1
    if sorted(deg) != [1, 1, 2, 2, 2]:
        return False
    # connected
    adj = {v: set() for v in range(N)}
    for e in es:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    seen, st = {0}, [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return len(seen) == N


class Family:
    """a G x S_k-set given as a list of (points, act) blocks"""

    def __init__(self, blocks):
        self.blocks = blocks

    def size(self):
        return sum(len(p) for p, _ in self.blocks)

    def fix(self, pairs):
        c = 0
        for pts, act in self.blocks:
            for p in pts:
                if all(act(p, g, s) == p for g, s in pairs):
                    c += 1
        return c


def gamma_family(k):
    return Family([(gamma_points(k), gamma_act)])


def F4_family(copies=2, remove_paths=True):
    pts = gamma_points(4)
    if remove_paths:
        pts = [p for p in pts if not is_path_graph(p)]
    blocks = [(pts, gamma_act)]
    C4 = closure([cycle("(2345)")], E)
    g = cycle("(2345)")
    # regular action: psi(g^i) = rotation by i on [4]
    rot = (1, 2, 3, 0)
    psi = {}
    x, r = E, (0, 1, 2, 3)
    for _ in range(4):
        psi[x] = r
        x, r = mul(g, x), mul(rot, r)
    for c in range(copies):
        X = Induced(C4, psi, 4, ("C4reg", c))
        blocks.append((X.points(), X.act))
    return Family(blocks)


def check_free(fam, k):
    for s in itertools.permutations(range(k)):
        if s == tuple(range(k)):
            continue
        if fam.fix([(E, s)]):
            return False
    return True


def check_equation(Fk, Fk1, k, reps, verbose=False):
    """E_k at every graph subgroup; returns (number of tests, number of failures)"""
    tests = fails = 0
    ext = lambda s: s + (k,)
    for L in reps:
        gs = gens_of(L)
        fQ = sum(1 for e in range(q) if all(QPERM[g][e] == e for g in gs))
        for imgs in homs(L, gs, k):
            pairs = list(zip(gs, imgs))
            fixA = sum(1 for i in range(k) if all(s[i] == i for s in imgs))
            a = Fk.fix(pairs)
            lhs = Fk1.fix([(g, ext(s)) for g, s in pairs]) + a * fixA
            rhs = fQ * a
            tests += 1
            if lhs != rhs:
                fails += 1
                if verbose:
                    print("   FAIL", len(L), imgs, lhs, rhs)
    return tests, fails


def cycle_type(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        j, c = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            c += 1
        out.append(c)
    return tuple(sorted(out))


def cycle_index_difference(A, B, k):
    """sum over pairs (g, s) of (fix_A - fix_B) / (|S_5| k!), grouped by cycle types"""
    from fractions import Fraction
    from math import factorial
    reps, sizes = {}, {}
    for g in EL:
        for s in itertools.permutations(range(k)):
            key = (cycle_type(g), cycle_type(s))
            sizes[key] = sizes.get(key, 0) + 1
            reps.setdefault(key, (g, s))
    diff = {}
    for key, (g, s) in reps.items():
        d = A.fix([(g, s)]) - B.fix([(g, s)])
        if d:
            diff[key] = Fraction(sizes[key] * d, factorial(N) * factorial(k))
    return diff


def main():
    t0 = time.time()
    subs = all_subgroups()
    reps = class_reps(subs)
    print(f"S_5: {len(subs)} subgroups, {len(reps)} conjugacy classes", flush=True)
    assert len(subs) == 156 and len(reps) == 19
    G = {k: gamma_family(k) for k in range(2, 6)}
    F4 = F4_family()
    falls = 0
    print(f"|Gamma_4| = {G[4].size()}, |F_4| = {F4.size()} (paths removed: {sum(1 for p in gamma_points(4) if is_path_graph(p))})")
    assert F4.size() == G[4].size() == 5040
    for name, fam, k in [("Gamma_3", G[3], 3), ("Gamma_4", G[4], 4), ("Gamma_5", G[5], 5), ("F_4", F4, 4)]:
        ok = check_free(fam, k)
        print(f"free in S_{k}: {name}: {ok}", flush=True)
        falls += not ok
    for label, Fk, Fk1, k in [("Gamma E_2", G[2], G[3], 2), ("Gamma E_3", G[3], G[4], 3), ("Gamma E_4", G[4], G[5], 4),
                              ("F E_3", G[3], F4, 3), ("F E_4", F4, G[5], 4)]:
        t, f = check_equation(Fk, Fk1, k, reps)
        print(f"{label}: {t} graph-subgroup tests, {f} failures ({time.time()-t0:.0f}s)", flush=True)
        falls += f
    # F_4 vs Gamma_4 at K_{C4,reg}
    g = cycle("(2345)")
    pair = [(g, (1, 2, 3, 0))]
    a, b = F4.fix(pair), G[4].fix(pair)
    print(f"marks at K_(C4,reg): F_4 {a}, Gamma_4 {b}: non-isomorphic {a != b}")
    falls += a == b
    zd = cycle_index_difference(F4, G[4], 4)
    print(f"Z_F - Z_Gamma in degree (5, 4), by (vertex, edge) cycle type: {zd}")
    falls += zd != {((1, 4), (4,)): 1}
    # mutation: one copy only, paths kept -> sizes differ and E_3 fails
    M = F4_family(copies=1, remove_paths=False)
    t, f = check_equation(G[3], M, 3, reps)
    print(f"mutation (one extra C4 copy, paths kept): E_3 failures {f} (must be > 0)")
    falls += f == 0
    M2 = F4_family(copies=2, remove_paths=False)
    t, f = check_equation(M2, G[5], 4, reps)
    print(f"mutation (two C4 copies, paths kept): E_4 failures {f} (must be > 0)")
    falls += f == 0
    print("RESULT:", "PASS" if not falls else f"FAIL ({falls})", f"({time.time()-t0:.0f}s)")
    return falls


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
