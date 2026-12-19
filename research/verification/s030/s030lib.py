"""S030 shared library (pure Python, deterministic).  Vertices of Q_n are integers 0..2^n-1; bit i = coordinate i+1.
Bit strings are printed coordinate 1 first.  Edge convention: snake length = edges; coil length = vertices."""
from itertools import product

def nbrs(v, n): return [v ^ (1 << i) for i in range(n)]
def par(v): return bin(v).count('1') & 1
def bits(v, n): return ''.join(str((v >> i) & 1) for i in range(n))
def vtx(s): return sum(int(c) << i for i, c in enumerate(s))          # inverse of bits()

def components(S, n, edges=None):
    """connected components of the graph on S whose edges are given (default: induced edges of Q_n)"""
    S = set(S); seen = set(); comps = []
    if edges is None:
        adj = {v: [u for u in nbrs(v, n) if u in S] for v in S}
    else:
        adj = {v: [] for v in S}
        for a, b in edges: adj[a].append(b); adj[b].append(a)
    for s in sorted(S):
        if s in seen: continue
        st = [s]; seen.add(s); comp = []
        while st:
            u = st.pop(); comp.append(u)
            for w in adj[u]:
                if w not in seen: seen.add(w); st.append(w)
        comps.append(comp)
    return comps, adj

def is_lf(S, n):
    """number of components if S induces a linear forest of Q_n, else None"""
    S = set(S)
    if not S: return 0
    comps, adj = components(S, n)
    if max(len(a) for a in adj.values()) > 2: return None
    e = sum(len(a) for a in adj.values()) // 2
    return len(comps) if e == len(S) - len(comps) else None

def glue(F, G, n):
    """Glued graph of halves F, G (crossings X = F & G identified): vertex set F|G, edges = induced edges of F and
    of G.  Returns (number of components, max degree, acyclic?)"""
    F = set(F); G = set(G); U = F | G; E = set()
    for H in (F, G):
        for v in H:
            for u in nbrs(v, n):
                if u in H and u > v: E.add((v, u))
    comps, adj = components(U, n, E)
    md = max((len(a) for a in adj.values()), default=0)
    return len(comps), md, len(E) == len(U) - len(comps), adj

def lift_is_lf(F, G, n):
    """Is T = F x {0} u G x {1} an induced linear forest of Q_{n+1}?  Returns its number of components or None."""
    T = set(F) | set(v | (1 << n) for v in G)
    return is_lf(T, n + 1)
