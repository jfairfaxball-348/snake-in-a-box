# Brute-force validation of the Rust exact window/end search on small random snakes.
import random, subprocess, sys
def induced_paths_from(start, n, O):
    """all induced extensions from start (in O): yields tuples of added vertices"""
    Oset=set(O)
    res=[]
    def ok(path, y):
        if y in Oset or y in path: return False
        # neighbours of y in O ∪ path must be exactly the end
        end = path[-1] if path else start
        for b in range(n):
            z=y^(1<<b)
            if z==end: continue
            if z in Oset or z in path: return False
        return True
    def dfs(path):
        res.append(tuple(path))
        end = path[-1] if path else start
        for b in range(n):
            y=end^(1<<b)
            if ok(path,y):
                path.append(y); dfs(path); path.pop()
    dfs([])
    return res
def is_snake(V,n):
    S={x:i for i,x in enumerate(V)}
    if len(S)!=len(V): return False
    for i,x in enumerate(V):
        for b in range(n):
            j=S.get(x^(1<<b))
            if j is not None and abs(j-i)!=1: return False
    return True
def brute_bridge(V,n,W):
    L=len(V)-1; mg=None
    for i in range(L):
        for k in range(1,W+1):
            j=i+k+1
            if j>L: break
            O=V[:i+1]+V[j:]
            best=-1
            # enumerate induced paths from V[i] whose last vertex is adjacent to V[j]
            for p in induced_paths_from(V[i],n,[x for x in O if x!=V[j]]):
                if not p: continue
                if bin(p[-1]^V[j]).count('1')!=1: continue
                NV=V[:i+1]+list(p)+V[j:]
                if is_snake(NV,n): best=max(best,len(p))
            g=best-k
            mg=g if mg is None else max(mg,g)
    return mg
def brute_ends(V,n,W):
    L=len(V)-1; bg=None
    for a in range(W+1):
        for b in range(W-a+1):
            if a+b+2>L: continue
            core=V[a:L-b+1]
            best=0
            P1=induced_paths_from(core[0],n,core)
            for p1 in P1:
                O=core+list(p1)
                for p2 in induced_paths_from(core[-1],n,O):
                    best=max(best,len(p1)+len(p2))
            g=best-(a+b)
            bg=g if bg is None else max(bg,g)
    return bg
def rand_snake(n,L):
    while True:
        V=[0]
        while len(V)<L+1:
            end=V[-1]; cand=[]
            for b in range(n):
                y=end^(1<<b)
                if y in V: continue
                if all((y^(1<<c)) not in V or (y^(1<<c))==end for c in range(n)): cand.append(y)
            if not cand: break
            V.append(random.choice(cand))
        if len(V)>=6: return V
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
exe=sys.argv[2]
bad=0
for trial in range(40):
    n=random.choice([5,6])
    V=rand_snake(n,40)
    T=''.join(str((a^b).bit_length()-1) for a,b in zip(V,V[1:]))
    open('t.txt','w').write(T)
    W=4
    out=subprocess.run([exe,'bridge','t.txt',str(W),'100000000','x', str(n)] if False else [exe,'bridge','t.txt',str(W),'100000000',str(n)],capture_output=True,text=True).stdout
    rb=int(out.strip().split('\n')[-1].split('maxgain ')[1].split()[0])
    bb=brute_bridge(V,n,W)
    out2=subprocess.run([exe,'ends','t.txt',str(W),'100000000',str(n)],capture_output=True,text=True).stdout
    re_=int(out2.strip().split('\n')[-1].split('best_gain ')[1].split()[0])
    be=brute_ends(V,n,W)
    flag = not ((rb==bb) or (bb>=2 and rb>=2)) or not ((re_==be) or (be>=1 and re_>=1))
    bad+=flag
    print(trial,n,len(V)-1,"bridge",rb,bb,"ends",re_,be,"MISMATCH" if flag else "")
print("mismatches",bad)
