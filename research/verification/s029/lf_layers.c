/* S029 computer-assisted lemma, method 2 (independent of lf_count.c).
   Enumerate ALL 2^(2^(n-1)) subsets of Q_{n-1} (n-1<=4), keep induced linear forests, then test every pair (A,B)
   directly in Q_n as the set A x {0} u B x {1}: induced LF iff max degree <=2 and #edges = V - #components.
   Prints counts of induced LFs of Q_n by (V,k) and Lambda_n(k).  usage: lf_layers n   (n<=5)                */
#include <stdio.h>
#include <stdlib.h>
static int n,m,M;
static int isLF(unsigned long long S,int nn,int*V,int*K){
  int NN=1<<nn,v,i,e=0,c=0,seen[32]={0},stk[32],sp;
  *V=0;
  for(v=0;v<NN;v++)if(S>>v&1){int d=0;(*V)++;for(i=0;i<nn;i++)if(S>>(v^(1<<i))&1)d++; if(d>2)return 0; e+=d;}
  e/=2;
  for(v=0;v<NN;v++)if((S>>v&1)&&!seen[v]){c++;sp=0;stk[sp++]=v;seen[v]=1;
    while(sp){int u=stk[--sp];for(i=0;i<nn;i++){int w=u^(1<<i);if((S>>w&1)&&!seen[w]){seen[w]=1;stk[sp++]=w;}}}}
  *K=c; return e==*V-c;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); m=n-1; M=1<<m;
  unsigned long long lim=1ULL<<M; int cap=0; unsigned*L=malloc(sizeof(unsigned)*70000);
  for(unsigned long long S=0;S<lim;S++){int V,K; if(isLF(S,m,&V,&K))L[cap++]=(unsigned)S;}
  static long long cnt[33][33]; int V,K;
  for(int a=0;a<cap;a++)for(int b=0;b<cap;b++){
    unsigned long long S=(unsigned long long)L[a]|((unsigned long long)L[b]<<M);
    if(isLF(S,n,&V,&K))cnt[V][K]++;
  }
  long long tot=0; printf("Q%d induced linear forests by (V,k) [layer pairs of the %d LFs of Q%d]\n",n,cap,m);
  for(V=0;V<=2*M;V++)for(K=0;K<=2*M;K++)if(cnt[V][K]){printf("V=%d k=%d count=%lld\n",V,K,cnt[V][K]);tot+=cnt[V][K];}
  printf("total=%lld\n",tot);
  for(K=1;K<=2*M;K++){int best=-1;for(V=0;V<=2*M;V++)if(cnt[V][K])best=V; if(best>=0)printf("Lambda_%d(%d)=%d vertices\n",n,K,best);}
  return 0;}
