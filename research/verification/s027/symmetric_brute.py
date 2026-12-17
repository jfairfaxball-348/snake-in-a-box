# Independent brute-force check of symmetric-class maxima in small dimensions.
import itertools, sys
def snakes_from0(n):
    """yield every induced path from 0 in Q_n as a vertex list (all prefixes)."""
    out=[]
    def dfs(path, S):
        out.append(list(path))
        end=path[-1]
        for b in range(n):
            y=end^(1<<b)
            if y in S: continue
            if any((y^(1<<c)) in S and (y^(1<<c))!=end for c in range(n)): continue
            path.append(y); S.add(y); dfs(path,S); S.discard(y); path.pop()
    dfs([0],{0}); return out
def apply(P,x):
    return sum(1<<P[i] for i in range(len(P)) if x>>i&1)
def D(n, snakes):
    best=0
    for P in itertools.permutations(range(n)):
        for F in snakes:
            if 2*len(F)-1<=best: continue
            img={apply(P,x) for x in F}
            if img & set(F) == {0}: best=2*len(F)-1
    return best
def C(n, snakes):
    best=0
    for P in itertools.permutations(range(n)):
        for F in snakes:
            if len(F)<3 or 2*len(F)<=best: continue
            x1=F[-1]
            if apply(P,x1)!=x1: continue
            img={apply(P,x)^x1 for x in F}
            if img & set(F) == {0,x1}: best=2*len(F)
    return best
def R(n, snakes):  # even reversal symmetric: H from 0, P involution, H ∪ P(H) induced, overlap {0}
    best=0
    invs=[P for P in itertools.permutations(range(n)) if all(P[P[i]]==i for i in range(n)) and any(P[i]!=i for i in range(n))]
    for P in invs:
        for H in snakes:
            if 2*(len(H)-1)<=best or len(H)<2: continue
            S=[apply(P,x) for x in H[::-1]]+H[1:]
            if len(set(S))!=len(S): continue
            idx={x:i for i,x in enumerate(S)}
            ok=all(abs(idx[x^(1<<b)]-i)==1 for i,x in enumerate(S) for b in range(n) if (x^(1<<b)) in idx)
            if ok: best=2*(len(H)-1)
    return best
for n in range(3,int(sys.argv[1])+1):
    sn=snakes_from0(n)
    print(n, "paths",len(sn), "D",D(n,sn), "C",C(n,sn), "R",R(n,sn))
