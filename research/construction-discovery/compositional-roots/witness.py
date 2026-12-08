"""Finite checks for library/laws/compositional-roots.md.

Species of one degree are S_n-sets, given as multiplicities over conjugacy-class
representatives L of subgroups of S_n (the molecular species X^n/L).  Everything
here is computed from explicit structures or explicit permutation groups; the
record's proofs are not used to produce any expected value.

W1  subgroup classes of S_k, k <= 4 (1, 2, 4, 11).
W2  small-support mark identity ((m,k) = (2,2), (3,2), (2,3): all small-support
    groups found from one generator and from pairs with the first 200 permutations;
    (2,4): four explicit groups, two of them with two orbits): for Q <= S_{mk} moving at most k points,
    |(F∘G)[mk]^Q| = |F[m]| * sum over Q-invariant partitions pi into k-blocks of
    prod_p |G[p]^{Q|p}|, with F∘G built from explicit structures.
W3  decomposition: for (m, k) in (2,2), (2,3), (3,2) and every pair of
    homogeneous F, G with at most 3 orbits and multiplicities <= 2, 1, 1 respectively, F∘G is computed from explicit structures and its
    isomorphism class (multiset of stabiliser conjugacy classes, a complete
    invariant) recorded; whenever F∘G ≅ F'∘G' and |F[m]| = |F'[m]|, (F, G) = (F', G').
W4  boundary: without |F[m]| = |F'[m]| collisions occur (scaling F(cX)∘G = F∘(cG)).
W5  compositional squares in degree 3: A ↦ A∘A has no collision for all
    S_3-sets A with multiplicities <= 3 (marks at 32 subgroups of S_9 from the
    invariant-partition formula, itself checked in W2).
Mutations (each must be detected):
    M1  W3 with labelled counts instead of isomorphism classes -> false collisions.
    M2  W2 counting only partitions with a block containing supp(Q) -> identity fails.
"""
import itertools, sys, time
from math import comb

def compose(p, q):  # (p∘q)(i) = p[q[i]]
    return tuple(p[i] for i in q)

def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

def gen_group(gens, n):
    idt = tuple(range(n)); G = {idt}; fr = [idt]
    while fr:
        nf = []
        for g in fr:
            for s in gens:
                h = compose(s, g)
                if h not in G:
                    G.add(h); nf.append(h)
        fr = nf
    return frozenset(G)

def conj(G, g):
    gi = inverse(g)
    return frozenset(compose(compose(g, h), gi) for h in G)

def canon(G, allS):
    return min(tuple(sorted(conj(G, g))) for g in allS)

def subgroup_reps(k):
    allS = list(itertools.permutations(range(k)))
    seen = {}; 
    for a in allS:
        for b in allS:
            G = gen_group([a, b], k)
            key = canon(G, allS)
            if key not in seen:
                seen[key] = G
    return sorted(seen.values(), key=lambda G: (len(G), sorted(G)))

def mark_mol(L, K, allS):
    """|(S_k/L)^K| = #{g : g^-1 K g <= L} / |L|."""
    c = 0
    for g in allS:
        gi = inverse(g)
        if all(compose(compose(gi, h), g) in L for h in K):
            c += 1
    return c // len(L)

