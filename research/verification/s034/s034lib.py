"""S034 shared library (pure Python + numpy, deterministic).

Conventions as in S029-S033: vertices of Q_n are integers 0..2^n-1, bit i is coordinate i (direction i).
Set sizes are VERTEX counts.  N = 2^(n-1).  For S a vertex set, T is its complement (the exterior).

Huang signing: the edge {v, v ^ 2^i} has sign (-1)^popcount(v >> (i+1)); A_n^2 = n I and every square is negative.

Local statistics at a vertex x, for a set X containing x and its complement Y (S034 notation, symmetric in S,T):
  own(x)   = number of neighbours in the same class as x           (r(x) for x in T, deg_S(x) for x in S)
  cross(x) = n - own(x)                                            (sigma(x) for x in T)
  e_k(x)   = sum over cross neighbours u of (k - own(u))
  q(x)     = number of squares through x whose other three corners are in the other class
  gamma(x) = number of y in x's class at Hamming distance 2 with exactly one common neighbour in x's class
"""
from math import comb
import numpy as np


def popc(v):
    return bin(v).count('1')


def hsign(v, i):
    return -1 if popc(v >> (i + 1)) & 1 else 1


def huang(n):
    M = 1 << n
    A = np.zeros((M, M))
    for v in range(M):
        for i in range(n):
            A[v, v ^ (1 << i)] = hsign(v, i)
    return A


def signed_sub(S, n):
    S = list(S)
    idx = {v: k for k, v in enumerate(S)}
    A = np.zeros((len(S), len(S)))
    for v in S:
        for i in range(n):
            u = v ^ (1 << i)
            if u in idx:
                A[idx[v], idx[u]] = hsign(v, i)
    return A, S


def cls(mask_or_set, n):
    """membership array: 1 if in S else 0"""
    M = 1 << n
    if isinstance(mask_or_set, int):
        return [(mask_or_set >> v) & 1 for v in range(M)]
    s = set(mask_or_set)
    return [1 if v in s else 0 for v in range(M)]


def own(c, x, n):
    return sum(1 for i in range(n) if c[x ^ (1 << i)] == c[x])


def local_stats(c, x, n, k):
    """(own, cross, e_k, q, gamma) at x; c = membership array"""
    me = c[x]
    o = own(c, x, n)
    ek = 0
    for i in range(n):
        u = x ^ (1 << i)
        if c[u] != me:
            ek += k - own(c, u, n)
    q = 0
    gam = 0
    for i in range(n):
        for j in range(i + 1, n):
            a, b, y = x ^ (1 << i), x ^ (1 << j), x ^ (1 << i) ^ (1 << j)
            if c[a] != me and c[b] != me and c[y] != me:
                q += 1
            if c[y] == me and (c[a] == me) != (c[b] == me):
                gam += 1
    return o, n - o, ek, q, gam


def components(c, n, side):
    """components of the induced subgraph on {v : c[v] == side}: list of vertex lists"""
    M = 1 << n
    seen = [False] * M
    comps = []
    for v in range(M):
        if c[v] != side or seen[v]:
            continue
        st = [v]
        seen[v] = True
        comp = []
        while st:
            u = st.pop()
            comp.append(u)
            for i in range(n):
                w = u ^ (1 << i)
                if c[w] == side and not seen[w]:
                    seen[w] = True
                    st.append(w)
        comps.append(comp)
    return comps


def cycle_order(comp, c, n):
    """for a 2-regular component (an induced cycle) return (vertex sequence z_0..z_{L-1}, direction word d_1..d_L)
    with z_t = z_{t-1} ^ 2^{d_t} (indices mod L; d[t] is the direction from z_{t-1} to z_t)"""
    side = c[comp[0]]
    def onbrs(v):
        return [v ^ (1 << i) for i in range(n) if c[v ^ (1 << i)] == side]
    z = [comp[0], onbrs(comp[0])[0]]
    while True:
        a, b = onbrs(z[-1])
        nxt = a if a != z[-2] else b
        if nxt == z[0]:
            break
        z.append(nxt)
    assert len(z) == len(comp)
    L = len(z)
    d = [0] * L
    for t in range(L):
        diff = z[t] ^ z[t - 1]
        d[t] = diff.bit_length() - 1
    return z, d


def is_standard_octagon(d):
    L = len(d)
    return L == 8 and all(d[t] == d[(t + 4) % 8] for t in range(8)) and len(set(d[:4])) == 4


def parity_product(A, B, m, n):
    """S = {(w,u) : w in A if |u| even, w in B if |u| odd} in Q_n = Q_m x Q_(n-m), w = low m bits"""
    Aset, Bset = set(A), set(B)
    out = []
    for v in range(1 << n):
        w, u = v & ((1 << m) - 1), v >> m
        if (popc(u) % 2 == 0 and w in Aset) or (popc(u) % 2 == 1 and w in Bset):
            out.append(v)
    return out


def embed_dirs(S_small, dirs, n, base=0):
    """map a subset of Q_m (bit j = direction dirs[j]) into the face base + span(dirs) of Q_n"""
    out = []
    for w in S_small:
        v = base
        for j, dj in enumerate(dirs):
            if (w >> j) & 1:
                v ^= 1 << dj
        out.append(v)
    return out


def binom_ball(n, R):
    return sum(comb(n, i) for i in range(R + 1))
