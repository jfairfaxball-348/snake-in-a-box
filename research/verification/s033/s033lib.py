"""S033 shared library (pure Python + numpy, deterministic).

Conventions (as in S029-S032): vertices of Q_n are integers 0..2^n-1, bit i = coordinate i+1.
Edge convention for snakes and coils; all set sizes below are VERTEX counts.

Huang signing: A_1 = [[0,1],[1,0]], A_n = [[A_{n-1}, I], [I, -A_{n-1}]] (new coordinate = top bit).
The edge {v, v ^ 2^i} then has sign (-1)^{popcount(v >> (i+1))}, and A_n^2 = n I.
"""
from fractions import Fraction
from math import comb


def popc(v):
    return bin(v).count('1')


def nbrs(v, n):
    return [v ^ (1 << i) for i in range(n)]


def hsign(v, i):
    """Huang sign of the edge {v, v ^ 2^i}"""
    return -1 if popc(v >> (i + 1)) & 1 else 1


def signed_matrix(S, n):
    """Huang-signed adjacency matrix of the induced subgraph on the ordered list S (list of lists of ints)"""
    idx = {v: k for k, v in enumerate(S)}
    m = len(S)
    M = [[0] * m for _ in range(m)]
    for v in S:
        for i in range(n):
            u = v ^ (1 << i)
            if u in idx:
                M[idx[v]][idx[u]] = hsign(v, i)
    return M


def matmul(A, B):
    m, k, p = len(A), len(B), len(B[0]) if B else 0
    return [[sum(A[r][t] * B[t][c] for t in range(k) if A[r][t]) for c in range(p)] for r in range(m)]


def rank_exact(M):
    """exact rank of an integer matrix (fraction-free Gaussian elimination over Q)"""
    A = [[Fraction(x) for x in row] for row in M]
    if not A:
        return 0
    rows, cols = len(A), len(A[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
        if r == rows:
            break
    return r


def degs(S, n):
    Sset = set(S)
    return {v: sum(1 for u in nbrs(v, n) if u in Sset) for v in S}


def structure(S, n):
    """(s, E, W, F4, p, i): vertices, induced edges, cherries (sum C(deg,2)), induced 4-cycles (squares inside S),
    path components with >= 2 vertices, isolated vertices (the last two meaningful only when Delta(S) <= 2)"""
    Sset = set(S)
    d = degs(S, n)
    E = sum(d.values()) // 2
    W = sum(comb(x, 2) for x in d.values())
    F4 = 0
    for v in S:
        for i in range(n):
            for j in range(i + 1, n):
                a, b, c = v ^ (1 << i), v ^ (1 << j), v ^ (1 << i) ^ (1 << j)
                if a in Sset and b in Sset and c in Sset:
                    F4 += 1
    F4 //= 4
    # components
    seen = set(); p = 0; iso = 0
    for v in S:
        if v in seen:
            continue
        st = [v]; seen.add(v); comp = []
        while st:
            u = st.pop(); comp.append(u)
            for w in nbrs(u, n):
                if w in Sset and w not in seen:
                    seen.add(w); st.append(w)
        if len(comp) == 1:
            iso += 1
        elif any(d[u] <= 1 for u in comp):
            p += 1
    return len(S), E, W, F4, p, iso


def square_occupancy(S, n):
    """F[j] = number of squares (4-cycles of Q_n) with exactly j corners in S; j = 2 split into adjacent/opposite"""
    Sset = set(S)
    F = {0: 0, 1: 0, '2adj': 0, '2opp': 0, 3: 0, 4: 0}
    for v in range(1 << n):
        for i in range(n):
            if (v >> i) & 1:
                continue
            for j in range(i + 1, n):
                if (v >> j) & 1:
                    continue
                c = [v, v | (1 << i), v | (1 << i) | (1 << j), v | (1 << j)]   # cyclic order
                inS = [x in Sset for x in c]
                k = sum(inS)
                if k == 2:
                    F['2adj' if (inS[0] and inS[1]) or (inS[1] and inS[2]) or (inS[2] and inS[3]) or (inS[3] and inS[0]) else '2opp'] += 1
                else:
                    F[k] += 1
    return F


def exterior_profiles(S, n):
    """for every exterior vertex x: dict with sigma (S-degree), r = n - sigma, e (sum over S-neighbours u of
    (2 - deg_S u)), q (three-S squares with sole exterior corner x), t (all-exterior squares at x), K (sorted
    exterior degrees of exterior neighbours), gamma_T (open pairs of the exterior graph at x)"""
    Sset = set(S)
    N = 1 << n
    dS = degs(S, n)
    T = [x for x in range(N) if x not in Sset]
    Tset = set(T)
    rdeg = {x: sum(1 for u in nbrs(x, n) if u in Tset) for x in T}
    out = {}
    for x in T:
        sig = n - rdeg[x]
        e = sum(2 - dS[u] for u in nbrs(x, n) if u in Sset)
        q = t = 0
        for i in range(n):
            for j in range(i + 1, n):
                a, b, c = x ^ (1 << i), x ^ (1 << j), x ^ (1 << i) ^ (1 << j)
                ina, inb, inc = a in Sset, b in Sset, c in Sset
                if ina and inb and inc:
                    q += 1
                if not ina and not inb and not inc:
                    t += 1
        K = sorted(rdeg[y] for y in nbrs(x, n) if y in Tset)
        # open pairs of the exterior graph at x: w at distance 2 with exactly one common neighbour in T
        gam = 0
        for i in range(n):
            for j in range(i + 1, n):
                w = x ^ (1 << i) ^ (1 << j)
                if w not in Tset:
                    continue
                c1, c2 = x ^ (1 << i), x ^ (1 << j)
                if (c1 in Tset) != (c2 in Tset):
                    gam += 1
        out[x] = dict(sigma=sig, r=rdeg[x], e=e, q=q, t=t, K=K, gamma=gam)
    return out


def gamma_inside(S, n):
    """open pairs of the induced graph on S, per vertex"""
    Sset = set(S)
    g = {}
    for x in S:
        c = 0
        for i in range(n):
            for j in range(i + 1, n):
                w = x ^ (1 << i) ^ (1 << j)
                if w not in Sset:
                    continue
                c1, c2 = x ^ (1 << i), x ^ (1 << j)
                if (c1 in Sset) != (c2 in Sset):
                    c += 1
        g[x] = c
    return g


def eight_cycle_half(n):
    """the rule-defined exact-half 2-regular set of Q_n (n >= 4): H = {(w,u) : w in C if |u| even, w in C' if |u| odd},
    w = first four coordinates, u = remaining n-4, C = induced 8-cycle 0000,1000,1100,1110,1111,0111,0011,0001 of Q4
    (prefix/suffix cycle) and C' = its complement (also an induced 8-cycle)"""
    C = [0b0000, 0b0001, 0b0011, 0b0111, 0b1111, 0b1110, 0b1100, 0b1000]
    Cset = set(C)
    H = []
    for v in range(1 << n):
        w, u = v & 15, v >> 4
        if (popc(u) % 2 == 0) == (w in Cset):
            H.append(v)
    return H


def load_masks(path):
    with open(path) as f:
        return [int(l) for l in f if l.strip()]


def mask_to_list(mask, N):
    return [v for v in range(N) if (mask >> v) & 1]
