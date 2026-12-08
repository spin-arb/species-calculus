#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int a,P; int beta[64];
long nsol=0;
int perms[720][6]; int np=0;
typedef struct { long p[8]; long fixall[8][8]; } rec_t;
#define MAXK 4000
long keys[MAXK][8]; long keycount[MAXK]; long keyclass[MAXK]; long keynd[MAXK]; int nkeys=0;
int N;
static int ok(void){
  for(int x=0;x<a;x++)for(int y=0;y<a;y++)for(int z=0;z<a;z++){
    int u=beta[x*a+y]; if(u<0)continue; int u0=u/a,u1=u%a;
    int v=beta[u1*a+z]; if(v<0)continue; int v0=v/a,v1=v%a;
    int w=beta[u0*a+v0]; if(w<0)continue;
    int t=beta[y*a+z]; if(t<0)continue; int t0=t/a,t1=t%a;
    int s=beta[x*a+t0]; if(s<0)continue; int s0=s/a,s1=s%a;
    int r=beta[s1*a+t1]; if(r<0)continue;
    if(w/a!=s0 || w%a!=r/a || v1!=r%a) return 0;
  }
  return 1;
}
/* apply generator i to word */
static void gen(int *w,int i){ int b=beta[w[i]*a+w[i+1]]; w[i]=b/a; w[i+1]=b%a; }
/* fixed points of the permutation made of cycles of lengths lam[] on consecutive blocks */
static long fixcount(int n,int *lam,int nl){
  int total=1; for(int i=0;i<n;i++) total*=a;
  long c=0; int w[8],w0[8];
  for(int code=0;code<total;code++){
    int t=code; for(int i=0;i<n;i++){w[i]=t%a;t/=a;} memcpy(w0,w,sizeof(int)*n);
    int pos=0; for(int j=0;j<nl;j++){ for(int i=pos;i<pos+lam[j]-1;i++) gen(w,i); pos+=lam[j]; }
    if(!memcmp(w,w0,sizeof(int)*n)) c++;
  }
  return c;
}
static int canon_is_min(void){
  /* is beta lexicographically minimal among relabelings? */
  int b2[64];
  for(int q=0;q<np;q++){
    int *g=perms[q]; int inv[6]; for(int i=0;i<a;i++) inv[g[i]]=i;
    for(int k=0;k<P;k++){ int x=inv[k/a],y=inv[k%a]; int v=beta[x*a+y]; b2[k]=g[v/a]*a+g[v%a]; }
    for(int k=0;k<P;k++){ if(b2[k]<beta[k]) return 0; if(b2[k]>beta[k]) break; }
  }
  return 1;
}
static int nondeg(void){ for(int x=0;x<a;x++){ int seenL[8]={0},seenR[8]={0}; for(int y=0;y<a;y++){ int v=beta[x*a+y]; seenL[v/a]++; int u=beta[y*a+x]; seenR[u%a]++; } for(int i=0;i<a;i++) if(seenL[i]!=1||seenR[i]!=1) return 0; } return 1; }
static int lams[64][8], lamlen[64], lamn[64], nlam=0;
static void record(void){
  nsol++;
  int ismin=canon_is_min();
  long key[8]; for(int k=1;k<=N;k++){ int l[1]={k}; key[k-1]=fixcount(k,l,1); }
  /* multiplicativity check */
  for(int j=0;j<nlam;j++){ long pr=1; for(int i=0;i<lamlen[j];i++) pr*=key[lams[j][i]-1];
     long f=fixcount(lamn[j],lams[j],lamlen[j]); if(f!=pr){ printf("NONMULT\n"); exit(1);} }
  int f=-1; for(int j=0;j<nkeys;j++) if(!memcmp(keys[j],key,sizeof(long)*N)) {f=j;break;}
  if(f<0){ f=nkeys++; memcpy(keys[f],key,sizeof(long)*N); keycount[f]=0; keyclass[f]=0; keynd[f]=0; }
  keycount[f]++; if(ismin) keyclass[f]++; if(ismin && nondeg()) keynd[f]++;
}
static void rec(int i){
  while(i<P && beta[i]>=0) i++;
  if(i==P){ record(); return; }
  beta[i]=i; if(ok()) rec(i+1); beta[i]=-1;
  for(int j=i+1;j<P;j++) if(beta[j]<0){ beta[i]=j; beta[j]=i; if(ok()) rec(i+1); beta[i]=-1; beta[j]=-1; }
}
static void permgen(int *p,int k){ if(k==a){ memcpy(perms[np++],p,sizeof(int)*a); return;} for(int i=k;i<a;i++){int t=p[k];p[k]=p[i];p[i]=t; permgen(p,k+1); t=p[k];p[k]=p[i];p[i]=t;} }
static void parts(int n,int max,int *cur,int len,int tot){
  if(n==0){ memcpy(lams[nlam],cur,sizeof(int)*len); lamlen[nlam]=len; lamn[nlam]=tot; nlam++; return; }
  for(int k=(max<n?max:n);k>=1;k--){ cur[len]=k; parts(n-k,k,cur,len+1,tot); }
}
int main(int argc,char**argv){
  a=atoi(argv[1]); N=atoi(argv[2]); P=a*a; for(int i=0;i<P;i++) beta[i]=-1;
  int p[6]; for(int i=0;i<a;i++)p[i]=i; permgen(p,0);
  int cur[8]; for(int n=2;n<=N;n++) parts(n,n,cur,0,n);
  rec(0);
  printf("a=%d labelled=%ld\n",a,nsol);
  for(int j=0;j<nkeys;j++){ printf("p="); for(int k=0;k<N;k++) printf("%ld ",keys[j][k]); printf(" labelled=%ld classes=%ld nondegenerate_classes=%ld\n",keycount[j],keyclass[j],keynd[j]); }
}
