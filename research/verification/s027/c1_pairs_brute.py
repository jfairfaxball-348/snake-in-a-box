# Exact c=1 pair maximum P1(n): two Q_n snakes from 0, sharing only vertex 0 (adjacency allowed).
import sys
sys.setrecursionlimit(10000)
def snakes_from0(n):
    out=[]
    def dfs(path, S):
        out.append(sum(1<<x for x in path) and (len(path), sum(1<<x for x in path)))
        end=path[-1]
        for b in range(n):
            y=end^(1<<b)
            if y in S: continue
            if any((y^(1<<c)) in S and (y^(1<<c))!=end for c in range(n)): continue
            path.append(y); S.add(y); dfs(path,S); S.discard(y); path.pop()
    dfs([0],{0}); return out
for n in range(3,int(sys.argv[1])+1):
    L=sorted(set(snakes_from0(n)),reverse=True)
    best=0; arg=None
    for i,(a,ma) in enumerate(L):
        if a+L[0][0]<=best: break
        for (b,mb) in L:
            if a+b<=best: break
            if ma & mb == 1:
                best=a+b; arg=(a,b); break
    print(n,"P1 =",best,"vertices",arg,"-> Q%d snake edges"%(n+1),best-1)
