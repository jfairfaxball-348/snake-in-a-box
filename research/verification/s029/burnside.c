/* S029: number of orbits of a list of vertex subsets of Q5 under Aut(Q5) (5!*2^5=3840 maps v -> pi(v) xor t),
   by Burnside's lemma: #orbits = (1/|G|) sum_g #{S in list : g(S)=S}.  The list must be Aut-closed.
   usage: burnside < masks.txt                                                                              */
#include <stdio.h>
#include <stdlib.h>
static unsigned L[400000]; static int cnt=0;
static int cmp(const void*a,const void*b){unsigned x=*(unsigned*)a,y=*(unsigned*)b;return x<y?-1:x>y;}
int main(){ unsigned long long x; while(scanf("%llu",&x)==1)L[cnt++]=(unsigned)x;
  qsort(L,cnt,sizeof(unsigned),cmp);
  int p[5]={0,1,2,3,4}; long long fix=0,G=0,closed=1;
  /* iterate permutations by Heap-free nested loops */
  for(int a=0;a<5;a++)for(int b=0;b<5;b++)for(int c=0;c<5;c++)for(int d=0;d<5;d++)for(int e=0;e<5;e++){
    if(a==b||a==c||a==d||a==e||b==c||b==d||b==e||c==d||c==e||d==e)continue;
    p[0]=a;p[1]=b;p[2]=c;p[3]=d;p[4]=e;
    int img[32]; for(int v=0;v<32;v++){int w=0;for(int i=0;i<5;i++)if(v>>i&1)w|=1<<p[i];img[v]=w;}
    for(int t=0;t<32;t++){ G++;
      for(int s=0;s<cnt;s++){unsigned S=L[s],T=0; for(int v=0;v<32;v++)if(S>>v&1)T|=1u<<(img[v]^t);
        if(T==S)fix++;
        else if(G<=40){ if(!bsearch(&T,L,cnt,sizeof(unsigned),cmp))closed=0; } }
    }}
  printf("sets=%d |G|=%lld fixed-point total=%lld orbits=%lld remainder=%lld list_closed_under_first_40_maps=%lld\n",
         cnt,G,fix,fix/G,fix%G,closed);
  return 0;}
