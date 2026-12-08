#!/usr/bin/env python3
"""Witness for library/laws/context-derivation.md.

Derivation of a cyclic text at a context w as de-substitution through the
return code R_w.  Run: python3 -I witness.py [--mutate NAME]
Mutations: no-autocorr, linear-occ, no-trailing-w.
Everything is computed from explicit structures; no external table is used.
"""
import itertools, random, sys
from fractions import Fraction
from math import gcd, factorial

MUT = None
if "--mutate" in sys.argv:
    MUT = sys.argv[sys.argv.index("--mutate") + 1]

CHECKS = 0
FAIL = 0
SECTION = {}


def check(cond, sec, msg=""):
    global CHECKS, FAIL
    CHECKS += 1
    SECTION[sec] = SECTION.get(sec, 0) + 1
    if not cond:
        FAIL += 1
        if FAIL <= 10:
            print("FAIL", sec, msg)


# ---------------------------------------------------------------- words

def periodic_prefix(word, start, length):
    """prefix of the infinite periodic reading of cyclic word from start"""
    n = len(word)
    return tuple(word[(start + i) % n] for i in range(length))


def cyclic_occ(word, w):
    """positions p of the cyclic word at which the periodic reading begins with w"""
    n, m = len(word), len(w)
    if MUT == "linear-occ":
        return [p for p in range(n) if p + m <= n and tuple(word[p:p + m]) == w]
    return [p for p in range(n) if periodic_prefix(word, p, m) == w]


def in_R(u, w):
    """independent membership test: u nonempty, u.w has w only at 0 and |u|"""
    if len(u) == 0:
        return False
    s = tuple(u) + tuple(w)
    m = len(w)
    occ = [p for p in range(len(s) - m + 1) if s[p:p + m] == w]
    return occ == [0, len(u)]


def all_words(alph, n):
    return itertools.product(alph, repeat=n)


# ------------------------------------------------- series (Fractions, truncated)

N_SER = 16


def s_mul(a, b, N=N_SER):
    c = [Fraction(0)] * (N + 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b[:N + 1 - i]):
            c[i + j] += x * y
    return c


def s_inv(a, N=N_SER):
    assert a[0] != 0
    b = [Fraction(0)] * (N + 1)
    b[0] = 1 / Fraction(a[0])
    for n in range(1, N + 1):
        s = sum(a[k] * b[n - k] for k in range(1, min(n, len(a) - 1) + 1))
        b[n] = -s / a[0]
    return b


def s_log(a, N=N_SER):
    """log of a series with a[0] = 1"""
    assert a[0] == 1
    da = [k * a[k] for k in range(1, len(a))] + [0]
    q = s_mul(da, s_inv(a, N), N)
    out = [Fraction(0)] * (N + 1)
    for k in range(1, N + 1):
        out[k] = q[k - 1] / k
    return out


def autocorr(w):
    m = len(w)
    return [p for p in range(m) if all(w[i] == w[i + p] for i in range(m - p))]


def P_series(w, k, N=N_SER):
    """P_w(x) = c_w(x) + x^m/(1 - kx): words u with u.w beginning with w"""
    m = len(w)
    a = [Fraction(0)] * (N + 1)
    periods = autocorr(w) if MUT != "no-autocorr" else [0]
    for p in periods:
        if p <= N:
            a[p] += 1
    for j in range(m, N + 1):
        a[j] += Fraction(k) ** (j - m)
    return a


def R_series(w, k, N=N_SER):
    P = P_series(w, k, N)
    Pi = s_inv(P, N)
    return [Fraction(1 if i == 0 else 0) - Pi[i] for i in range(N + 1)]


def phi(n):
    return sum(1 for i in range(1, n + 1) if gcd(i, n) == 1)


