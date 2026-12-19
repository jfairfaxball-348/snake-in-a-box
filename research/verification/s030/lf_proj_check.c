/* S030 red-team of the linear-forest projection lemma (Lemma 2.1) and the defect identity (Lemma 2.3), n <= 5.
   For every induced linear forest T of Q_n with V >= VMIN vertices and every coordinate b with c = c_b(T):
   (a) halves F,G are induced LFs of Q_{n-1};          (b) F & G = X (crossing points), |X| = c, X independent;
   (c) every crossing point has degree <= 1 in F and in G; (d) k_F + k_G = k + c, |k_F - k_G| <= k, c <= 2 min(k_F,k_G);
   (e) the glued graph P (edges of F and of G) is a linear forest with k components on V - c vertices;
   (f) every Q_{n-1}-neighbour of a crossing point lying in F u G is a P-neighbour of it (no chord at a crossing);
   (g) defect identity: sum_{v in P^t}(2 - deg_P v) = k - (|P^{1-t}| - |P^t|) for t = 0,1;
   (h) crossing cost: each crossing point has exactly (n-1) - deg_P(x) >= n-3 neighbours outside P, all of opposite type.
   usage: lf_proj_check n VMIN                                                                                      */
#include <stdio.h>
#include <stdlib.h>
static int n,N,VMIN; static int deg[32],in[32],uf[32],st[64],sp=0,comps=0; static long long checked=0,viol=0,lfs=0;
static int find(int x){while(uf[x]!=x)x=uf[x];return x;}
static int pc(int v){return __builtin_popcount(v)&1;}
static int ufa[32]; static int f2(int x){while(ufa[x]!=x)x=ufa[x];return x;}
static int lfcomp(unsigned m,int d){ /* returns #components if induced LF of Q_d, else -1 */
  int M=1<<d,e=0,k=0; for(int v=0;v<M;v++)ufa[v]=v;
  for(int v=0;v<M;v++)if(m>>v&1){int dg=0;for(int i=0;i<d;i++){int u=v^(1<<i);if(m>>u&1){dg++;if(u>v){e++;int a=f2(u),b=f2(v);if(a==b)return -1;ufa[a]=b;}}} if(dg>2)return -1;k++;}
  return k-e; }
static void check(unsigned long long mask,int V,int k){
  lfs++;
  for(int b=0;b<n;b++){
    unsigned F=0,G=0; int c=0;
    for(int v=0;v<N;v++)if(mask>>v&1){int lo=v&((1<<b)-1),hi=(v>>(b+1))<<b,w=lo|hi; if(v>>b&1)G|=1u<<w; else F|=1u<<w;}
    for(int v=0;v<N;v++)if((mask>>v&1)&&!(v>>b&1)&&(mask>>(v|(1<<b))&1))c++;
    if(c==0)continue; checked++;
    int d=n-1,M=1<<d,bad=0; unsigned X=F&G;
    int kF=lfcomp(F,d),kG=lfcomp(G,d); if(kF<0||kG<0)bad|=1;
    if(__builtin_popcount(X)!=c)bad|=2;
    for(int v=0;v<M;v++)if(X>>v&1)for(int i=0;i<d;i++)if(X>>(v^(1<<i))&1)bad|=2;
    int degF[32],degG[32],degP[32];
    for(int v=0;v<M;v++){degF[v]=degG[v]=0;for(int i=0;i<d;i++){int u=v^(1<<i);if((F>>v&1)&&(F>>u&1))degF[v]++;if((G>>v&1)&&(G>>u&1))degG[v]++;}degP[v]=degF[v]+degG[v];}
    for(int v=0;v<M;v++)if(X>>v&1){if(degF[v]>1||degG[v]>1)bad|=4;}
    if(kF+kG!=k+c||abs(kF-kG)>k||c>2*(kF<kG?kF:kG))bad|=8;
    /* glued graph */
    unsigned P=F|G; int e=0,kk=0; for(int v=0;v<M;v++)ufa[v]=v; int cyc=0,md=0;
    for(int v=0;v<M;v++)if(P>>v&1){kk++; if(degP[v]>md)md=degP[v];
      for(int i=0;i<d;i++){int u=v^(1<<i); if(u<v)continue; if(((F>>v&1)&&(F>>u&1))||((G>>v&1)&&(G>>u&1))){e++;int a=f2(u),bb=f2(v);if(a==bb)cyc=1;else ufa[a]=bb;}}}
    if(cyc||md>2||kk-e!=k||__builtin_popcount(P)!=V-c)bad|=16;
    for(int v=0;v<M;v++)if(X>>v&1)for(int i=0;i<d;i++){int u=v^(1<<i); if(P>>u&1){int isP=((F>>u&1)&&(F>>v&1))||((G>>u&1)&&(G>>v&1)); if(!isP)bad|=32;}}
    for(int t=0;t<2;t++){int dsum=0,Pt=0,Po=0; for(int v=0;v<M;v++)if(P>>v&1){if(pc(v)==t){dsum+=2-degP[v];Pt++;}else Po++;} if(dsum!=k-(Po-Pt))bad|=64;}
    for(int v=0;v<M;v++)if(X>>v&1){int out=0,opp=1;for(int i=0;i<d;i++){int u=v^(1<<i);if(!(P>>u&1)){out++;if(pc(u)==pc(v))opp=0;}} if(out!=d-degP[v]||out<n-3||!opp)bad|=128;}
    if(bad){viol++; if(viol<5)fprintf(stderr,"violation mask=%llx b=%d code=%d\n",mask,b,bad);}
  }
}
static void rec(int v,int size,unsigned long long mask){
  if(v==N){ if(size>=VMIN&&size>0)check(mask,size,comps); return;}
  int nb[5],m=0,ok=1;
  for(int i=0;i<n;i++){int u=v^(1<<i); if(u<v&&in[u]){nb[m++]=u; if(deg[u]>=2)ok=0;}}
  if(m>2)ok=0; if(ok&&m==2&&find(nb[0])==find(nb[1]))ok=0;
  if(ok){
    in[v]=1;deg[v]=m;for(int j=0;j<m;j++)deg[nb[j]]++; int s0=sp,c0=comps; comps+=1-m;
    for(int j=0;j<m;j++){int r=find(nb[j]),rv=find(v); if(r!=rv){uf[r]=rv;st[sp++]=r;}}
    rec(v+1,size+1,mask|(1ULL<<v));
    while(sp>s0){int r=st[--sp];uf[r]=r;} comps=c0; for(int j=0;j<m;j++)deg[nb[j]]--; deg[v]=0; in[v]=0;
  }
  rec(v+1,size,mask);
}
int main(int argc,char**argv){ n=atoi(argv[1]);N=1<<n;VMIN=atoi(argv[2]); for(int i=0;i<N;i++)uf[i]=i; rec(0,0,0);
  printf("Q%d: linear forests with V>=%d: %lld; (forest, direction) pairs with c>=1 checked: %lld; violations: %lld\n",n,VMIN,lfs,checked,viol); return 0;}
