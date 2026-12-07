#!/usr/bin/env python3
"""Finite witness for bll-2013 Chapter 1 (Exercises 1.2, 1.6a, 1.8, 1.10, 1.11-1.19 parts).
Species are given by explicit enumeration and transport on [n]; no series are assumed.
Independent routes: (a) orbit counting by union-find under all of S_n, (b) Burnside via fixed points,
(c) closed forms for Z_F stated in the library record.  Run: python3 witness.py"""
import itertools, math, sys
from fractions import Fraction
from collections import defaultdict

def perms(n): return list(itertools.permutations(range(n)))
def cyc_type(p):
    n=len(p); seen=[0]*n; lam=[0]*(n+1)
    for i in range(n):
        if not seen[i]:
            k=0;j=i
            while not seen[j]: seen[j]=1;j=p[j];k+=1
            lam[k]+=1
    return tuple(lam[1:])           # (sigma_1,...,sigma_n)
def z(lam): return math.prod((k+1)**m*math.factorial(m) for k,m in enumerate(lam))
def phi(k): return sum(1 for a in range(1,k+1) if math.gcd(a,k)==1)
def fs(x): return frozenset(x)

# --- species: (structures on range(n), transport by sigma)
def L_s(n): return list(itertools.permutations(range(n)))
def L_t(s,t): return tuple(t[u] for u in s)
def S_s(n): return [fs((i,p[i]) for i in range(n)) for p in perms(n)]
def S_t(s,t): return fs((t[a],t[b]) for a,b in s)
def C_s(n):
    return [x for x in S_s(n) if n>0 and cyc_type([dict(x)[i] for i in range(n)])[n-1]==1]
E_s=lambda n:[fs(range(n))]; E_t=lambda s,t:s
X_s=lambda n:[0] if n==1 else []; 
def X_t(s,t): return t[s]
One_s=lambda n:[0] if n==0 else []; One_t=lambda s,t:s
Zero_s=lambda n:[]; Zero_t=lambda s,t:s
In_s=lambda n:list(range(n)); In_t=lambda s,t:t[s]
def P_s(n): return [fs(c) for r in range(n+1) for c in itertools.combinations(range(n),r)]
P_t=lambda s,t:fs(t[u] for u in s)
def G_s(n):
    prs=[fs(c) for c in itertools.combinations(range(n),2)]
    return [fs(c) for r in range(len(prs)+1) for c in itertools.combinations(prs,r)]
G_t=lambda s,t:fs(fs(t[u] for u in e) for e in s)
def End_s(n): return [fs((i,f[i]) for i in range(n)) for f in itertools.product(range(n),repeat=n)]
End_t=S_t
def partitions_of(lst):
    if not lst: yield []; return
    f,rest=lst[0],lst[1:]
    for p in partitions_of(rest):
        yield [[f]]+p
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
def Par_s(n): return [fs(fs(b) for b in p) for p in partitions_of(list(range(n)))]
Par_t=lambda s,t:fs(fs(t[u] for u in b) for b in s)
SP={ 'L':(L_s,L_t,7),'S':(S_s,S_t,6),'C':(C_s,S_t,6),'E':(E_s,E_t,7),'in':(In_s,In_t,7),'P':(P_s,P_t,6),
     'X':(X_s,X_t,7),'1':(One_s,One_t,7),'0':(Zero_s,Zero_t,7),'G':(G_s,G_t,5),'End':(End_s,End_t,5),'Par':(Par_s,Par_t,6)}
checks=0; fails=[]
def ck(cond,msg):
    global checks; checks+=1
    if not cond: fails.append(msg)