def necklace_formula(w, k, N):
    """sum_d phi(d)/d log P_w(x^d)"""
    out = [Fraction(0)] * (N + 1)
    for d in range(1, N + 1):
        P = P_series(w, k, N // d)
        L = s_log(P, N // d)
        for j in range(1, N // d + 1):
            out[j * d] += Fraction(phi(d), d) * L[j]
    return out


def canon(word):
    n = len(word)
    return min(tuple(word[i:] + word[:i]) for i in range(n))


# ======================================================= S1: the isomorphism

def labelled_cycles(n):
    """cyclic permutations of [n] as successor dicts"""
    if n == 0:
        return
    for rest in itertools.permutations(range(1, n)):
        order = (0,) + rest
        yield {order[i]: order[(i + 1) % n] for i in range(n)}


def read_from(nxt, col, start, length):
    out, x = [], start
    for _ in range(length):
        out.append(col[x])
        x = nxt[x]
    return tuple(out)


def cut(nxt, col, w):
    """Phi: coloured cycle with w occurring -> C(R_w)-structure
    returned as frozenset of (block, next_block); a block is a tuple of labels"""
    n = len(nxt)
    m = len(w)
    occ = [x for x in nxt if (read_from(nxt, col, x, m) == w if MUT != "linear-occ" else False)]
    if MUT == "linear-occ":
        # occurrences read without wrapping past label 0's predecessor (a linear cut)
        order = [0]
        while len(order) < n:
            order.append(nxt[order[-1]])
        word = tuple(col[x] for x in order)
        occ = [order[p] for p in cyclic_occ(word, w)]
    if not occ:
        return None
    occset = set(occ)
    blocks = []
    for x in occ:
        b = [x]
        y = nxt[x]
        while y not in occset:
            b.append(y)
            y = nxt[y]
        blocks.append((tuple(b), y))
    start_of = {b[0]: b for b, _ in blocks}
    return frozenset((b, start_of[y]) for b, y in blocks)


def glue(struct):
    """Psi: C(R_w)-structure -> successor dict"""
    nxt = {}
    for b, nb in struct:
        for i in range(len(b) - 1):
            nxt[b[i]] = b[i + 1]
        nxt[b[-1]] = nb[0]
    return nxt


def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def CR_structures(n, alph, w):
    """independent enumeration of C(R_w)[n] with colourings:
    yields (frozenset of (block,nextblock), colouring dict)"""
    for part in set_partitions(range(n)):
        blockopts = []
        for B in part:
            opts = []
            for perm in itertools.permutations(B):
                for cols in all_words(alph, len(B)):
                    if in_R(cols, w):
                        opts.append((perm, cols))
            blockopts.append(opts)
        r = len(part)
        for choice in itertools.product(*blockopts):
            blocks = [c[0] for c in choice]
            col = {}
            for perm, cols in choice:
                for x, a in zip(perm, cols):
                    col[x] = a
            # cyclic orders on the r blocks: fix block 0 first
            for rest in itertools.permutations(range(1, r)):
                order = (0,) + rest
                struct = frozenset((blocks[order[i]], blocks[order[(i + 1) % r]]) for i in range(r))
                yield struct, tuple(sorted(col.items()))


def relabel_struct(struct, sig):
    return frozenset((tuple(sig[x] for x in b), tuple(sig[x] for x in nb)) for b, nb in struct)


def s1_isomorphism(alph, wlist, nmax):
    for w in wlist:
        for n in range(1, nmax + 1):
            images = set()
            count_w = 0
            gens = []
            if n >= 2:
                gens.append({**{i: i for i in range(n)}, 0: 1, 1: 0})
                gens.append({i: (i + 1) % n for i in range(n)})
            for nxt in labelled_cycles(n):
                for cols in all_words(alph, n):
                    col = dict(enumerate(cols))
                    st = cut(nxt, col, w)
                    if st is None:
                        continue
                    count_w += 1
                    key = (st, tuple(sorted(col.items())))
                    images.add(key)
                    # Psi o Phi = id
                    check(glue(st) == nxt, "S1 psi.phi", (w, n))
                    # blocks are R_w words
                    for b, _ in st:
                        check(in_R(tuple(col[x] for x in b), w), "S1 blocks in R", (w, b))
                    # naturality on generators
                    for sig in gens:
                        nxt2 = {sig[x]: sig[nxt[x]] for x in nxt}
                        col2 = {sig[x]: col[x] for x in col}
                        st2 = cut(nxt2, col2, w)
                        check(st2 == relabel_struct(st, sig), "S1 naturality", (w, n))
            indep = set()
            for st, colt in CR_structures(n, alph, w):
                indep.add((st, colt))
                col = dict(colt)
                nxt = glue(st)
                # Phi o Psi = id
                check(cut(nxt, col, w) == st, "S1 phi.psi", (w, n))
            check(images == indep, "S1 image = C(R_w)", (w, n, len(images), len(indep)))
            check(count_w == len(indep), "S1 counts", (w, n))


# ======================================== S2: series of R_w and necklace counts

def s2_series(alph, wlist, nmax_code, nmax_neck):
    k = len(alph)
    for w in wlist:
        R = R_series(w, k, nmax_code)
        for n in range(0, nmax_code + 1):
            cnt = sum(1 for u in all_words(alph, n) if in_R(u, w))
            check(R[n] == cnt, "S2 R_w series", (w, n, R[n], cnt))
        # P_w = 1/(1 - R_w) counts u with u.w beginning with w (= R_w*)
        P = P_series(w, k, nmax_code)
        for n in range(0, nmax_code + 1):
            cnt = sum(1 for u in all_words(alph, n) if (tuple(u) + w)[:len(w)] == w)
            check(P[n] == cnt, "S2 P_w series", (w, n))
        # necklaces (types of C(kX) containing w) and labelled words with a cyclic occurrence
        F = necklace_formula(w, k, nmax_neck)
        L = s_log(P_series(w, k, nmax_neck), nmax_neck)
        for n in range(1, nmax_neck + 1):
            seen = set()
            words_with = 0
            for u in all_words(alph, n):
                if cyclic_occ(u, w) if MUT != "linear-occ" else [p for p in range(n) if periodic_prefix(u, p, len(w)) == w]:
                    words_with += 1
                    seen.add(canon(u))
            check(F[n] == len(seen), "S2 necklaces", (w, n, F[n], len(seen)))
            check(n * L[n] == words_with, "S2 labelled", (w, n, n * L[n], words_with))


# ===================================== S3: period exponent, rows and their order

def derive(word, w):
    """D_w on an (unlabelled) cyclic word given as a tuple, read from its first occurrence:
    returns (list of occurrence positions, list of blocks)"""
    occ = cyclic_occ(word, w)
    n = len(word)
    blocks = []
    for i, p in enumerate(occ):
        q = occ[(i + 1) % len(occ)]
        L = (q - p) % n or n
        blocks.append(tuple(word[(p + j) % n] for j in range(L)))
    return occ, blocks


def exponent(seq):
    n = len(seq)
    for d in range(1, n + 1):
        if n % d == 0 and all(seq[i] == seq[i % d] for i in range(n)):
            return n // d
    return 1


def s3_rows(alph, wlist, trials, rng):
    for w in wlist:
        for _ in range(trials):
            n = rng.randint(1, 18)
            if rng.random() < 0.3:
                base = tuple(rng.choice(alph) for _ in range(rng.randint(1, 4)))
                word = (base * n)[:max(n, len(base))]
                word = base * (max(1, n // len(base)))
            else:
                word = tuple(rng.choice(alph) for _ in range(n))
            n = len(word)
            occ, blocks = derive(word, w)
            if not occ:
                continue
            r = len(blocks)
            # period exponent preserved (automorphisms of the labelled structures agree)
            check(exponent(word) == exponent(blocks), "S3 exponent", (word, w))
            # complete return words form a prefix code
            crw = [b + w for b in set(blocks)]
            for a, b in itertools.combinations(crw, 2):
                check(a[:len(b)] != b and b[:len(a)] != a, "S3 prefix code")
            # occurrence-pointed text = linear sequence of blocks starting there (L_+(R_w))
            for i, p in enumerate(occ):
                lin = sum((blocks[(i + j) % r] for j in range(r)), ())
                check(lin == tuple(word[(p + j) % n] for j in range(n)), "S3 occurrence-pointed")
            # order of w-rows = order of derived rows, letters ordered by u.w
            def text_key(p):
                return periodic_prefix(word, p, n)
            def der_key(i):
                return tuple(blocks[(i + j) % r] + w for j in range(r))
            for i, j in itertools.combinations(range(r), 2):
                a, b = text_key(occ[i]), text_key(occ[j])
                c, d = der_key(i), der_key(j)
                check((a < b) == (c < d) and (a == b) == (c == d), "S3 row order", (word, w))
            # position-pointed text = (block with a point) x (remaining blocks as a list): chain rule
            pairs = set()
            for i in range(r):
                for off in range(len(blocks[i])):
                    pairs.add((i, off))
            check(len(pairs) == n, "S3 chain rule count")


def s3_order_by_u_alone():
    """ordering derived letters by u alone (not u.w) fails: w = b, cyclic text bba"""
    word, w = ("b", "b", "a"), ("b",)
    occ, blocks = derive(word, w)
    check(occ == [0, 1] and blocks == [("b",), ("b", "a")], "S3 order by u fails")
    row0, row1 = periodic_prefix(word, 0, 3), periodic_prefix(word, 1, 3)
    check(row1 < row0, "S3 order by u fails")
    check(blocks[1] + w < blocks[0] + w and not (blocks[1] < blocks[0]), "S3 order by u fails")


def s3_chain_labelled(alph, wlist, nmax):
    """explicit bijection C(R)^. <-> L(R) . R^. on labelled structures, with naturality"""
    for w in wlist:
        for n in range(1, nmax + 1):
            gens = [{i: (i + 1) % n for i in range(n)}]
            if n >= 2:
                gens.append({**{i: i for i in range(n)}, 0: 1, 1: 0})
            seen = set()
            for nxt in labelled_cycles(n):
                for cols in all_words(alph, n):
                    col = dict(enumerate(cols))
                    st = cut(nxt, col, w)
                    if st is None:
                        continue
                    succ = dict(st)
                    for x in range(n):
                        B = next(b for b, _ in st if x in b)
                        lst, b = [], succ[B]
                        while b != B:
                            lst.append(b)
                            b = succ[b]
                        img = ((B, x), tuple(lst), cols)
                        check(img not in seen, "S3 chain injective")
                        seen.add(img)
                        # inverse: rebuild the cycle of blocks
                        order = [B] + lst
                        rebuilt = frozenset((order[i], order[(i + 1) % len(order)]) for i in range(len(order)))
                        check(rebuilt == st, "S3 chain inverse")
                        for sig in gens:
                            B2 = tuple(sig[y] for y in B)
                            l2 = tuple(tuple(sig[y] for y in bb) for bb in lst)
                            nxt2 = {sig[a]: sig[nxt[a]] for a in nxt}
                            col2 = {sig[a]: col[a] for a in col}
                            st2 = cut(nxt2, col2, w)
                            if st2 is None:
                                check(False, "S3 chain naturality", "occurrence lost")
                                continue
                            succ2 = dict(st2)
                            Bs = next(b for b, _ in st2 if sig[x] in b)
                            ls, b = [], succ2[Bs]
                            while b != Bs:
                                ls.append(b)
                                b = succ2[b]
                            check(((Bs, sig[x]), tuple(ls)) == ((B2, sig[x]), l2), "S3 chain naturality")


# ======================================== S4: composition = associativity + code identity

def R_words(alph, w, N):
    out = []
    for n in range(1, N + 1):
        out.extend(u for u in all_words(alph, n) if in_R(u, w))
    return out


def seqs_upto(letters, N):
    """sequences of letters (tuples) with total spelled length <= N, nonempty"""
    res = []
    def rec(cur, length):
        if cur:
            res.append(tuple(cur))
        for a in letters:
            if length + len(a) <= N:
                cur.append(a)
                rec(cur, length + len(a))
                cur.pop()
    rec([], 0)
    return res


def s4_composition(alph, wlist, N, vmax_letters, rng, trials):
    for w in wlist:
        Rw = R_words(alph, w, N)
        derived_seqs = seqs_upto(Rw, N)
        vs = [v for v in seqs_upto(Rw, 6) if len(v) <= vmax_letters]
        for v in vs:
            eta_v = sum(v, ())
            u = eta_v + (w if MUT != "no-trailing-w" else ())
            if len(u) == 0:
                continue
            Ru = set(x for x in R_words(alph, u, N))
            # R_v over the derived alphabet, by the same membership test at letter level
            img = set()
            for s in derived_seqs:
                if in_R(s, v):
                    img.add(sum(s, ()))
            check(img == Ru, "S4 code identity", (w, v, len(img), len(Ru)))
        # D_v(D_w(T)) = D_u(T) on random texts, at the level of positions
        for _ in range(trials):
            n = rng.randint(2, 30)
            word = tuple(rng.choice(alph) for _ in range(n))
            occ, blocks = derive(word, w)
            if len(blocks) < 1:
                continue
            r = len(blocks)
            dl = rng.randint(1, min(3, r))
            st = rng.randrange(r)
            v = tuple(blocks[(st + j) % r] for j in range(dl))
            u = sum(v, ()) + (w if MUT != "no-trailing-w" else ())
            docc = cyclic_occ(tuple(blocks), v)
            pos_from_derived = sorted(occ[j] for j in docc)
            check(pos_from_derived == cyclic_occ(word, u), "S4 occurrences", (word, w, v))


# ================================================ S5: Leibniz (derivative reading)

def occ_linear(word, w):
    return [p for p in range(len(word) - len(w) + 1) if word[p:p + len(w)] == w]


def s5_leibniz(alph, nmax):
    """occurrences in s.t = occ(s) + |s|+occ(t) (Leibniz) iff |w| = 1"""
    for m in range(1, 4):
        for w in all_words(alph, m):
            holds = True
            for a in range(0, nmax + 1):
                for b in range(0, nmax + 1 - a):
                    for s in all_words(alph, a):
                        for t in all_words(alph, b):
                            lhs = occ_linear(s + t, w)
                            rhs = occ_linear(s, w) + [a + p for p in occ_linear(t, w)]
                            if lhs != rhs:
                                holds = False
            check(holds == (m == 1), "S5 Leibniz iff |w|=1", w)


def main():
    rng = random.Random(20261208)
    AB = ("a", "b")
    ABC = ("a", "b", "c")
    wl2 = [tuple(x) for m in range(1, 4) for x in all_words(AB, m)]
    wl2_small = [("a",), ("b",), ("a", "a"), ("a", "b"), ("a", "b", "a"), ("a", "a", "b"), ("a", "a", "a")]
    s1_isomorphism(AB, wl2_small, 5 if MUT else 6)
    s1_isomorphism(ABC, [("a",), ("a", "b"), ("a", "a")], 4)
    s2_series(AB, [tuple(x) for m in range(1, 5) for x in all_words(AB, m)], 12, 10 if MUT else 14)
    s2_series(ABC, [tuple(x) for m in range(1, 4) for x in all_words(ABC, m)], 8, 9)
    s3_rows(AB, wl2, 150, rng)
    s3_rows(ABC, [("a",), ("a", "b"), ("a", "b", "a")], 150, rng)
    s3_chain_labelled(AB, wl2_small, 5)
    s3_order_by_u_alone()
    s4_composition(AB, wl2, 12, 3, rng, 150)
    s4_composition(ABC, [("a",), ("a", "b")], 8, 2, rng, 100)
    s5_leibniz(AB, 6)
    for k in sorted(SECTION):
        print(f"{k}: {SECTION[k]}")
    print(f"mutation={MUT} checks={CHECKS} failures={FAIL}")


if __name__ == "__main__":
    main()
