/* census.c: exhaustive census of involutive braided beta on A x A, |A| = a <= 5.
   Independent of research/structural-identities/associative-multiplicative/census.c.
   Enumeration: backtracking over involutions of A x A with partial braid checks.
   For every labelled solution it checks the statements of library/laws/yang-baxter-integer-roots.md:
     J   the head-letter map J(w)_k = sigma_{w1}...sigma_{w(k-1)}(w_k) is S_n-equivariant (word action -> place permutation), n = 2, 3, 4
     PHI |sigma_x^{-1}(y)| and |tau_x^{-1}(y)| are symmetric in (x, y)
     FX  fixed words have constant J (n <= 4)
     LA  Lemma A and LB Lemma B (arc transport)
     LF  Lemma F: if x in im tau_x then sigma_x z = x implies (x,z) fixed (and the mirror)
     RED reduction: if C1 holds, walk counts are sum_x d(x)^(n-1)
   and records, as observations, D1 (every in/out-degree >= 1), D2 (in = out), C1 (out-degree constant along arcs),
   D3 (c divides N_c), F (sigma_x z = x iff (x,z) fixed), H (fixed iff J constant, n <= 5), INT (integer roots).
   Build: cc -O2 -o census census.c ; run: ./census a  [mutation]
   mutation 1: report with beta replaced at one non-fixed pair by a non-braided involution (control: J must fail)
   mutation 2: perturb the walk counts (control: INT must fail) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define K 8
static int a, A2, MUT=0; static int b[64];
static long long nsol=0, nnodes=0;
static long long fail[32]; static const char *fname[32]={"J","PHI","FX","LA","LB","LF","RED","D1","D2","C1","D3","F","H","INT"};
enum {fJ,fPHI,fFX,fLA,fLB,fLF,fRED,fD1,fD2,fC1,fD3,fF,fH,fINT,NF};
typedef struct { long long p[K+1]; long long cnt; } pk_t; static pk_t keys[4000]; static int nkeys=0;
static int S(int x,int y){ return b[x*a+y]/a; }      /* sigma_x(y) */
static int T(int x,int y){ return b[x*a+y]%a; }      /* tau_y(x)  : second letter of beta(x,y) */
static int ok(void){
  for(int x=0;x<a;x++)for(int y=0;y<a;y++){ int u=b[x*a+y]; if(u<0)continue; int u0=u/a,u1=u%a;
    for(int z=0;z<a;z++){ int v=b[u1*a+z]; if(v<0)continue; int v0=v/a,v1=v%a; int w=b[u0*a+v0]; if(w<0)continue;
      int t=b[y*a+z]; if(t<0)continue; int t0=t/a,t1=t%a; int s=b[x*a+t0]; if(s<0)continue; int s1=s%a; int r=b[s1*a+t1]; if(r<0)continue;
      if(w/a!=s/a || w%a!=r/a || v1!=r%a) return 0; } }
  return 1;
}
static void apply(int *w,int i){ int v=b[w[i]*a+w[i+1]]; w[i]=v/a; w[i+1]=v%a; }
static void J(const int *w,int n,int *out){ for(int k=0;k<n;k++){ int v=w[k]; for(int j=k-1;j>=0;j--) v=S(w[j],v); out[k]=v; } }
static int isfixedword(const int *w,int n){ for(int i=0;i+1<n;i++) if(b[w[i]*a+w[i+1]]!=w[i]*a+w[i+1]) return 0; return 1; }
static void record(void){
  nsol++;
  int M[8][8],dp[8]={0},dm[8]={0};
  for(int x=0;x<a;x++)for(int y=0;y<a;y++){ M[x][y]=(b[x*a+y]==x*a+y); dp[x]+=M[x][y]; dm[y]+=M[x][y]; }
  /* observations on degrees */
  int d1=1,d2=1,c1=1,d3=1; int N[9]={0};
  for(int x=0;x<a;x++){ if(dp[x]<1||dm[x]<1) d1=0; if(dp[x]!=dm[x]) d2=0; N[dp[x]]++; }
  for(int x=0;x<a;x++)for(int y=0;y<a;y++) if(M[x][y]&&dp[x]!=dp[y]) c1=0;
  for(int c=1;c<=a;c++) if(N[c]%c) d3=0;
  if(!d1)fail[fD1]++; if(!d2)fail[fD2]++; if(!c1)fail[fC1]++; if(!d3)fail[fD3]++;
  /* PHI */
  int phi=1; for(int x=0;x<a;x++)for(int y=0;y<a;y++){ int c=0,c2=0,e=0,e2=0;
    for(int z=0;z<a;z++){ c+=(S(x,z)==y); c2+=(S(y,z)==x); e+=(T(z,x)==y); e2+=(T(z,y)==x); } if(c!=c2||e!=e2) phi=0; }
  if(!phi) fail[fPHI]++;
  /* F and LF */
  int fF_=1,lf=1;
  for(int x=0;x<a;x++){ int inimT=0,inimS=0; for(int t=0;t<a;t++){ if(T(t,x)==x) inimT=1; if(S(x,t)==x) inimS=1; }
    for(int z=0;z<a;z++){ int fx=M[x][z];
      if((S(x,z)==x)!=fx || (T(x,z)==z)!=fx) fF_=0;
      if(inimT && S(x,z)==x && !fx) lf=0;          /* Lemma F */
      if(inimS && T(z,x)==x && !M[z][x]) lf=0; } }  /* mirror: x in im sigma_x and tau_x(z) = x imply (z,x) fixed */
  if(!fF_) fail[fF]++; if(!lf) fail[fLF]++;
  /* LA, LB */
  int la=1,lb=1;
  for(int x=0;x<a;x++)for(int y=0;y<a;y++)for(int z=0;z<a;z++){
    if(M[y][z]){ int u=S(x,y),v=T(x,y); if(!M[u][S(v,z)]) la=0; }
    if(M[x][y]){ int u=S(y,z),v=T(y,z); if(!M[T(x,u)][v]) lb=0; } }
  if(!la) fail[fLA]++; if(!lb) fail[fLB]++;
  /* J equivariance, FX, H */
  int jeq=1,fx=1,h=1; int w[6],w2[6],j1[6],j2[6];
  for(int n=2;n<=5;n++){ int tot=1; for(int i=0;i<n;i++) tot*=a;
    for(int code=0;code<tot;code++){ int t=code; for(int i=0;i<n;i++){ w[i]=t%a; t/=a; }
      J(w,n,j1); int cst=1; for(int i=1;i<n;i++) if(j1[i]!=j1[0]) cst=0; int fw=isfixedword(w,n);
      if(fw && !cst) fx=0; if(fw!=cst) h=0;
      if(n<=4) for(int i=0;i+1<n;i++){ memcpy(w2,w,sizeof(int)*n); apply(w2,i); J(w2,n,j2);
        int tmp=j1[i]; j1[i]=j1[i+1]; j1[i+1]=tmp; if(memcmp(j1,j2,sizeof(int)*n)) jeq=0; tmp=j1[i]; j1[i]=j1[i+1]; j1[i+1]=tmp; } } }
  if(!jeq) fail[fJ]++; if(!fx) fail[fFX]++; if(!h) fail[fH]++;
  /* walk counts */
  long long v[8],p[K+1]; p[0]=0; for(int x=0;x<a;x++) v[x]=1;
  for(int n=1;n<=K;n++){ long long s=0; for(int x=0;x<a;x++) s+=v[x]; p[n]=s; long long nv[8];
    for(int x=0;x<a;x++){ nv[x]=0; for(int y=0;y<a;y++) if(M[x][y]) nv[x]+=v[y]; } memcpy(v,nv,sizeof v); }
  if(MUT==2) p[3]+=1;
  if(c1){ for(int n=1;n<=K;n++){ long long s=0; for(int x=0;x<a;x++){ long long q=1; for(int i=1;i<n;i++) q*=dp[x]; s+=q; } if(s!=p[n]) fail[fRED]++; } }
  /* integer roots: peel largest integer c with c^K <= q_K, require exact zero remainder */
  { long long q[K+1]; memcpy(q,p,sizeof q); int okr=1,guard=0;
    while(q[1]>0 && guard++<64){ int c=0; for(int cc=a;cc>=1;cc--){ long long t=1; for(int i=0;i<K;i++) t*=cc; if(t<=q[K]){c=cc;break;} }
      if(!c){okr=0;break;} long long t=1; for(int n=1;n<=K;n++){ t*=c; q[n]-=t; if(q[n]<0) okr=0; } if(!okr) break; }
    for(int n=1;n<=K;n++) if(q[n]) okr=0; if(!okr) fail[fINT]++; }
  int k; for(k=0;k<nkeys;k++) if(!memcmp(keys[k].p,p,sizeof p)) break;
  if(k==nkeys){ memcpy(keys[k].p,p,sizeof p); keys[k].cnt=0; nkeys++; } keys[k].cnt++;
}
static void rec(int i){
  nnodes++; while(i<A2 && b[i]>=0) i++;
  if(i==A2){
    if(MUT==1){ /* control: swap the images of two moved pairs to break braiding; J equivariance must fail somewhere */
      int saved[64]; memcpy(saved,b,sizeof b); int done=0;
      for(int p=0;p<A2&&!done;p++) for(int q=p+1;q<A2&&!done;q++) if(b[p]==p && b[q]==q){ b[p]=q; b[q]=p; if(!ok()){ record(); done=1; } else { b[p]=p; b[q]=q; } }
      memcpy(b,saved,sizeof b); if(!done) nsol++; return; }
    record(); return; }
  b[i]=i; if(ok()) rec(i+1); b[i]=-1;
  for(int j=i+1;j<A2;j++) if(b[j]<0){ b[i]=j; b[j]=i; if(ok()) rec(i+1); b[i]=-1; b[j]=-1; }
}
int main(int argc,char**argv){
  a=atoi(argv[1]); if(argc>2) MUT=atoi(argv[2]); A2=a*a; for(int i=0;i<A2;i++) b[i]=-1;
  rec(0);
  printf("a=%d mutation=%d labelled_solutions=%lld nodes=%lld\n",a,MUT,nsol,nnodes);
  for(int f=0;f<NF;f++) printf("  %-4s failures %lld\n",fname[f],fail[f]);
  for(int k=0;k<nkeys;k++){ printf("  p ="); for(int n=1;n<=K;n++) printf(" %lld",keys[k].p[n]); printf("  labelled %lld\n",keys[k].cnt); }
  return 0;
}
