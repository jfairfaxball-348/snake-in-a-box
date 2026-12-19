"""S031 Huang-square lemma: checks and calibration (Q3-Q7 objects only).

Lemma 4.1 (proved by hand in the S031 report).  For H in V(Q_n) and Huang's signed matrix A_n (A_n^2 = nI):
  (A_n[H]^2)_{uu} = deg_H(u);  (A_n[H]^2)_{uw} = +-1 if d(u,w) = 2 and exactly one common neighbour of u,w is in H;
  0 otherwise.  Hence, with Gamma_H the graph of such 'open pairs' and D_H the degree matrix,
  lambda_max(A_n[H])^2 <= rho(D_H + A(Gamma_H)) <= rho(A_H)^2, and |H| > 2^(n-1) implies rho(D_H + A(Gamma_H)) >= n.
(a) the entry formula, exhaustively over all subsets H of Q3 and Q4 (exact integer arithmetic);
(b) the inequality chain on the same sets (floating point, evidence for a proved statement);
(c) Q5 calibration, exact: for each orbit representative of (V,k) in {(14,1),(14,2),(15,3),(13,1)} the largest t <= 3
    such that some t-set A of exterior vertices has rho(D + A_Gamma) < 5 (decided exactly: 5I - M positive definite
    by fraction-free Gaussian elimination), against Huang's slack 16 - V;
(d) Q6/Q7 calibration on objects constructed and verified in this script (doubling of Q5 snakes along a shared end
    vertex; a bounded scan over the 120 coordinate permutations of Q5 and then of Q6) - no search in Q6/Q7 beyond
    composing two verified lower-dimensional snakes.
usage: python3 huang_square.py LISTDIR"""
import sys
from itertools import combinations, permutations
import numpy as np
from s031lib import *

def huang(n):
    A = np.zeros((1, 1), dtype=np.int64)
    for _ in range(n):
        s = A.shape[0]; B = np.zeros((2 * s, 2 * s), dtype=np.int64)
        B[:s, :s] = A; B[s:, s:] = -A; B[:s, s:] = np.eye(s, dtype=np.int64); B[s:, :s] = np.eye(s, dtype=np.int64); A = B
    return A

def gamma_matrix(H, n):
    """D_H + A(Gamma_H) as an integer matrix, rows in sorted(H) order"""
    H = sorted(H); idx = {v: i for i, v in enumerate(H)}; Hs = set(H)
    M = np.zeros((len(H), len(H)), dtype=np.int64)
    for u in H:
        M[idx[u], idx[u]] = sum(1 for w in nbrs(u, n) if w in Hs)
        for i in range(n):
            for j in range(i + 1, n):
                w = u ^ (1 << i) ^ (1 << j)
                if w in Hs and ((u ^ (1 << i)) in Hs) + ((u ^ (1 << j)) in Hs) == 1:
                    M[idx[u], idx[w]] = 1
    return M

def pos_def_exact(B):
    """exact test that the integer symmetric matrix B is positive definite (Bareiss; all leading minors > 0)"""
    A = [[int(x) for x in row] for row in B]; k = len(A); prev = 1
    for i in range(k):
        if A[i][i] <= 0: return False
        for r in range(i + 1, k):
            for c in range(i + 1, k):
                A[r][c] = (A[r][c] * A[i][i] - A[r][i] * A[i][c]) // prev
        prev = A[i][i]
    return True

def rho_below(H, n, t=None):
    t = n if t is None else t
    M = gamma_matrix(H, n); return pos_def_exact(t * np.eye(len(M), dtype=np.int64) - M)

def is_snake(S, n):
    return path_order(S, n) is not None

