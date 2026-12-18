/* S029 computer-assisted lemma, method 1 (direct DFS).
   Count all induced linear forests (induced subgraphs that are disjoint unions of paths) of Q_n, n<=5,
   by (number of vertices V, number of components k).  Optionally print the bitmasks of those with a given (V,k).
   usage: lf_count n            -> table
          lf_count n V k        -> table on stderr, masks of (V,k) on stdout                                  */
#include <stdio.h>
#include <stdlib.h>
static int n,N,WV=-1,WK=-1; static int deg[32],in[32],uf[32],st[64],sp=0,comps=0;
static long long cnt[33][33];
static int find(int x){while(uf[x]!=x)x=uf[x];return x;}
static void rec(int v,int size,unsigned long long mask){
  if(v==N){cnt[size][comps]++; if(size==WV&&comps==WK)printf("%llu\n",mask); return;}
  int nb[5],m=0,ok=1;
  for(int i=0;i<n;i++){int u=v^(1<<i); if(u<v&&in[u]){nb[m++]=u; if(deg[u]>=2)ok=0;}}
  if(m>2)ok=0; if(ok&&m==2&&find(nb[0])==find(nb[1]))ok=0;          /* no degree 3, no cycle */
  if(ok){
    in[v]=1;deg[v]=m;for(int j=0;j<m;j++)deg[nb[j]]++; int s0=sp,c0=comps; comps+=1-m;
    for(int j=0;j<m;j++){int r=find(nb[j]),rv=find(v); if(r!=rv){uf[r]=rv;st[sp++]=r;}}
    rec(v+1,size+1,mask|(1ULL<<v));
    while(sp>s0){int r=st[--sp];uf[r]=r;} comps=c0; for(int j=0;j<m;j++)deg[nb[j]]--; deg[v]=0; in[v]=0;
  }
  rec(v+1,size,mask);
}
int main(int argc,char**argv){
  n=atoi(argv[1]);N=1<<n; if(argc>3){WV=atoi(argv[2]);WK=atoi(argv[3]);}
  for(int i=0;i<N;i++)uf[i]=i; rec(0,0,0);
  FILE*o=(argc>3)?stderr:stdout; long long tot=0;
  fprintf(o,"Q%d induced linear forests by (V,k) [direct DFS]\n",n);
  for(int V=0;V<=N;V++)for(int k=0;k<=N;k++)if(cnt[V][k]){fprintf(o,"V=%d k=%d count=%lld\n",V,k,cnt[V][k]);tot+=cnt[V][k];}
  fprintf(o,"total=%lld\n",tot);
  for(int k=1;k<=N;k++){int best=-1;for(int V=0;V<=N;V++)if(cnt[V][k])best=V; if(best>=0)fprintf(o,"Lambda_%d(%d)=%d vertices\n",n,k,best);}
  return 0;}