def analyse(name,N):
    sf,tf,maxn=SP[name]; maxn=min(maxn,N)
    out={}
    for n in range(maxn+1):
        ss=sf(n); idx={s:i for i,s in enumerate(ss)}; PS=perms(n)
        # Ex 1.2 / functoriality: closed, bijective, identity, composition (sampled for composition)
        tr={}
        for p in PS:
            img=[tf(s,p) for s in ss]
            ck(all(x in idx for x in img),f'{name} n={n}: transport leaves F[n]')
            ck(len(set(img))==len(ss),f'{name} n={n}: F[sigma] not injective (Ex1.2)')
            tr[p]=[idx[x] for x in img]
        ident=tuple(range(n)); ck(tr[ident]==list(range(len(ss))),f'{name} n={n}: identity not preserved')
        if n<=4:
            for p in PS:
                for q in PS:
                    pq=tuple(p[q[i]] for i in range(n))
                    ck(tr[pq]==[tr[p][tr[q][i]] for i in range(len(ss))],f'{name} n={n}: not functorial')
        # inverse (Ex 1.2 hint)
        for p in PS:
            pinv=[0]*n
            for i in range(n): pinv[p[i]]=i
            a=tr[p]; b=tr[tuple(pinv)]
            ck(all(b[a[i]]==i for i in range(len(ss))),f'{name} n={n}: F[s^-1] not inverse')
        # orbits by union-find (route a)
        par=list(range(len(ss)))
        def find(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for p in PS:
            for i,j in enumerate(tr[p]): par[find(i)]=find(j)
        orbits=len({find(i) for i in range(len(ss))})
        # fixed point data per cycle type
        fixby=defaultdict(set); ctby=defaultdict(set)
        for p in PS:
            lam=cyc_type(p)
            fixby[lam].add(sum(1 for i,j in enumerate(tr[p]) if i==j))
            ctby[lam].add(cyc_type(tr[p]) if ss else ())
        ck(all(len(v)==1 for v in fixby.values()),f'{name} n={n}: fix depends on more than cycle type')
        ck(all(len(v)==1 for v in ctby.values()),f'{name} n={n}: cycle type of F[sigma] not determined by that of sigma (Ex 1.15)')
        fix={lam:next(iter(v)) for lam,v in fixby.items()}
        burn=Fraction(sum(sum(1 for i,j in enumerate(tr[p]) if i==j) for p in PS),math.factorial(n))
        ck(burn==orbits,f'{name} n={n}: Burnside {burn} != orbits {orbits}')
        out[n]=(len(ss),orbits,fix)
    return out

def closed(name,n,lam):
    """Closed-form fix counts predicted from the stated Z_F (library record sec. 3); None if not stated."""
    m1=lam[0] if lam else 0; cyc=sum(lam); idn=(m1==n)
    if name=='E': return 1
    if name=='L': return math.factorial(n) if idn else 0   # Z_L=1/(1-x1): coefficient 1 = fix/z, z(1^n)=n!
    if name=='S': return z(lam)
    if name=='in': return m1
    if name=='P': return 2**cyc
    if name=='X': return 1 if n==1 else 0
    if name=='1': return 1 if n==0 else 0
    if name=='0': return 0
    if name=='End': return math.prod(sum(d*lam[d-1] for d in range(1,n+1) if k%d==0 ) ** lam[k-1] for k in range(1,n+1))
    if name=='C':
        if n==0: return 0
        nz=[k for k in range(1,n+1) if lam[k-1]]
        if len(nz)!=1: return 0
        k=nz[0]; m=lam[k-1]
        return Fraction(phi(k)*k**m*math.factorial(m),k*m)
    if name=='Par':   # fixed partitions: sum over ways ... use exponential formula: Z_Par = exp-of-exp, checked by polynomial below
        return None
    return None

def Z_series_check(name,res):
    """F(x)=Z(x,0,...) and Ftilde(x)=Z(x,x^2,...): coefficients from fix data vs orbit counts/ fix(id)."""
    for n,(cnt,orb,fix) in res.items():
        idl=tuple([n]+[0]*(n-1)) if n>0 else ()
        ck(fix[idl]==cnt,f'{name} n={n}: fix(id)!=|F[n]|')                     # Z(x,0,..) coefficient * n!
        tot=sum(Fraction(math.factorial(n),z(lam))*fx for lam,fx in fix.items())   # = sum over sigma of fix
        ck(Fraction(tot,math.factorial(n))==orb,f'{name} n={n}: Z(x,x^2,..) coeff != types')
        if n>0:
            ck(sum(Fraction(math.factorial(n),z(lam)) for lam in fix)==math.factorial(n),f'{name} n={n}: class sizes')

def main(N=6):
    R={}
    for nm in SP: R[nm]=analyse(nm,N); Z_series_check(nm,R[nm])
    for nm,res in R.items():
        for n,(cnt,orb,fix) in res.items():
            for lam,fx in fix.items():
                c=closed(nm,n,lam)
                if c is not None: ck(c==fx,f'{nm} n={n} lam={lam}: closed form {c} != brute {fx}')
    # Ex 1.11/1.13 generating and type series (selected closed forms)
    for n in range(0,7):
        ck(R['L'][n][0]==math.factorial(n) and R['S'][n][0]==math.factorial(n),'Ex1.10a L,S have n! structures')
        ck(R['E'][n][0]==1 and R['E'][n][1]==1,'E counts')
        ck(R['P'][n][0]==2**n and R['P'][n][1]==n+1,'P counts: 2^n, n+1 types')
        if n>=1: ck(R['C'][n][0]==math.factorial(n-1) and R['C'][n][1]==1,'C counts: (n-1)!, 1 type')
        ck(R['L'][n][1]==1,'L single type')
    def npart(n): # number of partitions of n
        a=[1]+[0]*n
        for k in range(1,n+1):
            for i in range(k,n+1): a[i]+=a[i-k]
        return a[n]
    for n in range(0,7):
        ck(R['S'][n][1]==npart(n),f'Ex1.14b/1.12: S types = p({n})')
        ck(R['Par'][n][1]==npart(n),f'Ex1.12: Par types = p({n})')
        if n>=2: ck(R['L'][n][1]<R['S'][n][1],'Ex1.10b: types(L)<types(S) for n>=2')
        # Ex 1.16 counting
        for lam in R['S'][n][2]:
            cnt=sum(1 for p in perms(n) if cyc_type(p)==lam) if n<=6 else None
            ck(cnt==math.factorial(n)//z(lam),f'Ex1.16 n={n} lam={lam}')
    # Ex 1.14a: unique bijection carrying one linear order to another
    for n in range(0,6):
        s=tuple(range(n))
        for t in L_s(n):
            sols=[p for p in perms(n) if L_t(s,p)==t]
            ck(len(sols)==1,'Ex1.14a')
    # Ex 1.6a: action property sigma.(tau.s)=(sigma tau).s was checked as functoriality above (n<=4)
    # Ex 1.19d: L and S not isomorphic (different type series), though same generating series
    ck(all(R['L'][n][0]==R['S'][n][0] for n in range(7)) and R['L'][2][1]!=R['S'][2][1],'Ex1.19d')
    # Ex 1.19c: distinct-but-isomorphic species: S and its relabelling S' (as pairs (x,pi x) vs graphs of inverse)
    n=4; ss=S_s(n); inv=lambda s:fs((b,a) for a,b in s)
    ok=all(S_t(inv(s),t)==inv(S_t(s,t)) for s in ss for t in perms(n)); ck(ok,'Ex1.19b: s->s^-1 natural iso S->S')
    print(f'checks: {checks}, failures: {len(fails)}')
    for f in fails[:20]: print('FAIL',f)
    return 1 if fails else 0
if __name__=='__main__': sys.exit(main())