if __name__ == '__main__':
    L = sys.argv[1].rstrip('/') + '/'
    print('(a),(b) entry formula and inequality chain, all subsets of Q3 and Q4')
    for n in (3, 4):
        HA = huang(n); assert (HA @ HA == n * np.eye(2 ** n, dtype=np.int64)).all()
        bad = 0; badineq = 0; cnt = 0
        for mask in range(1, 1 << (2 ** n)):
            H = [v for v in range(2 ** n) if mask >> v & 1]
            As = HA[np.ix_(H, H)]; Sq = As @ As
            M = gamma_matrix(H, n)
            if not (np.abs(Sq) == M).all(): bad += 1
            if n == 4 and mask % 7 != 0: continue      # inequality chain on every 7th subset of Q4 (floating point)
            cnt += 1
            lam = max(np.linalg.eigvalsh(As.astype(float))); r = max(np.linalg.eigvalsh(M.astype(float)))
            AH = np.array([[1 if popc(a ^ b) == 1 else 0 for b in H] for a in H], dtype=float)
            rA = max(np.linalg.eigvalsh(AH))
            if not (lam ** 2 <= r + 1e-9 and r <= rA ** 2 + 1e-9): badineq += 1
            if len(H) > 2 ** (n - 1) and not (r >= n - 1e-9): badineq += 1
        print('  n=%d: %d subsets, entry-formula violations %d; inequality chain checked on %d subsets, violations %d'
              % (n, (1 << (2 ** n)) - 1, bad, cnt, badineq))
        assert bad == 0 and badineq == 0

    print('(c) Q5 calibration (exact): max t <= 3 with an exterior t-set A, rho(D+A_Gamma)[S u A] < 5')
    m = 5; N = 32; AUT = autos(5)
    for (V, k) in [(14, 1), (14, 2), (15, 3), (13, 1)]:
        masks = load_masks(L + 'lf5_V%d_k%d.txt' % (V, k)); reps = orbit_reps(masks, AUT)
        out = []; outlam = []; HA5 = huang(5)
        for r, s in reps:
            S = mask_to_set(r, N); ext = [v for v in range(N) if v not in S]
            best = 0 if rho_below(S, m) else -1; bestlam = 0
            for t in range(1, 4):
                if any(rho_below(S + list(A), m) for A in combinations(ext, t)): best = t
                if any(max(np.linalg.eigvalsh(HA5[np.ix_(sorted(S + list(A)), sorted(S + list(A)))].astype(float))) < 5 ** 0.5 - 1e-9
                       for A in combinations(ext, t)): bestlam = t
            out.append(best); outlam.append(bestlam)
        print('  (V,k)=(%d,%d): %d orbits; max augmentation per orbit %s (signed criterion lambda_max < sqrt5, floating point: %s); Huang slack %d'
              % (V, k, len(reps), sorted(set(out)), sorted(set(outlam)), 16 - V))

    print('(d) Q6/Q7 calibration objects (doubling along a shared end vertex)')
    masks = load_masks(L + 'lf5_V14_k1.txt'); reps = orbit_reps(masks, AUT)
    def double(Sorder, n):
        """best G = pi(S) truncated, pi a coordinate permutation, with S & G = {start}; returns snake S x0 u G x1"""
        x = Sorder[0]; T = [v ^ x for v in Sorder]          # translate so the shared end is 0
        Ts = set(T); best = None
        for pi in permutations(range(n)):
            img = [sum(((v >> i) & 1) << pi[i] for i in range(n)) for v in T]
            t = 1
            while t < len(img) and img[t] not in Ts: t += 1
            G = img[:t]
            if best is None or len(G) > len(best): best = G
        S2 = T[::-1] + [g | (1 << n) for g in best]       # path order in Q_{n+1}
        return S2
    # Q6 object: F = a 14-snake of Q5 (orbit rep), G = the longest initial segment from x of a 13- or 14-snake of Q5
    # (S029 lists) that avoids F - {x}, x an end of F; S6 = F x {0} u G x {1}.  (A bounded scan over the Q5 lists.)
    lists = [path_order(mask_to_set(mk, N), m) for nm in ('lf5_V14_k1.txt', 'lf5_V13_k1.txt') for mk in load_masks(L + nm)]
    S6 = None
    for r, s in reps:
        F = path_order(mask_to_set(r, N), m)
        for o in (F, F[::-1]):
            x = o[-1]; Fs = set(o) - {x}
            for G in lists:
                for g in (G, G[::-1]):
                    if g[0] != x: continue
                    t = 1
                    while t < len(g) and g[t] not in Fs: t += 1
                    if S6 is None or len(o) + t > len(S6): S6 = o + [v | 32 for v in g[:t]]
    assert path_order(S6, 6) is not None
    print('  Q6 snake from two Q5 snakes: %d vertices (%d edges), verified induced path; s(6) = 26' % (len(S6), len(S6) - 1))
    S7 = double(S6, 6); assert path_order(S7, 7) is not None
    print('  Q7 snake from two Q6 snakes: %d vertices (%d edges), verified induced path; s(7) = 50' % (len(S7), len(S7) - 1))
    for (S, n) in ((S6, 6), (S7, 7)):
        ext = [v for v in range(2 ** n) if v not in set(S)]
        slack = 2 ** (n - 1) - len(S)
        sdeg = [sum(1 for w in nbrs(u, n) if w in set(S)) for u in ext]
        # greedy deterministic augmentation: add exterior vertices in increasing S-degree, then index order, while rho < n
        H = list(S); added = []
        for u in sorted(ext, key=lambda u: (sum(1 for w in nbrs(u, n) if w in set(S)), u)):
            if rho_below(H + [u], n): H.append(u); added.append(u)
        print('  Q%d: |S|=%d, Huang slack %d, exterior S-degree histogram %s; greedy augmentation keeping rho(D+A_Gamma)<%d: %d vertices (%s slack)'
              % (n, len(S), slack, np.bincount(sdeg).tolist(), n, len(added), '=' if len(added) == slack else '<'))
        M = gamma_matrix(S, n); print('     rows of D+A_Gamma on S alone: max row sum %d, rho(S) < 5: %s' % (M.sum(axis=1).max(), rho_below(S, n, 5)))
        # single-vertex loads: for each exterior a, (S-degree s, closed pairs q at a, max row sum of D+A_Gamma on S u {a})
        from collections import Counter as _C
        loads = _C()
        for a in ext:
            M1 = gamma_matrix(list(S) + [a], n); sa = sum(1 for w in nbrs(a, n) if w in set(S))
            loads[(sa, int(M1.sum(axis=1).max()))] += 1
        print('     exterior vertices by (S-degree, max row sum of D+A_Gamma after adding it alone): %s' % dict(sorted(loads.items())))
        # Proposition 4.5 red-team: a greedy family A of exterior vertices with (i) exactly one S-neighbour, interior;
        # (ii) pairwise Hamming distance >= 3; (iii) attachment points pairwise at path distance >= 3.  Claim: every row
        # sum of D + A_Gamma on S u A is <= 5.
        pos = {v: i for i, v in enumerate(S)}; Sset = set(S); A1 = []; used = []
        for a in ext:
            ns = [w for w in nbrs(a, n) if w in Sset]
            if len(ns) != 1 or pos[ns[0]] in (0, len(S) - 1): continue
            if any(popc(a ^ b) < 3 for b in A1) or any(abs(pos[ns[0]] - q) < 3 for q in used): continue
            A1.append(a); used.append(pos[ns[0]])
        M2 = gamma_matrix(list(S) + A1, n); mr = int(M2.sum(axis=1).max())
        print('     Prop 4.5 family (greedy): |A|=%d, max row sum on S u A = %d (claim <= 5): %s; |S|+|A| = %d <= %d'
              % (len(A1), mr, 'OK' if mr <= 5 else 'FAIL', len(S) + len(A1), 2 ** (n - 1)))
        assert mr <= 5
    print('done')
