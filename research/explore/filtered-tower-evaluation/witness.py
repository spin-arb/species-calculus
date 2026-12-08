"""Finite checks for library/laws/filtered-tower-evaluation.md.

Python 3 standard library only.  Run: python3 witness.py
Sections:
  W1  families of coloured linear orders (species level): nodes, cells, identities,
      fibre-constancy of the two incremental laws, reversal duality.
  W2  nested composition as ordered substitution L o L+ with concatenation.
  W3  the stable-LF tower in row coordinates: species-level counts against
      row-coordinate counts, convexity of departure and arrival classes.
  Controls C1-C3.
"""
from itertools import product, combinations_with_replacement, permutations
from collections import defaultdict

FAIL = []
COUNT = defaultdict(int)


def check(name, ok, info=None):
    COUNT[name] += 1
    if not ok:
        FAIL.append((name, info))


# ---------------------------------------------------------------- monoids
# Free monoid: tuples under concatenation.  Transformation monoid of {0,1,2}:
# maps as tuples, product (f*g)(i) = f(g(i)) (apply g first).
def tmul(f, g):
    return tuple(f[g[i]] for i in range(len(g)))


TID = (0, 1, 2)
TH = {"a": (1, 1, 2), "b": (0, 2, 0), "c": (2, 0, 1)}  # noncommuting letters
assert tmul(TH["a"], TH["b"]) != tmul(TH["b"], TH["a"])


def hhat_free(word):
    return tuple(word)


def hhat_T(word, op=False):
    # value of h(w_0) h(w_1) ... h(w_{k-1}) in M (or in M^op when op)
    v = TID
    for c in word:
        v = tmul(TH[c], v) if op else tmul(v, TH[c])
    return v


def comm_val(word):
    # commutative monoid N^{a,b,c}
    return tuple(word.count(c) for c in "abc")


# ---------------------------------------------------------------- W1
# A family is a multiset of nonempty words d, each in departure order:
# d = (c_0, ..., c_{tau-1}), c_t the letter of the row at departure index t.
# The text-forward return word is w = reversed(d); V = hhat(w).
def rows(fam):
    for i, d in enumerate(fam):
        for t in range(len(d)):
            yield i, d, t


def omega_dep(d, t):
    return d[: t + 1]


def omega_arr(d, t):
    return d[t:]


def tower_counts(fam):
    dep = defaultdict(set)  # node -> set of cells over it
    arr = defaultdict(set)
    cells = set()
    for i, d, t in rows(fam):
        cell = (d, t)
        cells.add(cell)
        dep[omega_dep(d, t)].add(cell)
        arr[omega_arr(d, t)].add(cell)
    return dep, arr, cells


def w1():
    words = ["".join(p) for k in range(1, 5) for p in product("ab", repeat=k)]
    fams = [f for s in (1, 2, 3) for f in combinations_with_replacement(words, s)]
    ex_lt = ex_gt = None
    lt = gt = 0
    for fam in fams:
        dep, arr, cells = tower_counts(fam)
        Nd, Na, C = len(dep), len(arr), len(cells)
        # identities |C| - N = sum (m - 1)
        check("W1 |C|-N_dep = sum(m-1)", C - Nd == sum(len(v) - 1 for v in dep.values()))
        check("W1 |C|-N_arr = sum(m'-1)", C - Na == sum(len(v) - 1 for v in arr.values()))
        # cells = image of the pair observation (dep, arr), bijective with (d, t)
        pair = {(omega_dep(d, t), omega_arr(d, t)) for _, d, t in rows(fam)}
        check("W1 cells = image of (dep, arr)", len(pair) == C)
        # incremental departure law P <- h(c) P (prepend in text-forward order):
        # P_t = hhat(c_t ... c_0), node-constant, equals V at exit.
        for i, d, t in rows(fam):
            w = d[::-1]
            P = TID
            for s in range(t + 1):
                P = tmul(TH[d[s]], P)
            check("W1 departure law = hhat(history)", P == hhat_T(d[: t + 1][::-1]))
            Q = TID
            for s in range(len(d) - 1, t - 1, -1):
                Q = tmul(Q, TH[d[s]])
            check("W1 arrival law = hhat(text prefix)", Q == hhat_T(d[t:][::-1]))
            if t == len(d) - 1:
                check("W1 departure exit = V", P == hhat_T(w))
            if t == 0:
                check("W1 arrival exit = V", Q == hhat_T(w))
        # fibre constancy: departure payload constant on dep nodes (free monoid)
        for node, cs in dep.items():
            vals = {hhat_free(d[: t + 1][::-1]) for d, t in cs}
            check("W1 departure payload node-constant", len(vals) == 1)
            # remaining-word value: constant iff m = 1; in the free monoid
            # the number of distinct values is exactly m
            rem = {hhat_free(d[t + 1:][::-1]) for d, t in cs}
            check("W1 remaining value takes exactly m values (free)", len(rem) == len(cs))
            remT = {hhat_T(d[t + 1:][::-1]) for d, t in cs}
            check("W1 remaining value takes <= m values (T)", len(remT) <= len(cs))
        for node, cs in arr.items():
            vals = {hhat_free(d[t:][::-1]) for d, t in cs}
            check("W1 arrival payload node-constant", len(vals) == 1)
        # reversal duality: rho reverses every order
        rfam = tuple(d[::-1] for d in fam)
        rdep, rarr, rcells = tower_counts(rfam)
        check("W1 N_dep(rho F) = N_arr(F)", len(rdep) == Na and len(rarr) == Nd and len(rcells) == C)
        for i, d, t in rows(fam):
            # departure value of rho F at mirrored position, computed in M^op,
            # equals the arrival value of F in M
            rd = d[::-1]
            rt = len(d) - 1 - t
            P_op = TID
            for s in range(rt + 1):
                P_op = tmul(P_op, TH[rd[s]])  # prepend in M^op = append in M
            check("W1 departure in M^op on rho = arrival in M", P_op == hhat_T(d[t:][::-1]))
        if Nd < Na:
            lt += 1
            ex_lt = ex_lt or fam
        if Nd > Na:
            gt += 1
            ex_gt = ex_gt or fam
        # C1 (control, reformulated; see log): in a commutative monoid the two
        # laws give the same value, so direction is invisible algebraically
        for i, d, t in rows(fam):
            check("C1 commutative: prepend = append", comm_val(d[: t + 1]) == comm_val(d[: t + 1][::-1]))
    print(f"W1 families: {len(fams)}; N_dep < N_arr in {lt} (first {ex_lt}), N_dep > N_arr in {gt} (first {ex_gt})")
    # C2 control: the departure law with append instead of prepend must fail
    bad = 0
    for fam in fams:
        for i, d, t in rows(fam):
            P = TID
            for s in range(t + 1):
                P = tmul(P, TH[d[s]])
            bad += P != hhat_T(d[: t + 1][::-1])
    print(f"C2 control (append on departure floors): {bad} mismatches (must be > 0)")
    check("C2 detected", bad > 0)


