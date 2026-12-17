# Projection theorem check: project a Q_{n} snake along coordinate a to Q_{n-1};
# report projected path length N, D-set size c, chord count, and verify the odd-separation criterion.
import sys
from collections import Counter
def load(f): return [int(c,36) for c in open(f).read() if c.isalnum()]
def verts(T):
    v=[0]
    for t in T: v.append(v[-1]^(1<<t))
    return v
def drop(x,a):  # delete bit a
    lo=x&((1<<a)-1); hi=x>>(a+1)
    return lo|(hi<<a)
def project(T,a):
    V=verts(T)
    P=[];D=[]
    i=0
    while i<len(V):
        if i+1<len(V) and T[i]==a:
            P.append(drop(V[i],a)); D.append(len(P)-1); i+=2
        else:
            P.append(drop(V[i],a)); i+=1
    return P,D
def chords(P,n):
    idx={x:i for i,x in enumerate(P)}
    assert len(idx)==len(P), "projection not injective"
    ch=[]
    for i,x in enumerate(P):
        for b in range(n):
            j=idx.get(x^(1<<b))
            if j is not None and j>i+1: ch.append((i,j))
    return ch
def check(P,D,ch):
    Ds=set(D); pre=[0]*(len(P)+1)
    for i in range(len(P)): pre[i+1]=pre[i]+(i in Ds)
    if any(d+1 in Ds for d in D): return "consecutive D"
    for i,j in ch:
        if i in Ds or j in Ds: return f"chord at D {i},{j}"
        if (pre[j]-pre[i+1])%2==0: return f"even separation {i},{j}"
    return "ok"
T=load(sys.argv[1]); n=max(T)+1
for a in range(n):
    P,D=project(T,a)
    ch=chords(P,n-1)
    gaps=Counter(j-i for i,j in ch)
    print(f"a={a} uses={T.count(a)} N={len(P)} c={len(D)} N+c-1={len(P)+len(D)-1} chords={len(ch)} check={check(P,D,ch)} chord-span hist={sorted(gaps.items())[:8]}")
