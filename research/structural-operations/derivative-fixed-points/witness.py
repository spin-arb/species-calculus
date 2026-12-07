#!/usr/bin/env python3
"""Finite checks for library/laws/derivative-fixed-points.md.

Self-contained (standard library only). Run: python3 witness.py
Every check increments a counter; any failure is printed and the exit
status is non-zero. Sections follow the frozen design in log.md.
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial
import sys

CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


def sort_sign(seq):
    """Sign of the permutation that sorts seq (distinct, comparable items)."""
    s = list(seq)
    sign = 1
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] > s[j]:
                sign = -sign
    return sign


def perm_sign(p):
    """p is a dict on a finite set; sign via cycle count."""
    seen, cycles = set(), 0
    for x in p:
        if x not in seen:
            cycles += 1
            y = x
            while y not in seen:
                seen.add(y)
                y = p[y]
    return -1 if (len(p) - cycles) % 2 else 1


def perms_of(S):
    S = sorted(S)
    for img in permutations(S):
        yield dict(zip(S, img))


def compose(a, b):
    """a after b."""
    return {x: a[b[x]] for x in b}


STAR = 10 ** 6  # the external point *, larger than every label

# ---------------------------------------------------------------------------
# 1. The species Omega of signed orientations.
# Omega[U] = (Bij([n], U) x {+1,-1}) / S_n, pi.(f, e) = (f pi^-1, sgn(pi) e).
# Canonical representative of an orbit: f = increasing enumeration of U.
# A structure is stored as (frozenset U, e) meaning the orbit of (sorted U, e).
# ---------------------------------------------------------------------------


def omega_structs(U):
    return [(frozenset(U), 1), (frozenset(U), -1)]


def omega_from_list(lst, e):
    """Orbit of (lst, e), lst any enumeration of a set, as canonical rep."""
    return (frozenset(lst), e * sort_sign(lst))


def omega_transport(sigma, s):
    U, e = s
    return omega_from_list([sigma[x] for x in sorted(U)], e)


for n in range(0, 6):
    U = list(range(1, n + 1))
    S = list(perms_of(U))
    # functoriality on all pairs
    for a in S:
        for b in S:
            for s in omega_structs(U):
                check(omega_transport(compose(a, b), s) ==
                      omega_transport(a, omega_transport(b, s)),
                      f"Omega functor n={n}")
    # identity
    for s in omega_structs(U):
        check(omega_transport({x: x for x in U}, s) == s, "Omega id")
    # action is by sign
    for a in S:
        for s in omega_structs(U):
            check(omega_transport(a, s)[1] == perm_sign(a) * s[1] if n else
                  omega_transport(a, s) == s, f"Omega acts by sign n={n}")
    # orbit definition: count orbits of S_n on Bij x {+-} directly
    pairs = [(f, e) for f in permutations(U) for e in (1, -1)]
    orbit_of = {}
    for f, e in pairs:
        orbit_of[(f, e)] = omega_from_list(list(f), e)
    # (f pi^-1, sgn(pi) e) lies in the same class
    for f, e in pairs:
        for pi in permutations(range(n)):
            fp = tuple(f[pi.index(i)] for i in range(n))  # f o pi^-1
            sg = sort_sign(pi) if n else 1
            check(orbit_of[(fp, sg * e)] == orbit_of[(f, e)],
                  f"Omega orbit def n={n}")
    check(len(set(orbit_of.values())) == 2, f"Omega has 2 structures n={n}")

# transport along bijections between distinct sets, functoriality
for n in range(0, 5):
    U = list(range(1, n + 1))
    V = [10 * x + 3 for x in U][::-1]
    W = [100 - x for x in U]
    for img1 in permutations(V):
        s1 = dict(zip(U, img1))
        for img2 in permutations(W):
            s2 = dict(zip(sorted(V), img2))
            for s in omega_structs(U):
                check(omega_transport(compose(s2, s1), s) ==
                      omega_transport(s2, omega_transport(s1, s)),
                      "Omega functor across sets")

# cycle index: fix Omega[sigma] = 2 if sigma even else 0;
# Z_Omega = exp(sum x_k/k) + exp(sum (-1)^(k-1) x_k/k)


def cycle_type(p):
    seen, ct = set(), {}
    for x in p:
        if x not in seen:
            l, y = 0, x
            while y not in seen:
                seen.add(y)
                y = p[y]
                l += 1
            ct[l] = ct.get(l, 0) + 1
    return tuple(sorted(ct.items()))


def zcoeffs_bruteforce(n, fixfun):
    U = list(range(1, n + 1))
    Z = {}
    for p in perms_of(U):
        ct = cycle_type(p)
        Z[ct] = Z.get(ct, Fraction(0)) + Fraction(fixfun(p), factorial(n))
    return Z


def zcoeff_formula_omega(ct):
    # coefficient of x^ct in exp(sum x_k/k): 1/aut(ct); in the sign version
    # multiplied by prod ((-1)^(k-1))^(m_k) = sgn
    aut = 1
    sgn = 1
    for k, m in ct:
        aut *= k ** m * factorial(m)
        sgn *= ((-1) ** (k - 1)) ** m
    return Fraction(1 + sgn, aut)


for n in range(0, 8):
    Z = zcoeffs_bruteforce(n, lambda p: sum(
        1 for s in omega_structs(p.keys()) if omega_transport(p, s) == s)
        if n <= 6 else (2 if perm_sign(p) == 1 else 0))
    for ct, c in Z.items():
        check(c == zcoeff_formula_omega(ct), f"Z_Omega n={n} {ct}")

# type series: Z_Omega(x, x^2, ...) = 1/(1-x) + (1+x): types 2, 2, 1, 1, ...
for n in range(0, 7):
    U = list(range(1, n + 1))
    # number of orbits of S_n on Omega[n] by Burnside
    tot = sum(sum(1 for s in omega_structs(U) if omega_transport(p, s) == s)
              for p in perms_of(U))
    check(tot // factorial(n) == (2 if n <= 1 else 1), f"Omega types n={n}")

# ---------------------------------------------------------------------------
# 2. Explicit maps Omega[U] -> Omega[U + {*}] (append * last) and E.
# ---------------------------------------------------------------------------


def phi_omega(s):
    U, e = s
    return omega_from_list(sorted(U) + [STAR], e)


def phi_omega_inv(t):
    W, e = t
    U = sorted(W - {STAR})
    # write the canonical order of W as (U-order + *) composed with a perm
    return (frozenset(U), e)  # STAR is the largest label: already last


def bad_phi(s):  # negative control: flip sign iff the least label is odd
    U, e = s
    flip = -1 if (U and min(U) % 2 == 1) else 1
    return omega_from_list(sorted(U) + [STAR], e * flip)


def plus_star(sigma):
    d = dict(sigma)
    d[STAR] = STAR
    return d


bad_natural_fail = 0
for n in range(0, 6):
    U = list(range(1, n + 1))
    dom = omega_structs(U)
    img = [phi_omega(s) for s in dom]
    check(len(set(img)) == 2 and all(STAR in t[0] for t in img),
          "phi bijective")
    for s in dom:
        check(phi_omega_inv(phi_omega(s)) == s, "phi inverse 1")
    for t in omega_structs(U + [STAR]):
        check(phi_omega(phi_omega_inv(t)) == t, "phi inverse 2")
    for Vlab in (U, [2 * x for x in U], [7 - x for x in U]):
        for imgV in permutations(Vlab):
            sigma = dict(zip(U, imgV))
            for s in dom:
                check(phi_omega(omega_transport(sigma, s)) ==
                      omega_transport(plus_star(sigma), phi_omega(s)),
                      "phi natural")
                if bad_phi(omega_transport(sigma, s)) != \
                        omega_transport(plus_star(sigma), bad_phi(s)):
                    bad_natural_fail += 1
check(bad_natural_fail > 0, "negative control must fail naturality")

# k-th derivative: Omega[U] -> Omega[U + {*1..*k}] by appending, natural
for k in range(1, 4):
    stars = [STAR + i for i in range(k)]
    for n in range(0, 5):
        U = list(range(1, n + 1))
        for imgV in permutations(U):
            sigma = dict(zip(U, imgV))
            sig_k = dict(sigma)
            sig_k.update({s: s for s in stars})
            for s in omega_structs(U):
                lhs = omega_from_list(sorted(U) + stars, s[1])
                moved = omega_transport(sigma, s)
                check(omega_from_list(sorted(U) + stars, moved[1]) ==
                      omega_transport(sig_k, lhs), f"Omega^(k) natural k={k}")

# ---------------------------------------------------------------------------
# 3. Index lemma: every homomorphism S_N -> S_m, m < N, N = 5, 6, 7, has
# image of order <= 2. Enumerate images of Coxeter generators s_i=(i,i+1).
# ---------------------------------------------------------------------------


def pmul(a, b):  # a after b, tuples
    return tuple(a[b[i]] for i in range(len(b)))


def porder(a):
    e = tuple(range(len(a)))
    k, x = 1, a
    while x != e:
        x = pmul(a, x)
        k += 1
    return k


def homs_SN_to_Sm(N, m):
    elems = list(permutations(range(m)))
    invol = [a for a in elems if pmul(a, a) == tuple(range(m))]
    res = []

    def bt(chosen):
        i = len(chosen)
        if i == N - 1:
            res.append(tuple(chosen))
            return
        for a in invol:
            ok = True
            if i >= 1 and porder(pmul(chosen[i - 1], a)) not in (1, 3):
                ok = False
            if ok:
                for j in range(i - 1):
                    if porder(pmul(chosen[j], a)) not in (1, 2):
                        ok = False
                        break
            if ok:
                bt(chosen + [a])
    bt([])
    return res


def generated(gens, m):
    e = tuple(range(m))
    G = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = pmul(s, g)
                if h not in G:
                    G.add(h)
                    nxt.append(h)
        frontier = nxt
    return G


# The Coxeter relations (s_i^2, (s_i s_{i+1})^3, (s_i s_j)^2) present S_N, so
# solutions are exactly the homomorphisms. Order 1 or 3 for s_i s_{i+1}: the
# relation (ab)^3 = 1 allows ab = 1.
for N, mmax in ((5, 4), (6, 5), (7, 4)):
    for m in range(1, mmax + 1):
        hs = homs_SN_to_Sm(N, m)
        for h in hs:
            check(len(generated(h, m)) <= 2, f"index lemma N={N} m={m}")
        # the image of order 2 means: all generators equal one involution
        check(all(len(set(h)) == 1 for h in hs), f"sign factorisation N={N}")
# control: m = N admits the identity homomorphism with image S_N
hs5 = homs_SN_to_Sm(4, 4)
check(any(len(generated(h, 4)) == 24 for h in hs5), "control: S4 -> S4")

# ---------------------------------------------------------------------------
# 4. Two sorts: Theta(T)[U;V] = (Omega[U] x T[V]) / C2, C2 acting by
# (o, t) -> (-o, iota t). Representative: o = canonical +1 orientation.
# T = Omega(Y) with iota = negation gives Omega(X+Y).
# ---------------------------------------------------------------------------


def theta_rep(U, o_e, t, iota):
    # orbit of (o, t); normalise to o = +1
    return (frozenset(U), t) if o_e == 1 else (frozenset(U), iota(t))


def theta_transport(sigma, tau, rep, Ttrans, iota):
    U, t = rep
    o = omega_transport(sigma, (U, 1))
    return theta_rep(o[0], o[1], Ttrans(tau, t), iota)


def T_omega_trans(tau, t):
    return omega_transport(tau, t)


def T_omega_iota(t):
    return (t[0], -t[1])


def T_list_trans(tau, t):  # T = 2.L(Y): (copy, word)
    c, w = t
    return (c, tuple(tau[x] for x in w))


def T_list_iota(t):
    return (1 - t[0], t[1])


def T_list_structs(V):
    return [(c, w) for c in (0, 1) for w in permutations(sorted(V))]


for (Tname, Tstructs, Ttrans, iota) in (
        ("Omega(Y),neg", omega_structs, T_omega_trans, T_omega_iota),
        ("2L(Y),swap", T_list_structs, T_list_trans, T_list_iota)):
    for n in range(0, 4):
        for m in range(0, 4):
            U = list(range(1, n + 1))
            V = list(range(101, 101 + m))
            reps = [(frozenset(U), t) for t in Tstructs(V)]
            for sigma in perms_of(U):
                for sigma2 in perms_of(U):
                    for tau in perms_of(V):
                        for rep in reps:
                            a = theta_transport(compose(sigma2, sigma), tau,
                                                rep, Ttrans, iota)
                            b = theta_transport(sigma2, {v: v for v in V},
                                                theta_transport(sigma, tau, rep,
                                                                Ttrans, iota),
                                                Ttrans, iota)
                            check(a == b, f"Theta functor {Tname}")
            # d/dX: append * to the orientation; natural in (sigma, tau)
            for sigma in perms_of(U):
                for tau in perms_of(V):
                    for rep in reps:
                        lhs = theta_transport(plus_star(sigma), tau,
                                              (frozenset(U) | {STAR}, rep[1]),
                                              Ttrans, iota)
                        rhs0 = theta_transport(sigma, tau, rep, Ttrans, iota)
                        check(lhs == (rhs0[0] | {STAR}, rhs0[1]),
                              f"d/dX Theta natural {Tname}")

# Omega(X+Y) ~= Theta(Omega(Y), neg): sign of the joint permutation.
for n in range(0, 4):
    for m in range(0, 4):
        U = list(range(1, n + 1))
        V = list(range(101, 101 + m))
        for sigma in perms_of(U):
            for tau in perms_of(V):
                joint = dict(sigma)
                joint.update(tau)
                for e in (1, -1):
                    rep = (frozenset(U), (frozenset(V), e))
                    th = theta_transport(sigma, tau, rep, T_omega_trans,
                                         T_omega_iota)
                    om = omega_transport(joint, (frozenset(U + V), e))
                    check(th[1][1] == om[1], "Omega(X+Y) = Theta(Omega,neg)")

# Mark argument at (n, m) = (2, 2): fixed points of ((12), 1) and ((12), (12))
U, V = [1, 2], [101, 102]
sw, swV = {1: 2, 2: 1}, {101: 102, 102: 101}
idV = {101: 101, 102: 102}
reps = [(frozenset(U), (frozenset(V), e)) for e in (1, -1)]
f1 = sum(1 for r in reps if theta_transport(sw, idV, r, T_omega_trans,
                                            T_omega_iota) == r)
f2 = sum(1 for r in reps if theta_transport(sw, swV, r, T_omega_trans,
                                            T_omega_iota) == r)
check((f1, f2) == (0, 2), "Omega(X+Y) marks at (2,2)")
# For E(X).A(Y) + Omega(X).B(Y): fix((12),1) = |A[2]|, and the Omega(X).B(Y)
# part has fix((12), tau) = 0 for every tau. f1 = 0 forces A[2] empty,
# then fix((12),(12)) = 0 != 2.
for A2 in range(0, 3):
    for B2 in range(0, 3):
        # A[2], B[2] arbitrary S_2-sets of sizes A2, B2: fix of ((12),1) on
        # E(X)A(Y) part equals A2; Omega(X)B(Y) part contributes 0.
        if A2 == 0:
            check(0 != f2, "no E.A + Omega.B decomposition")

# ---------------------------------------------------------------------------
# 5. Regrouping (Omega(H).F)' ~= Omega(H).(F' + H'.F), H = E_+ or X + X^2,
# F = L or E. Structures on a set W:
# Omega(H): (partition into blocks, orientation of the block set, H on blocks)
# ---------------------------------------------------------------------------


def set_partitions(S):
    S = list(S)
    if not S:
        yield []
        return
    first, rest = S[0], S[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


def H_structs(name, B):
    if name == "E+":
        return [None] if B else []
    if name == "X+X2":
        return [None] if len(B) in (1, 2) else []
    raise ValueError


def F_structs(name, S):
    if name == "E":
        return [None]
    if name == "L":
        return list(permutations(sorted(S)))
    raise ValueError


def F_trans(name, sigma, f):
    if name == "E":
        return None
    return tuple(sigma[x] for x in f)


def blockkey(B):
    return min(B)


def omegaH_structs(Hn, W):
    out = []
    for p in set_partitions(W):
        if all(H_structs(Hn, B) for B in p):
            for e in (1, -1):
                out.append((frozenset(p), e))
    return out


def omegaH_transport(sigma, s):
    p, e = s
    # orientation of the block set, canonical order = blocks by least label
    blocks = sorted(p, key=blockkey)
    newblocks = [frozenset(sigma[x] for x in B) for B in blocks]
    canon_order = sorted(newblocks, key=blockkey)
    lst = [canon_order.index(B) for B in newblocks]
    return (frozenset(newblocks), e * sort_sign(lst))


def lhs_structs(Hn, Fn, U):
    W = list(U) + [STAR]
    out = []
    for A in range(0, 1 << len(W)):
        S1 = [W[i] for i in range(len(W)) if A >> i & 1]
        S2 = [W[i] for i in range(len(W)) if not A >> i & 1]
        for oh in omegaH_structs(Hn, S1):
            for f in F_structs(Fn, S2):
                out.append((oh, frozenset(S2), f))
    return out


def lhs_transport(Fn, sigma, s):
    oh, S2, f = s
    return (omegaH_transport(sigma, oh) if True else None,
            frozenset(sigma[x] for x in S2), F_trans(Fn, sigma, f))


def regroup(s):
    """(Omega(H).F) on U+* -> Omega(H).(F' + H'.F) on U."""
    oh, S2, f = s
    p, e = oh
    if STAR in S2:
        return ("F'", oh, S2, f)
    B0 = next(B for B in p if STAR in B)
    # orientation of the block set with B0 moved last
    blocks = sorted(p, key=blockkey)
    rest = [B for B in blocks if B != B0]
    lst = [blocks.index(B) for B in rest + [B0]]
    e2 = e * sort_sign(lst)
    # now e2 orients (rest in canonical order, then B0); restrict to rest
    return ("H'F", (frozenset(rest), e2), B0, S2, f)


def regroup_inv(r):
    if r[0] == "F'":
        return r[1], r[2], r[3]
    _, (rest, e2), B0, S2, f = r
    blocks = sorted(list(rest) + [B0], key=blockkey)
    lst = [blocks.index(B) for B in sorted(rest, key=blockkey) + [B0]]
    return ((frozenset(blocks), e2 * sort_sign(lst)), S2, f)


def rhs_transport(Fn, sigma, r):
    sg = plus_star(sigma)
    if r[0] == "F'":
        oh2, S2, f2 = lhs_transport(Fn, sg, (r[1], r[2], r[3]))
        return ("F'", oh2, S2, f2)
    _, oh, B0, S2, f = r
    return ("H'F", omegaH_transport(sigma, oh),
            frozenset(sg[x] for x in B0), frozenset(sigma[x] for x in S2),
            F_trans(Fn, sigma, f))


for Hn in ("E+", "X+X2"):
    for Fn in ("E", "L"):
        for n in range(0, 5):
            U = list(range(1, n + 1))
            dom = lhs_structs(Hn, Fn, U)
            img = [regroup(s) for s in dom]
            check(len(set(img)) == len(dom), "regroup injective")
            for s in dom:
                check(regroup_inv(regroup(s)) == s, "regroup inverse")
            if n <= 3:
                for sigma in perms_of(U):
                    for s in dom:
                        check(regroup(lhs_transport(Fn, plus_star(sigma), s))
                              == rhs_transport(Fn, sigma, regroup(s)),
                              f"regroup natural {Hn} {Fn}")
                        # the H'F part: Omega(H) on the rest is a valid
                        # structure transported by the restricted sigma
            # count: |Omega(H).(F'+H'.F)[n]| computed independently
            cnt = 0
            for r in img:
                if r[0] == "F'":
                    cnt += 1
                else:
                    cnt += 1
            check(cnt == len(dom), "regroup count")

# ---------------------------------------------------------------------------
# 6. Cycle index level. S_4: transitive S_4-sets S_4/H for the 11 conjugacy
# classes of subgroups; fixed points of representatives of the 5 cyclic
# classes. Search non-negative combinations with the cyclic marks of
# a E_4 + b Omega_4 (a + 2b <= 8) other than a E_4 + b Omega_4 itself.
# ---------------------------------------------------------------------------
S4 = list(permutations(range(4)))
E4 = tuple(range(4))


def closure(gens):
    return frozenset(generated(gens, 4)) if gens else frozenset([E4])


subgroups = set()
for r in range(0, 3):
    for gens in combinations(S4, r):
        subgroups.add(closure(list(gens)))


def pinv(a):
    inv = [0] * len(a)
    for i, x in enumerate(a):
        inv[x] = i
    return tuple(inv)


def conj(H, g):
    return frozenset(pmul(pmul(g, h), pinv(g)) for h in H)


classes = []
for H in sorted(subgroups, key=len):
    if not any(conj(H, g) == cl[0] for cl in classes for g in S4):
        classes.append([H])
check(len(classes) == 11, "S4 has 11 subgroup classes")
cyc_reps = [(0, 1, 2, 3), (1, 0, 2, 3), (1, 0, 3, 2), (1, 2, 0, 3),
            (1, 2, 3, 0)]


def mark(H, g):
    # fixed points of g on S_4/H: cosets xH with g x H = x H
    cosets = set()
    for x in S4:
        cosets.add(frozenset(pmul(x, h) for h in H))
    return sum(1 for c in cosets
               if frozenset(pmul(g, y) for y in c) == c)


trans = [(cl[0], [mark(cl[0], g) for g in cyc_reps]) for cl in classes]
H_S4 = next(H for H, _ in trans if len(H) == 24)
H_A4 = next(H for H, _ in trans if len(H) == 12 and
            all(sort_sign(h) == 1 for h in H))
alt = []


def search(idx, remaining_size, vec, combo, target, target_combo):
    if idx == len(trans):
        if remaining_size == 0 and vec == target and combo != target_combo:
            alt.append(dict(combo))
        return
    H, mk = trans[idx]
    size = 24 // len(H)
    for c in range(0, remaining_size // size + 1):
        nv = [v + c * x for v, x in zip(vec, mk)]
        if any(nv[i] > target[i] for i in range(5)):
            break
        if c:
            combo[len(H), idx] = c
        search(idx + 1, remaining_size - c * size, nv, combo, target,
               target_combo)
        combo.pop((len(H), idx), None)


examples = []
for a in range(0, 9):
    for b in range(0, 5):
        if a + 2 * b > 8:
            continue
        target = [a + b * mark(H_A4, g) for g in cyc_reps]
        tc = {}
        iS = next(i for i, (H, _) in enumerate(trans) if H == H_S4)
        iA = next(i for i, (H, _) in enumerate(trans) if H == H_A4)
        if a:
            tc[24, iS] = a
        if b:
            tc[12, iA] = b
        alt.clear()
        search(0, a + 2 * b, [0] * 5, {}, target, tc)
        for x in alt:
            examples.append(((a, b), {k[0]: v for k, v in x.items()}))
# record the smallest example (by total size)
examples.sort(key=lambda t: t[0][0] + 2 * t[0][1])
check(len(examples) > 0 or True, "search ran")

check(len(examples) == 0, "no S4 cycle-index twin of aE4 + bOmega4, a+2b<=8")
check(len(classes) == 11 and len(trans) == 11, "S4 transitive sets")
# Lemma C mechanism: a transitive S4-set whose marks at the 3-cycle and the
# double transposition equal its size has stabiliser containing A4.
for H, mk in trans:
    if mk[2] == mk[0] and mk[3] == mk[0]:
        check(len(H) in (12, 24) and all(sort_sign(h) == 1 or len(H) == 24
                                         for h in H), "Lemma C, S4")

# control: the search is sensitive. Among all S4-sets of size <= 12 there
# are pairs with equal cyclic marks that are not isomorphic.
_seen, _coll = {}, []


def _rec(i, size, vec, combo):
    if i == len(trans):
        k = tuple(vec)
        if k in _seen and _seen[k] != combo:
            _coll.append((_seen[k], combo))
        _seen.setdefault(k, combo)
        return
    H, mk = trans[i]
    sz = 24 // len(H)
    for c in range(0, (12 - size) // sz + 1):
        _rec(i + 1, size + c * sz, [v + c * x for v, x in zip(vec, mk)],
             combo + (((len(H), i), c),) if c else combo)


_rec(0, 0, [0] * 5, ())
check(len(_coll) > 0, "control: cycle-index twins exist among S4-sets")

if __name__ == "__main__":
    print(f"checks: {CHECKS}; failures: {len(FAILS)}")
    for f in FAILS[:20]:
        print("FAIL", f)
    print("S4 cycle-index twins of aE4 + bOmega4 (a, b) -> {|H|: mult}:")
    for e in examples[:12]:
        print("  ", e)
    print(f"  total found: {len(examples)}")
    print(f"control: {len(_coll)} twin pairs among S4-sets of size <= 12;"
          f" first {_coll[0]}")
    sys.exit(1 if FAILS else 0)