class Deg:
    def __init__(self, k):
        self.k = k
        self.allS = list(itertools.permutations(range(k)))
        self.reps = subgroup_reps(k)
        self.cache = {}
    def mark(self, A, K):
        key = canon(frozenset(K), self.allS)
        if key not in self.cache:
            self.cache[key] = [mark_mol(L, K, self.allS) for L in self.reps]
        return sum(a * b for a, b in zip(A, self.cache[key]))
    def count(self, A):
        return sum(a * len(self.allS) // len(L) for a, L in zip(A, self.reps))

# ---------- explicit structures of F∘G -------------------------------------
def structures_on(D, A, S):
    """Explicit A-structures on the sorted tuple S: (summand index, copy, canonical bijection class)."""
    out = []
    for idx, (mult, L) in enumerate(zip(A, D.reps)):
        if mult == 0: continue
        classes = set()
        for b in itertools.permutations(S):
            classes.add(min(tuple(b[l[i]] for i in range(len(S))) for l in L))
        for c in range(mult):
            for cl in classes:
                out.append((idx, c, cl))
    return out

def canon_struct(D, idx, beta):
    L = D.reps[idx]
    return min(tuple(beta[l[i]] for i in range(len(beta))) for l in L)

def set_partitions_blocks(N, k):
    def rec(rest):
        if not rest: yield []; return
        x = rest[0]
        for c in itertools.combinations(rest[1:], k - 1):
            B = (x,) + c
            r2 = [y for y in rest if y not in B]
            for p in rec(r2): yield [B] + p
    yield from rec(list(range(N)))

def composite(DF, F, DG, G, m, k):
    """All (F∘G)-structures on [mk]: (frozenset of (block, Gstruct)), Fstruct on blocks)."""
    N = m * k; out = []
    for pi in set_partitions_blocks(N, k):
        blocks = tuple(sorted(pi))
        gch = [structures_on(DG, G, B) for B in blocks]
        fst = structures_on(DF, F, blocks)
        for fs in fst:
            for gs in itertools.product(*gch):
                out.append((tuple(zip(blocks, gs)), fs))
    return out

def act(sigma, s, DF, DG):
    bg, (fi, fc, fb) = s
    newbg = []
    img = {}
    for B, (gi, gc, gb) in bg:
        nB = tuple(sorted(sigma[x] for x in B))
        img[B] = nB
        newbg.append((nB, (gi, gc, canon_struct(DG, gi, tuple(sigma[x] for x in gb)))))
    newbg.sort()
    nf = (fi, fc, canon_struct(DF, fi, tuple(img[B] for B in fb)))
    return (tuple(newbg), nf)

def iso_class(structs, N, DF, DG, allSN):
    """Complete invariant: sorted multiset of stabiliser classes (canonical)."""
    idx = {s: i for i, s in enumerate(structs)}
    seen = [False] * len(structs); inv = []
    for i, s in enumerate(structs):
        if seen[i]: continue
        stab = []
        for g in allSN:
            t = act(g, s, DF, DG)
            seen[idx[t]] = True
            if t == s: stab.append(g)
        inv.append(canon(frozenset(stab), allSN))
    return tuple(sorted(inv))

# ---------- invariant-partition mark formula (used by W2, W5) ---------------
def inv_partitions(Q, N, k):
    Ql = list(Q); res = []
    def rec(unc, blocks):
        if not unc: res.append(list(blocks)); return
        x = min(unc); rest = sorted(unc - {x})
        for c in itertools.combinations(rest, k - 1):
            B = frozenset((x,) + c)
            orb = {frozenset(q[i] for i in B) for q in Ql}
            tot = set(); ok = True
            for C in orb:
                if not C <= unc or tot & C: ok = False; break
                tot |= C
            if ok: rec(unc - tot, blocks + list(orb))
    rec(frozenset(range(N)), [])
    return res

def restrict(Q, B):
    Bs = sorted(B); pos = {x: i for i, x in enumerate(Bs)}
    return frozenset(tuple(pos[q[x]] for x in Bs) for q in Q if frozenset(q[i] for i in B) == B)

def comp_mark(DF, F, DG, G, Q, N, k):
    tot = 0
    for pi in inv_partitions(Q, N, k):
        index = {B: i for i, B in enumerate(pi)}
        Kbar = frozenset(tuple(index[frozenset(q[i] for i in B)] for B in pi) for q in Q)
        t = DF.mark(F, Kbar); seen = set()
        for B in pi:
            if B in seen: continue
            seen |= {frozenset(q[i] for i in B) for q in Q}
            t *= DG.mark(G, restrict(Q, B))
        tot += t
    return tot

def support(Q):
    return {i for q in Q for i in range(len(q)) if q[i] != i}

# ---------------------------------------------------------------------------
def main():
    t0 = time.time(); checks = 0; failures = 0
    def ok(cond, msg):
        nonlocal checks, failures
        checks += 1
        if not cond:
            failures += 1; print('FAIL', msg)
    D = {k: Deg(k) for k in (1, 2, 3, 4)}
    # W1
    for k, n in ((1, 1), (2, 2), (3, 4), (4, 11)):
        ok(len(D[k].reps) == n, f'W1 S_{k}')
    print('W1 subgroup classes', [len(D[k].reps) for k in (1, 2, 3, 4)])

    # species ranges per degree
    def species(k, M, maxorbits):
        r = []
        for A in itertools.product(range(M + 1), repeat=len(D[k].reps)):
            if 0 < sum(A) <= maxorbits: r.append(A)
        return r

    # W2 + M2 : small-support mark identity against explicit structures
    w2 = [0]; m2_detected = [False]
    def run_w2(m, k, N, Qs, Fs, Gs):
        for F in Fs:
            for G in Gs:
                structs = composite(D[m], F, D[k], G, m, k)
                for Q in Qs.values():
                    fixed = sum(1 for s in structs if all(act(q, s, D[m], D[k]) == s for q in Q))
                    parts = inv_partitions(Q, N, k)
                    formula = D[m].count(F) * sum(prodmarks(D[k], G, Q, pi) for pi in parts)
                    ok(fixed == formula, f'W2 {m},{k} {F} {G}')
                    ok(fixed == comp_mark(D[m], F, D[k], G, Q, N, k), 'W2 general formula')
                    w2[0] += 1
                    sup = support(Q)
                    mut = D[m].count(F) * sum(prodmarks(D[k], G, Q, pi) for pi in parts
                                              if any(sup <= set(B) for B in pi))
                    if mut != fixed: m2_detected[0] = True
    for (m, k) in ((2, 2), (3, 2), (2, 3), (2, 4)):
        N = m * k
        if k == 4:  # explicit small-support groups with two orbits (S_8 is not scanned)
            idt = list(range(N))
            def perm(*cyc):
                p = list(idt)
                for c in cyc:
                    for a, b in zip(c, c[1:] + c[:1]): p[a] = b
                return tuple(p)
            Qs = {i: gen_group(g, N) for i, g in enumerate(
                ([perm((0, 1), (2, 3))], [perm((0, 1)), perm((2, 3))], [perm((0, 1, 2))], [perm((0, 1, 2, 3))]))}
            Fs = [(1, 0)]; Gs = [A for A in species(k, 1, 1)]
            run_w2(m, k, N, Qs, Fs, Gs)
            continue
        allSN = list(itertools.permutations(range(N)))
        Qs = {}
        for g in allSN:
            Q = gen_group([g], N)
            if len(support(Q)) <= k:
                Qs[canon(Q, allSN)] = Q
        for h in allSN:  # also two-generator groups with small support
            if len(support([h])) <= k:
                for g2 in allSN[:200]:
                    if len(support([g2])) <= k:
                        Q = gen_group([h, g2], N)
                        if len(support(Q)) <= k: Qs[canon(Q, allSN)] = Q
        Fs = species(m, 1, 2); Gs = species(k, 1, 2)
        run_w2(m, k, N, Qs, Fs, Gs)
    ok(m2_detected[0], 'M2 not detected')
    print('W2 small-support identity cases', w2[0], '; M2 detected', m2_detected[0])

    # W3, W4, M1 : decomposition with complete isomorphism test
    w3 = 0; m1 = False; w4 = 0
    for (m, k, M) in ((2, 2, 2), (2, 3, 1), (3, 2, 1)):
        N = m * k; allSN = list(itertools.permutations(range(N)))
        Fs = species(m, M, 3); Gs = species(k, M, 3)
        table = {}; tab_count = {}; tab_inv = {}
        for F in Fs:
            for G in Gs:
                structs = composite(D[m], F, D[k], G, m, k)
                inv = iso_class(structs, N, D[m], D[k], allSN)
                key = (D[m].count(F), inv)
                if key in table:
                    ok(False, f'W3 collision {m},{k}: {F},{G} vs {table[key]}')
                table[key] = (F, G); w3 += 1
                # W4 without the count hypothesis
                tab_inv.setdefault(inv, []).append((F, G))
                ck = (D[m].count(F), len(structs))
                if ck in tab_count and tab_count[ck] != (F, G): m1 = True
                tab_count[ck] = (F, G)
        for v in tab_inv.values():
            if len(v) > 1:
                w4 += 1; print(f'  W4 (m,k)=({m},{k}) same composite:', v, 'counts', [D[m].count(F) for F, _ in v])
    ok(m1, 'M1 not detected'); ok(w4 > 0, 'W4 no boundary collision')
    print('W3 decompositions', w3, '; W4 collisions without count hypothesis', w4,
          '; M1 detected', m1)

    # W5 : compositional squares, degree 3
    k = 3; N = 9; Dk = D[3]
    def grid(K, L):
        return frozenset(tuple(g[i] * k + h[j] for i in range(k) for j in range(k)) for g in K for h in L)
    def wreath(L, K):
        gens = []
        for c in range(k):
            for h in L:
                gens.append(tuple(i * k + h[j] if i == c else i * k + j for i in range(k) for j in range(k)))
        for g in K:
            gens.append(tuple(g[i] * k + j for i in range(k) for j in range(k)))
        return gen_group(gens, N)
    Qs = []
    for K in Dk.reps:
        for L in Dk.reps:
            Qs.append(grid(K, L)); Qs.append(wreath(L, K))
    sig = {}; w5 = 0
    for A in itertools.product(range(4), repeat=4):
        if sum(A) == 0: continue
        s = tuple(comp_mark(Dk, A, Dk, A, Q, N, k) for Q in Qs)
        ok(s not in sig, f'W5 collision {A} {sig.get(s)}')
        sig[s] = A; w5 += 1
    print('W5 squares A∘A, degree 3, values', w5, 'probes', len(Qs))
    print(f'checks {checks}, failures {failures}, {time.time() - t0:.0f} s')
    return failures

def prodmarks(Dk, G, Q, pi):
    t = 1
    for B in pi:
        t *= Dk.mark(G, restrict(Q, B))
    return t

if __name__ == '__main__':
    sys.exit(1 if main() else 0)
