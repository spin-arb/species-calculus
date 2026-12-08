"""Exploratory search (log attempt 3): integer k = x + k2 x^2 + ... whose iterate set {n : k^{on} in N[[x]]}
matches a numerical semigroup <gens> on its gaps through degree M. Depth-first over k_m in
{L} u {kill thresholds - 1}, L the least value keeping every generator non-negative in degree m.
Not exhaustive (a larger k_m can matter later): a None result is not a proof of impossibility.
Usage: python3 search.py 3,4 9"""
import sys
N=14
def mul(a,b,N):
    r=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N+1-i]): r[i+j]+=x*y
    return r
def comp(a,b,N):
    r=[0]*(N+1); p=[1]+[0]*N
    for i in range(N+1):
        if i>0: p=mul(p,b,N)
        if a[i]: r=[r[j]+a[i]*p[j] for j in range(N+1)]
    return r
def it(k,n,N):
    r=[0,1]+[0]*(N-1)
    for _ in range(n): r=comp(k[:N+1],r,N)
    return r
def semigroup(gens, upto):
    S={0}
    for n in range(1,upto+1):
        if any(n-g in S for g in gens if n>=g): S.add(n)
    return S
def ceil_div(a,b): return -((-a)//b)
def dfs(k, m, M, gens, gaps, killed, W):
    if not (set(gaps)-killed): return k
    if m> M: return None
    kk=k+[0]
    B={n: it(kk,n,m)[m] for n in set(gens)|set(gaps)}
    L=max(ceil_div(-B[a],a) for a in gens)
    # only useful values: L..max kill threshold
    thr=[ceil_div(-B[g],g) for g in gaps if g not in killed]  # km < -B/g  <=> km <= thr-1 roughly
    cands=sorted(set([L]+[t-1 for t in thr if t-1>=L]))
    cands=[c for c in cands if c<=L+W]
    for km in cands:
        newk=set(g for g in gaps if g*km+B[g]<0)
        r=dfs(k+[km], m+1, M, gens, gaps, killed|newk, W)
        if r: return r
    return None
gens=tuple(int(x) for x in sys.argv[1].split(','))
S=semigroup(gens,300); gaps=[n for n in range(1,300) if n not in S]
for M in range(3,int(sys.argv[2])+1):
  for k2 in (1,0,2,3):
    r=dfs([0,1,k2],3,M,gens,gaps,set(),10**9)
    if r: print(gens,gaps,"M",M,r,flush=True); sys.exit()
  print(gens,"none up to M",M,flush=True)
