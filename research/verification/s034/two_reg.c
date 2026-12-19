/* S034 bounded exhaustive enumeration (Q4-Q5 only; a small cube, AGENTS.md S028/S032 rules).
   Lists every induced subgraph S of Q_n in which every vertex has degree exactly 2 (a union of pairwise
   non-adjacent induced cycles), of size >= minsize, by a complete depth-first scan over the vertices in index order
   with degree pruning.  Not a snake or coil search in any target cube: n <= 5 only.
   usage: two_reg n minsize [maskfile]   (prints a histogram of sizes; writes the bitmasks if a file is given)   */
#include <stdio.h>
#include <stdlib.h>
static int n, N, minsize;
static int st[64];                       /* 0 undecided, 1 in S, 2 out */
static long long cnt[65];
static FILE *mf = NULL;
static int indeg(int v){int c=0;for(int i=0;i<n;i++) if(st[v^(1<<i)]==1) c++; return c;}
static int undeg(int v){int c=0;for(int i=0;i<n;i++) if(st[v^(1<<i)]==0) c++; return c;}
static int ok(int v){ if(st[v]!=1) return 1; int a=indeg(v); if(a>2) return 0; if(a+undeg(v)<2) return 0; return 1; }
static void dfs(int v,int nin){
  if(nin + (N - v) < minsize) return;
  if(v==N){ cnt[nin]++; if(mf){unsigned long long m=0; for(int u=0;u<N;u++) if(st[u]==1) m|=1ULL<<u; fprintf(mf,"%llu\n",m);} return; }
  for(int ch=1;ch<=2;ch++){
    st[v]=ch; int good=ok(v);
    for(int i=0;i<n&&good;i++) if(!ok(v^(1<<i))) good=0;
    if(good) dfs(v+1,nin+(ch==1));
  }
  st[v]=0;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); minsize=atoi(argv[2]); N=1<<n; if(n>5){fprintf(stderr,"n <= 5 only\n"); return 1;}
  if(argc>3) mf=fopen(argv[3],"w");
  dfs(0,0);
  long long tot=0; for(int s=0;s<=N;s++) tot+=cnt[s];
  printf("Q%d: 2-regular induced subgraphs with >= %d vertices: %lld\n",n,minsize,tot);
  for(int s=0;s<=N;s++) if(cnt[s]) printf("  size %d: %lld\n",s,cnt[s]);
  if(mf) fclose(mf);
  return 0;
}