# ---------------------------------------------------------------- W2
def set_compositions(elems):
    """L o L+ structures: ordered list of blocks, each a nonempty linear order."""
    elems = list(elems)
    n = len(elems)
    for perm in permutations(elems):
        for mask in range(1 << max(n - 1, 0)):
            blocks, cur = [], [perm[0]]
            for j in range(1, n):
                if mask >> (j - 1) & 1:
                    blocks.append(tuple(cur))
                    cur = [perm[j]]
                else:
                    cur.append(perm[j])
            blocks.append(tuple(cur))
            yield blocks


def w2():
    tot = 0
    ctrl = 0
    for n in range(1, 7):
        U = list(range(n))
        letterings = list(product("abc", repeat=n)) if n <= 4 else [tuple("abcabc"[:n]), tuple("bacbca"[:n])]
        seen = set()
        for blocks in set_compositions(U):
            key = tuple(blocks)
            if key in seen:
                continue
            seen.add(key)
            concat = tuple(u for b in blocks for u in b)
            for lab in letterings:
                m = lambda u: lab[u]
                whole = hhat_T([m(u) for u in concat])
                # ordered substitution: product of inner values along the outer order
                v = TID
                for b in blocks:
                    v = tmul(v, hhat_T([m(u) for u in b]))
                check("W2 evaluation of L o L+ = evaluation of concatenation", v == whole)
                # C3 control: blocks multiplied in order of their minima (o_min)
                vm = TID
                for b in sorted(blocks, key=min):
                    vm = tmul(vm, hhat_T([m(u) for u in b]))
                ctrl += vm != whole
                tot += 1
            # naturality of concatenation under a relabelling sigma
            sigma = {u: (u + 1) % n for u in U}
            tb = [tuple(sigma[u] for u in b) for b in blocks]
            check("W2 concatenation natural", tuple(u for b in tb for u in b) == tuple(sigma[u] for u in concat))
            # one-hole decomposition: a point z in the hole block splits the
            # concatenation's departure history as (earlier blocks, inner history)
            for bi, b in enumerate(blocks):
                for k, z in enumerate(b):
                    hist = concat[: concat.index(z) + 1]
                    check("W2 hist = earlier blocks + inner hist",
                          hist == tuple(u for bb in blocks[:bi] for u in bb) + b[: k + 1])
    print(f"W2 evaluations compared: {tot}; C3 control (o_min order): {ctrl} mismatches (must be > 0)")
    check("C3 detected", ctrl > 0)


# ---------------------------------------------------------------- W3
def lf_of(L):
    n = len(L)
    alph = sorted(set(L))
    C, acc = {}, 0
    for c in alph:
        C[c] = acc
        acc += L.count(c)
    seen = defaultdict(int)
    LF = []
    for c in L:
        LF.append(C[c] + seen[c])
        seen[c] += 1
    return LF


def excursion(L, LF, lo, hi, x):
    d, z = [], x
    while True:
        d.append(L[z])
        z = LF[z]
        if lo <= z < hi:
            return tuple(d), z
        if len(d) > len(L):
            return None, None  # cycle missing B (cannot happen for x in B)


