/* S033 bounded exhaustive check (Q4-Q6 only, a stated lemma about exact-half sets, AGENTS.md S028/S032 rules).
   Enumerates every induced subgraph H of Q_n with |H| = 2^(n-1) that contains vertex 0 and has
   mode 0: maximum degree <= 2,  or  mode 1: every vertex of degree exactly 2,
   by a depth-first scan over the vertices in index order with degree pruning (complete, not heuristic).
   Prints the histogram of component multisets ("8c" = 8-cycle, "7p" = 7-vertex path) together with the maximum
   degree of the complement T, and (optional third argument) writes the bitmasks to a file.
   usage: exact_half n mode [maskfile]                                                                      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, N, target, mode;
static int st[64];                      /* 0 undecided, 1 in H, 2 out */
static long long count = 0;
#define MAXK 4096
static char keys[MAXK][160]; static long long kc[MAXK]; static int kd[MAXK]; static int nk = 0;
static FILE *mf = NULL;
static int indeg(int v){int c=0;for(int i=0;i<n;i++) if(st[v^(1<<i)]==1) c++; return c;}
static int undeg(int v){int c=0;for(int i=0;i<n;i++) if(st[v^(1<<i)]==0) c++; return c;}
static int ok_vertex(int v){
  if(st[v]!=1) return 1;
  int a=indeg(v); if(a>2) return 0;
  if(mode==1 && a+undeg(v)<2) return 0;
  return 1;
}
static int cmpdesc(const void*a,const void*b){return *(const int*)b-*(const int*)a;}
static void record(void){
  int seen[64]={0}, sizes[64], ns=0;
  for(int v=0;v<N;v++) if(st[v]==1 && !seen[v]){
    int stack[64],sp=0,sz=0,cyc=1; stack[sp++]=v; seen[v]=1;
    while(sp){int u=stack[--sp]; sz++; if(indeg(u)!=2) cyc=0;
      for(int i=0;i<n;i++){int w=u^(1<<i); if(st[w]==1&&!seen[w]){seen[w]=1;stack[sp++]=w;}}}
    sizes[ns++]=sz*2+cyc;
  }
  qsort(sizes,ns,sizeof(int),cmpdesc);
  int dT=0; for(int v=0;v<N;v++) if(st[v]!=1){int c=0; for(int i=0;i<n;i++) if(st[v^(1<<i)]!=1) c++; if(c>dT) dT=c;}
  char key[160]; key[0]=0;
  for(int i=0;i<ns;i++){char b[16]; sprintf(b,"%d%s ",sizes[i]/2,(sizes[i]&1)?"c":"p"); strcat(key,b);}
  for(int i=0;i<nk;i++) if(!strcmp(keys[i],key)){kc[i]++; if(dT>kd[i]) kd[i]=dT; goto out;}
  strcpy(keys[nk],key); kc[nk]=1; kd[nk]=dT; nk++;
out:
  if(mf){unsigned long long m=0; for(int v=0;v<N;v++) if(st[v]==1) m|=1ULL<<v; fprintf(mf,"%llu\n",m);}
}
static void dfs(int nin,int nout){
  if(nin>target||N-nout<target) return;
  int v=-1; for(int u=0;u<N;u++) if(st[u]==0){v=u;break;}
  if(v<0){ if(nin==target){count++; record();} return; }
  for(int choice=1;choice<=2;choice++){
    st[v]=choice; int good=ok_vertex(v);
    for(int i=0;i<n&&good;i++) if(!ok_vertex(v^(1<<i))) good=0;
    if(good) dfs(nin+(choice==1),nout+(choice==2));
    st[v]=0;
  }
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: exact_half n mode [maskfile]\n"); return 1;}
  n=atoi(argv[1]); mode=atoi(argv[2]); N=1<<n; target=N/2;
  if(n<2||n>6){fprintf(stderr,"n must be 2..6\n"); return 1;}
  if(argc>3) mf=fopen(argv[3],"w");
  memset(st,0,sizeof st); st[0]=1;
  dfs(1,0);
  printf("Q%d, |H| = %d, %s, H containing vertex 0: %lld sets\n",n,target,mode?"2-regular":"max degree <= 2",count);
  for(int i=0;i<nk;i++) printf("  components [%s] : %lld sets, max complement degree %d\n",keys[i],kc[i],kd[i]);
  if(mf) fclose(mf);
  return 0;
}
