import csv, itertools, sys
from collections import Counter
rows=list(csv.DictReader(open('inputs/beam190.csv')))
def verts(T,s=0):
    v=[s]
    for t in T: v.append(v[-1]^(1<<t))
    return v
perms=list(itertools.permutations(range(8)))
import numpy as np
# precompute permutation images of all 256 vertices for each perm
bits=np.array([[ (x>>i)&1 for i in range(8)] for x in range(256)])
imgs=np.zeros((len(perms),256),dtype=np.int32)
for k,P in enumerate(perms):
    w=np.array([1<<P[i] for i in range(8)])
    imgs[k]=bits@w
res=Counter()
for idx,r in enumerate(rows[:int(sys.argv[1])]):
    T=list(map(int,r['actions'].split()))
    p=T.index(8)
    V=verts(T)
    F=[x for x in V[:p+1]]          # half 0, ends at crossing point V[p]
    G=[x^256 for x in V[p+1:]]      # projected half 1, starts at V[p]
    x0=V[p]
    Fs=np.array([x^x0 for x in F]); Gset=np.zeros(256,bool); Gset[[g^x0 for g in G]]=True
    # translate so x0=0; sigma = coordinate perm
    ov=Gset[imgs[:,Fs]].sum(axis=1)
    k=int(ov.argmax())
    res[int(ov.max())]+=1
    if idx<5: print(idx,"|F|",len(F),"|G|",len(G),"max |P(F) cap G| over coord perms fixing x0:",int(ov.max()),"perm",perms[k])
print(sorted(res.items()))

print("---- word comparison ----")
for idx,r in enumerate(rows[:6]):
    T=list(map(int,r['actions'].split()))
    p=T.index(8)
    wF=T[:p][::-1]   # transitions from crossing point outward in half 0
    wG=T[p+1:]
    V=verts(T); x0=V[p]
    F=[x^x0 for x in V[:p+1]]; G=[(x^256)^x0 for x in V[p+1:]]
    Gs=set(G)
    best=None
    for P in perms:
        img=[sum(1<<P[i] for i in range(8) if x>>i&1) for x in F]
        ov=sum(1 for y in img if y in Gs)
        if best is None or ov>best[0]: best=(ov,P,img)
    ov,P,img=best
    mapped=''.join(str(P[a]) for a in wF)
    print(idx, "F word P-mapped:", mapped)
    print(idx, "G word         :", ''.join(map(str,wG)))
    mask=''.join('#' if y in Gs else '.' for y in img[::-1])
    print(idx, "P(F) vertices in G (from x0 outward):", mask)
