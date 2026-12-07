#!/usr/bin/env python3
"""Cancellation check for library/constructions/ch1-presentations.md §8.

For each conjugacy class of subgroups K of S_n (n <= 4), embed J x K in S_{n+k}
(J acting on the first k points: J trivial for G_k a free orbit, as for X and X^2;
J = S_k for E_k; J = C_3 for C_3) and check that distinct S_n-classes of K give
distinct S_{n+k}-classes of J x K.  Injectivity is what cancellation of G needs at
its lowest component.  Finite evidence only; the free case is proved in the record.
Run: python3 -I cancellation.py   (under a second)
"""
import itertools
def compose(p,q): return tuple(p[i] for i in q)  # p after q
def closure(gens,n):
    idp=tuple(range(n)); G={idp}; fr=[idp]
    while fr:
        x=fr.pop()
        for g in gens:
            y=compose(g,x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
def subgroups(n):
    S=list(itertools.permutations(range(n)))
    subs=set()
    for a in S:
        for b in S:
            subs.add(closure([a,b],n))
    return subs
def conj(H,g):
    gi=[0]*len(g)
    for i,x in enumerate(g): gi[x]=i
    return frozenset(compose(compose(g,h),tuple(gi)) for h in H)
def canon(H,n,Sn):
    return min(tuple(sorted(conj(H,g))) for g in Sn)
def embed(K,n,k,J):
    # J acts on first k points, K on the last n
    out=set()
    for j in J:
        for h in K:
            out.add(tuple(j)+tuple(x+k for x in h))
    return frozenset(out)
for n in range(0,5):
    subsn=subgroups(n) if n>0 else {frozenset({()})}
    Sn=list(itertools.permutations(range(n)))
    classes={}
    for K in subsn: classes.setdefault(canon(K,n,Sn) if n else (),K)
    reps=list(classes.values())
    for k,Jname in [(1,'X'),(2,'E2'),(2,'X^2'),(3,'E3'),(3,'C3')]:
        if n+k>6 or (Jname in ("E3","C3") and n>3): continue
        Sk=list(itertools.permutations(range(k)))
        J={'X':[(0,)],'E2':Sk,'X^2':[(0,1)],'E3':Sk,'C3':[(0,1,2),(1,2,0),(2,0,1)]}[Jname]
        Snk=list(itertools.permutations(range(n+k)))
        imgs=[canon(embed(K,n,k,J),n+k,Snk) for K in reps]
        print(n,Jname,len(reps),len(set(imgs)), 'INJECTIVE' if len(set(imgs))==len(reps) else 'COLLISION')
