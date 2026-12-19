"""S031 red-team of the typed balance identity (Lemma 2.2 of the S031 report), exhaustive on the stated classes.
For an induced LF T of Q_n (V vertices, k components) and a coordinate b with crossings X, halves F, G in Q_m (m = n-1),
F' = F \\ X, G' = G \\ X, O = Q_m \\ (F u G), and for each type t:
    D_t := e(F'_t, O) - e(G'_{1-t}, O)
    K_t := m(|F| - c - |P'^{1-t}|) - (e(F) - e(G)) + e_F(X_t) - e_G(X_{1-t})
Claim: D_t = K_t for t = 0, 1, where P' = P \\ X and e_F(X_t) = sum over type-t crossings of their F-degree.
Checked on: every induced LF of Q3 and Q4 (all directions), and every Q5 LF in the lists (V,k) given on the command line.
usage: python3 balance_check.py LISTDIR"""
import sys, os
from s031lib import nbrs, par, is_lf, components

def lfs_small(n):
    """all induced LFs of Q_n (n <= 4) by brute force over subsets"""
    N = 1 << n
    for mask in range(1, 1 << N):
        S = [v for v in range(N) if (mask >> v) & 1]
        k = is_lf(S, n)
        if k is not None: yield S, k

def check(S, k, n):
    """returns number of directions checked; raises AssertionError on a violation"""
    m = n - 1; Sset = set(S); done = 0
    for b in range(n):
        bit = 1 << b
        def proj(v): return (v & (bit - 1)) | ((v >> (b + 1)) << b)
        F = {proj(v) for v in S if not v & bit}; G = {proj(v) for v in S if v & bit}
        X = F & G; c = len(X)
        if c == 0: continue
        Fp = F - X; Gp = G - X; P = F | G; O = set(range(1 << m)) - P
        kF = is_lf(F, m); kG = is_lf(G, m)
        eF = len(F) - kF; eG = len(G) - kG
        for t in (0, 1):
            Dt = sum(1 for v in Fp if par(v) == t for u in nbrs(v, m) if u in O) \
                 - sum(1 for v in Gp if par(v) == 1 - t for u in nbrs(v, m) if u in O)
            Ppp = sum(1 for v in P - X if par(v) == 1 - t)
            eFX = sum(1 for x in X if par(x) == t for u in nbrs(x, m) if u in F)
            eGX = sum(1 for x in X if par(x) == 1 - t for u in nbrs(x, m) if u in G)
            Kt = m * (len(F) - c - Ppp) - (eF - eG) + eFX - eGX
            assert Dt == Kt, (S, b, t, Dt, Kt)
        done += 1
    return done

if __name__ == '__main__':
    for n in (3, 4):
        objs = 0; pairs = 0
        for S, k in lfs_small(n):
            objs += 1; pairs += check(S, k, n)
        print('Q%d: all %d induced LFs, %d (LF, direction) pairs with c >= 1: identity holds' % (n, objs, pairs))
    if len(sys.argv) > 1:
        d = sys.argv[1]
        for fn in sorted(os.listdir(d)):
            if not fn.startswith('lf5_'): continue
            masks = [int(l) for l in open(os.path.join(d, fn)) if l.strip()]
            pairs = 0
            for mk in masks:
                S = [v for v in range(32) if (mk >> v) & 1]
                pairs += check(S, None, 5)
            print('Q5 %s: %d LFs, %d (LF, direction) pairs: identity holds' % (fn, len(masks), pairs))
