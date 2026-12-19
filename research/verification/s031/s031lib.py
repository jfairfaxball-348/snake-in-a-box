"""S031 shared library (pure Python, deterministic).  Vertices of Q_n are integers 0..2^n-1; bit i = coordinate i+1.
Bit strings are printed coordinate 1 first.  Edge convention: snake length = edges; coil length = vertices.
Reuses the S030 conventions (s030lib.py) verbatim where they overlap."""
import os, sys
from itertools import permutations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's030'))
from s030lib import nbrs, par, bits, vtx, components, is_lf, glue, lift_is_lf   # noqa: F401

def popc(v): return bin(v).count('1')

def autos(m):
    """all 2^m m! automorphisms of Q_m as lists img[v]"""
    N = 1 << m; out = []
    for p in permutations(range(m)):
        img = [sum(((v >> i) & 1) << p[i] for i in range(m)) for v in range(N)]
        for t in range(N): out.append([w ^ t for w in img])
    return out

def path_order(S, n):
    """if S induces a path in Q_n, return its vertices in path order (from the smaller end), else None"""
    S = set(S)
    adj = {v: [u for u in nbrs(v, n) if u in S] for v in S}
    if any(len(a) > 2 for a in adj.values()): return None
    ends = sorted(v for v in S if len(adj[v]) <= 1)
    if len(S) == 1: return list(S)
    if len(ends) != 2: return None
    out = [ends[0]]; prev = None
    while len(out) < len(S):
        nxt = [u for u in adj[out[-1]] if u != prev]
        if not nxt: return None
        prev = out[-1]; out.append(nxt[0])
    return out if out[-1] == ends[1] else None

def letter_counts(order, n):
    """number of edges of the path in each coordinate"""
    c = [0] * n
    for a, b in zip(order, order[1:]):
        c[(a ^ b).bit_length() - 1] += 1
    return c

def load_masks(path):
    with open(path) as f:
        return [int(l) for l in f if l.strip()]

def mask_to_set(mask, N): return [v for v in range(N) if (mask >> v) & 1]

def canon_mask(mask, AUT):
    N = len(AUT[0])
    vs = [v for v in range(N) if (mask >> v) & 1]
    return min(sum(1 << a[v] for v in vs) for a in AUT)

def orbit_reps(masks, AUT):
    """orbit marking: returns sorted list of (minimum mask of orbit, orbit size); every mask must lie in some orbit"""
    pool = set(masks); reps = []
    for mk in sorted(masks):
        if mk not in pool: continue
        vs = [v for v in range(len(AUT[0])) if (mk >> v) & 1]
        orb = {sum(1 << a[v] for v in vs) for a in AUT}
        assert orb <= pool, 'orbit leaves the list'
        pool -= orb; reps.append((min(orb), len(orb)))
    return sorted(reps)
