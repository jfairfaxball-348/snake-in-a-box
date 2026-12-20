"""S012 independent q-first, row-first exact local witness check. Standard library only."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import json
C2=lambda n:n*(n-1)//2
@lru_cache(None)
def cap_table(r):
 m=9-r; triples=list(combinations(range(m),3)); four=list(combinations(range(m),4)); masks=[sum(1<<i for i,tr in enumerate(triples) if set(tr)<=set(f)) for f in four]
 valid=[mask for mask in range(1<<len(triples)) if all((mask&v).bit_count()<=2 for v in masks)]; valid.sort(key=int.bit_count,reverse=True)
 opts=[sum(1<<j for j in pair) for pair in combinations(range(r),2)]; out=defaultdict(int)
 for rows in product(opts,repeat=m):
  cols=[sum(((rows[i]>>j)&1)<<i for i in range(m)) for j in range(r)]; K=tuple(sorted(10-r-c.bit_count() for c in cols)); avail=0
  for i,tr in enumerate(triples):
   b=sum(1<<k for k in tr); hits=[c&b for c in cols]; double=[h for h in hits if h.bit_count()==2];
   if any(h.bit_count()==3 for h in hits) or len(double)>2 or len(set(double))!=len(double):continue
   avail|=1<<i
  if out[K]>=avail.bit_count():continue
  out[K]=max(out[K],next(mask.bit_count() for mask in valid if mask&avail==mask))
 return dict(out)
@lru_cache(None)
def leaf_table(r):
 m=9-r; triples=list(combinations(range(m),3)); tm=[sum(1<<i for i in t) for t in triples]; fours=[sum(1<<i for i,t in enumerate(triples) if set(t)<=set(f)) for f in combinations(range(m),4)]; valid=[s for s in range(1<<len(tm)) if all((s&f).bit_count()<=2 for f in fours)]; opts=[sum(1<<j for j in pair) for pair in combinations(range(r),2)]; out=defaultdict(int)
 # For each family, precompute candidate leaf direction mask per triple for pair uniqueness.
 fam=[]
 for s in valid:
  ts=[i for i in range(len(tm)) if s>>i&1]; allowed={}
  for i in ts:
   allowed[i]=sum(1<<a for a in triples[i] if all((tm[i]^(1<<a))&tm[j]!=(tm[i]^(1<<a)) for j in ts if i!=j))
  fam.append((s,ts,allowed))
 for rows in product(opts,repeat=m):
  cols=[sum(((rows[i]>>j)&1)<<i for i in range(m)) for j in range(r)]; K=tuple(sorted(10-r-c.bit_count() for c in cols)); avail=0; poss={}
  for i,b in enumerate(tm):
   hits=[c&b for c in cols]; ds=[h for h in hits if h.bit_count()==2]
   if any(h.bit_count()==3 for h in hits) or len(ds)>2 or len(set(ds))!=len(ds):continue
   avail|=1<<i; z=b
   for h in ds:z&=h
   poss[i]=z
  if 2*avail.bit_count()<=out[K]:continue
  for s,ts,a in fam:
   if s&avail==s:out[K]=max(out[K],len(ts)+sum(bool(a[i]&poss[i]) for i in ts))
 return dict(out)
def coeff(p,r,e,q,t,K):
 n=Counter(K); h=r-n[1]; high=r>=7; A=int((r,e,q,t)==(2,0,1,0)); u=int((r,e,q,t)==(2,0,1,1)); z=int((r,e,q,t)==(2,1,0,1)); v=int((r,e,q,t)==(2,2,0,1)); B=u+z+v; b33=u*(K==(3,3)); pure=int((r,e,q,t)==(3,0,0,0)); iso=9-r if q==0 else max(0,8-r-q); cap={3:1,4:2,5:5}.get(iso,0) if 4<=r<=6 else 0; nh=sum(n[k] for k in range(7,10)); cap=min(cap,cap_table(r).get(K,0)) if 4<=r<=6 and e==q==t==0 else cap; lo=[max(0,r+k-10) for k in K]; L=[l for l,k in zip(lo,K) if high and k>=7]; H=t if high else 0
 d=defaultdict(int)
 def a(pp,k,x): d[(pp,k)]+=x
 d['A']=A; d['leafmarks']=e*(r==1)
 a(p,'closure',pure);a(1-p,'closure',-cap)
 a(p,'g1',b33-(min(t,n[3]//2) if high else 0));a(p,'g2',z-(min(t,n[2],2*n[3]) if r==8 else 0));a(p,'g3',2*u+z-(min(2*t,n[2]+n[3]+n[4]) if high else 0));a(p,'g4',4*b33+z-(2*n[3] if high else 0));a(p,'g2all',z+v-(min(t,n[2]+n[3]+n[4]) if high else 0));a(p,'g3all',12*u+9*z+v*(6 if n[3] else 8)-(6*min(2*t,n[2]+n[3]+n[4]) if high else 0));a(p,'g4all',4*b33+z+2*v*(n[3]>0)-(2*n[3] if high else 0))
 a(p,'k2',B*n[2]-(n[2] if high else 0));a(p,'k3',(2*u+z+v)*n[3]-(2*n[3] if high else 0));a(p,'k4',(3*u+v)*n[4]-(3*n[4] if high else 0));a(p,'Btot',B-H)
 for k in range(1,10):d['Aport',k]=A*n[k]-(e if p==1 and r==k and n[2] and not B else 0)
 cap3=min(t,n[2],nh) if r==3 and t<=2 and not n[1] else 0
 a(p,'ucomp3',2*b33);a(1-p,'ucomp3',-cap3);a(p,'ucomp4',u*n[4]);a(1-p,'ucomp4',-(min(t-1,n[2],nh) if r==4 and 2<=t<=4 and not n[1] else 0))
 cheap=r==3 and n[2]==2 and nh==1; other=0 if cheap else cap3; W=int(r==2 and t==0 and n[3]>0); N=int(r==2 and t==1 and n[3]>0 and not B); C=int(cheap and t==1); base=n[3] if r==2 and t==0 else 0
 a(p,'extra2',2*b33-base);a(1-p,'extra2',-other);a(p,'lateral',4*b33-2*W);a(1-p,'lateral',-3*other);a(p,'lateral_all',4*b33-4*W-N);a(1-p,'lateral_all',2*C-4*other);a(p,'cheap_t0',-2*base-N);a(1-p,'cheap_t0',2*C)
 a(p,'zextra',z-(n[3] if e and r%2 else 0));a(p,'zcomp2',z);a(1-p,'zcomp2',-int(r==2 and t==1 and n[2] and K[-1]==8));a(p,'zcomp3',z);a(1-p,'zcomp3',-(min(t,n[2]*n[8]) if r==3 and t<=2 and not n[1] else 0))
 for mask in range(16):
  x=z
  for j,k in enumerate((1,3,5,7)):
   if mask>>j&1:x-=n[3] if p==1 and r==k and e and (k!=1 or e==2) else 0
   else:x-=int(p==0 and r==3 and 1<=t<=2 and K==tuple(sorted((2,8,k))))
  d['zmatch',mask]=x
 for k in (2,3,4):
  a(p,'c'+str(k),B*n[k]); capacity=int(r==2 and t==1 and n[2] and K[-1]>=7) if k==2 else min(t,n[2]*nh) if r==k and t<=2*(k-2) else 0; a(1-p,'c'+str(k),-capacity)
 for pp in range(2):a(pp,'hi',4*B-t+(2*H-2*B if pp==p else 0))
 a(p,'hh',max([0,(sum(L)+1)//2]+L)-H+B)
 for k in range(2,10):
  if r>=2 and n[k]:
   nk=n[k]; o=h-nk; l=max(0,t-C2(o),2*t-o*(h-1),nk*max(0,r+k-10)); upper=min(2*t,nk*(h-1),nk*(k-1),t+C2(nk));a(p,('I',r,k),l);a(1-p,('I',k,r),-upper)
 d['U']=4*B-t
 # New S012 square role cuts. All K137,t1, including marked profiles.
 src=int(r==3 and t==1 and K==(1,3,7))
 # high square incidence: no B companion, one distinct degree3 port; at most two per high square.
 a(p,'leafhigh',2*(B-H));a(1-p,'leafhigh',src)
 # partner on degree-three square. If partner is not same class, charge distinct degree3 edge at partner; otherwise charge a high-high square at degree7.
 partner=min(n[3],2*t) if r==3 and not src else 0
 highpair=min(t,n[3]*n[7]) if r==7 else 0
 a(p,'partner',src);a(1-p,'partner',-partner-highpair)
 # Joint port capacity at high vertex: B33 takes two disjoint r3 ports, other B with r3 take >=1/2 per marked owner; K137 distinct ports disjoint from ALL owner ports? K137 cannot itself be B companion, yes.
 a(p,'jointport',4*b33+z+2*v*(n[3]>0)-(2*n[3] if high else 0));a(1-p,'jointport',2*src)
 # At a high vertex with n3 ports, only squares touching degree3 can host source; subtract B33 & z/v33 requiring such square. weaker than exact.
 # S-target or T-target: K128 source with e=q=0 requires marked leaf, as T branch impossible and S branch needs endpoint diagonal.
 leaf128=int(r==3 and t==1 and e==q==0 and K==(1,2,8));a(p,'128',leaf128);a(1-p,'128',-int(r==1 and e>0 and K==(3,)))
 # For K137 the high7 square can carry two sources only when its opposite is r3 with two r3 ports.
 a(p,'highshare',B-H-(min(t,C2(n[3])) if r==3 else 0));a(1-p,'highshare',src)
 # Pure K126 requires an endpoint diagonal adjacent to the leaf, by the one available lateral hit at degree2 port.
 pure126=int(pure and K==(1,2,6));a(p,'128',pure126)
 # Joint capacity: ordinary T-target leaf-linked pairs and pure triples cannot share a pair.
 leaflinked=int(r==3 and e==q==0 and t==1 and n[1]==1)
 # For source parity, S-branch cap at its own leaf: every S target uses >=3-e leaf q middles.
 # 3*(2P+L) <= 3 jointcap + q_leaf3 + e_leaf3 + endpoint exception allowance.
 joint=(2*cap if r==4 else (C2(iso) if r in (5,6,7) else 0))
 # r5 m4: pair count + 2 triple count <= 6; r6 m3 <=3; r7 m2 <=1.
 a(p,'jointclosure',6*pure+3*leaflinked);a(1-p,'jointclosure',-3*joint-(q+e if r==1 and K==(3,) else 0))
 leafcap=2*cap
 if 4<=r<=6 and e==q==t==0:leafcap=min(leafcap,leaf_table(r).get(K,0))
 a(p,'pureleaf',pure*(1+(n[1]==1)));a(1-p,'pureleaf',-leafcap)
 return {k:int(x) for k,x in d.items() if x}
def eqcoef(p,r,e,q,t,K):
 d={('v',p,i):x for i,x in enumerate((1,r,e,q))};d['M']=(r-2)*(r-3)-t;d['t']=t*(1-2*p);d['double']=int(e==2)
 for k,m in Counter(K).items():d['edge',r if p==0 else k,k if p==0 else r]=m*(1-2*p)
 return d

def profiles():
 for r in range(1,10):
  for K in combinations_with_replacement(range(1,10),r):
   if r==1 and K==(1,):continue
   n1=K.count(1);h=r-n1;lo=[max(0,r+k-10) for k in K];hi=[0 if k==1 else min(h-1,k-1) for k in K]
   if any(a>b for a,b in zip(lo,hi)):continue
   if r>=3 and r+sum(K[:3])<12:continue # Hashimoto star cut
   for e in range(min(2,9-r)+1):
    for q in range(max(0,8-r)+1):
     tt=2*(9-r)-e-r*(10-r)+sum(K)-2*q
     if tt%2 or not sum(lo)<=tt<=min(sum(hi),2*C2(h)):continue
     t=tt//2
     if r==2 and ((e==0 and q==0) or (e and q==0 and t==0)):continue
     if (r,e,q,t)==(2,0,1,1) or (r,e,q,t)==(2,2,0,1):
      if K not in ((2,4),(3,3)):continue
     if (r,e,q,t)==(2,1,0,1) and K!=(2,3):continue
     if (r,e,q,t)==(3,0,0,0) and n1>=2:continue
     for p in ([1] if e else [0,1]):
      if p==1 and (r,e,q,t)==(2,0,1,0):continue
      yield p,r,e,q,t,K


def verify():
 P=set(profiles());assert len(P)==57638
 assert cap_table(4)[(3,3,4,4)]==4 and leaf_table(4)[(3,3,4,4)]==8
 assert cap_table(4)[(2,2,5,5)]==3 and leaf_table(4)[(2,2,5,5)]==3
 cases=json.loads(Path(__file__).with_name('s012_witnesses.json').read_text())
 for i,c in enumerate(cases):
  D=c['denominator'];case=c['caseCount'];eq=defaultdict(int);ub=defaultdict(int);seen=set()
  for row in c['rows'].strip().splitlines():
   p,r,e,q,t,K,w=row.split();x=(*map(int,(p,r,e,q,t)),tuple(map(int,K)));w=int(w)
   assert x in P and x not in seen and w>0;seen.add(x)
   for k,v in eqcoef(*x).items():eq[k]+=w*v
   for k,v in coeff(*x).items():ub[k]+=w*v
  target={('v',p,j):v for p in (0,1) for j,v in enumerate((135+p,375,16*p,119+p))};target.update(M=184,t=0,double=case)
  bounds={'A':2,'leafmarks':4,(0,'closure'):2,(1,'zcomp3'):2,(0,'jointclosure'):24,(0,'pureleaf'):4}
  assert len(seen)==[46,40][i] and D==[488484,2237735][i]
  assert all(eq.get(k,0)==D*target.get(k,0) for k in set(eq)|set(target))
  assert all(v<=D*bounds.get(k,0) for k,v in ub.items())
  print({'case':case,'profiles':len(P),'support':len(seen),'denominator':D,'nonzero_or_seen_inequality_rows':len(ub),'max_scaled_excess':max(v-D*bounds.get(k,0) for k,v in ub.items())})
if __name__=='__main__':verify()