def departure_wavefront(L, LF, lo, hi):
    """Row-coordinate departure nodes: sub-pieces after letter splits."""
    pieces = [(lo, hi)]
    nodes = 0
    while pieces:
        nxt = []
        for a, b in pieces:
            s = a
            for j in range(a + 1, b + 1):
                if j == b or L[j] != L[j - 1]:
                    nodes += 1
                    ia, ib = LF[s], LF[j - 1] + 1  # interval by stability
                    cuts = sorted({ia, ib, *(c for c in (lo, hi) if ia < c < ib)})
                    for u, v in zip(cuts, cuts[1:]):
                        if not (lo <= u and v <= hi):
                            nxt.append((u, v))
                    s = j
        pieces = nxt
    return nodes


def interval(zs):
    return max(zs) - min(zs) + 1 == len(zs)


NONCONVEX = defaultdict(lambda: [0, 0, 0, None])


def w3():
    cases = 0
    excess_nodes = excess_cells = 0
    first_excess = None
    for alph, nmax in (("ab", 8), ("abc", 6)):
        for n in range(1, nmax + 1):
            for L in product(alph, repeat=n):
                L = "".join(L)
                LF = lf_of(L)
                for lo in range(n):
                    for hi in range(lo + 1, n + 1):
                        cases += 1
                        fam, exc = [], {}
                        for x in range(lo, hi):
                            d, g = excursion(L, LF, lo, hi, x)
                            fam.append(d)
                            exc[x] = d
                        dep, arr, cells = tower_counts(tuple(fam))
                        # direct V against the species-level evaluation
                        for x in range(lo, hi):
                            z, word = x, []
                            for _ in range(len(exc[x])):
                                word.append(L[z])
                                z = LF[z]
                            check("W3 V = L-evaluation of the excursion", hhat_T(word[::-1]) == hhat_T(exc[x][::-1]))
                        # row-coordinate columns and cells
                        cols, prev = [], None
                        for x in range(lo, hi):
                            if exc[x] != prev:
                                cols.append(exc[x])
                                prev = exc[x]
                        C_row = sum(len(w) for w in cols)
                        N_row = departure_wavefront(L, LF, lo, hi)
                        check("W3 species nodes <= row nodes", len(dep) <= N_row, (L, lo, hi))
                        check("W3 species cells <= row cells", len(cells) <= C_row, (L, lo, hi))
                        if len(dep) < N_row or len(cells) < C_row:
                            excess_nodes += len(dep) < N_row
                            excess_cells += len(cells) < C_row
                            if first_excess is None and len(dep) < N_row:
                                first_excess = (L, lo, hi, len(dep), N_row)
                        # convexity of exterior classes on each floor, for the
                        # strict side (letters of the other rows only) and the
                        # inclusive side (the row's own letter too)
                        cls = {k: defaultdict(list) for k in ("dep strict", "dep incl", "arr strict", "arr incl")}
                        for x in range(lo, hi):
                            d = exc[x]
                            tau = len(d)
                            z, path = x, []
                            for t in range(tau):
                                path.append(z)
                                z = LF[z]
                            for t in range(1, tau):  # exterior rows x_t, 0 < t < tau
                                cls["dep strict"][(t, d[:t])].append(path[t])
                                cls["dep incl"][(t, d[: t + 1])].append(path[t])
                                s_ = tau - t  # arrival index
                                cls["arr strict"][(s_, d[t + 1:])].append(path[t])
                                cls["arr incl"][(s_, d[t:])].append(path[t])
                        for k, v in cls.items():
                            bad = sum(not interval(zs) for zs in v.values())
                            NONCONVEX[k][0] += bad
                            NONCONVEX[k][1] += bad > 0
                            NONCONVEX[k][2] += len(v)
                            if bad and (NONCONVEX[k][3] is None or len(L) < len(NONCONVEX[k][3][0])):
                                NONCONVEX[k][3] = (L, lo, hi)
                        check("W3 strict departure classes are row intervals",
                              all(interval(zs) for zs in cls["dep strict"].values()), (L, lo, hi))
    print(f"W3 (column, base) cases: {cases}")
    print(f"W3 species-level departure nodes < row-coordinate nodes in {excess_nodes} cases (first {first_excess});"
          f" species cells < row cells in {excess_cells}")
    for k, (bad, ncase, ncls, first) in NONCONVEX.items():
        print(f"W3 {k}: {ncls} exterior classes, {bad} not row intervals, in {ncase} cases (a smallest: {first})")
    check("W3 strict arrival non-convexity witnessed", NONCONVEX["arr strict"][0] > 0)
    # the mibz2 witness
    L, lo, hi = "babaa", 3, 5
    LF = lf_of(L)
    print(f"W3 mibz2 witness L={L} B=[{lo},{hi}): LF={LF}")


if __name__ == "__main__":
    w1()
    w2()
    w3()
    print()
    for k in sorted(COUNT):
        print(f"{COUNT[k]:>9}  {k}")
    print(f"total checks {sum(COUNT.values())}; failures {len(FAIL)}")
    for f in FAIL[:10]:
        print("FAIL", f)
