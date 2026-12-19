"""S032 Task 4/5: exact load calculus for the Huang-square criterion (S032 report, section 4).
  (a) Row-sum identity: for every H in Q_n, 1^T (D_H + A(Gamma_H)) 1 = sum_v deg_H(v)^2 - 8 sq(H), sq = induced 4-cycles.
      Checked over all subsets of Q3 and Q4 (exhaustive).
  (b) Singleton loads: for a snake S and an exterior vertex a with sigma S-neighbours, q three-S squares at a and
      e adjacent endpoints, row(a) = 3 sigma - e - 2q, and for an S-neighbour u of a with u-2, u+2 on S,
      row(u) = 4 + sigma - 2 q_u.  Checked on every exterior vertex of every 14-vertex snake of Q5 (S029 list).
  (c) Exact weighted certificate (hand): weights 1 on S, 2 on an isolated a with sigma <= 4 give all row ratios < n = 9.
      Checked exactly (integers) on the abstract local model for every even-gap pattern with gaps <= 8.
  (d) Local spectral table (floating point, evidence with margin): max over even-gap patterns of rho(M) for one
      added vertex in the abstract model, sigma = 1..7.
  (e) S009 moment layer at s = 193 (exact integers): the population sigma in {3,4,5} with (n3, n4, n5) = (1, 240, 78)
      and F = 212 satisfies every aggregate identity (count, sum sigma, sum C(sigma,2), sum M), and the q, e, t sums
      fit under their pointwise caps; the admissible F-range for {3,4,5}-populations is [212, 272].
  (f) Clean ladders (Proposition 4.8): for the first 300 snakes of the Q5 list, placed in Q7, every segment s_i..s_j and letter e
      absent from the edges incident to the segment, whose translates t_k = s_k + e each have exactly one S-neighbour,
      gives max row of D + A_Gamma on S u {t_k} at most 5.
usage: python3 huang_load.py [LISTDIR]"""
import sys, itertools
from collections import Counter
from s032lib import *

def gamma_rows(H, n):
    H = set(H); rows = {}
    for u in H:
        d = sum(1 for w in nbrs(u, n) if w in H)
        g = 0
        for i in range(n):
            for j in range(i + 1, n):
                w = u ^ (1 << i) ^ (1 << j)
                if w not in H: continue
                c = ((u ^ (1 << i)) in H) + ((u ^ (1 << j)) in H)
                if c == 1: g += 1
        rows[u] = d + g
    return rows

def squares(H, n):
    H = set(H); cnt = 0
    for u in H:
        for i in range(n):
            for j in range(i + 1, n):
                if all(v in H for v in (u ^ (1 << i), u ^ (1 << j), u ^ (1 << i) ^ (1 << j))): cnt += 1
    return cnt // 4

ok = True
for n in (3, 4):
    bad = 0
    for mask in range(1 << (1 << n)):
        H = [v for v in range(1 << n) if (mask >> v) & 1]
        r = gamma_rows(H, n)
        lhs = sum(r.values())
        rhs = sum(sum(1 for w in nbrs(v, n) if w in set(H)) ** 2 for v in H) - 8 * squares(H, n)
        if lhs != rhs: bad += 1
    print('(a) row-sum identity, all %d subsets of Q%d: violations %d' % (1 << (1 << n), n, bad))
    ok &= bad == 0

if len(sys.argv) > 1:
    masks = load_masks(sys.argv[1] + '/lf5_V14_k1.txt')
    st = Counter(); badA = badU = 0
    for mk in masks:
        S = mask_to_set(mk, 32); o = path_order(S, 5); pos = {v: i for i, v in enumerate(o)}; Ss = set(S)
        for a in range(32):
            if a in Ss: continue
            NS = [u for u in nbrs(a, 5) if u in Ss]
            if not NS: continue
            P = sorted(pos[u] for u in NS)
            q = sum(1 for i in P for j in P if j == i + 2)
            e = sum(1 for i in P if i in (0, len(o) - 1))
            rows = gamma_rows(S + [a], 5)
            if rows[a] != 3 * len(NS) - e - 2 * q: badA += 1
            for i in P:
                if 2 <= i <= len(o) - 3:
                    qu = sum(1 for j in P if abs(j - i) == 2)
                    if rows[o[i]] != 4 + len(NS) - 2 * qu: badU += 1
            st[len(NS)] += 1
    print('(b) singleton formulas on all exterior vertices of the 15,360 Q5 snakes: (sigma: count) %s; '
          'row(a) violations %d, row(u) violations %d' % (dict(sorted(st.items())), badA, badU))
    ok &= badA == 0 and badU == 0

def model(L, pos):
    """abstract local model: path 0..L-1, one added vertex a (index L) adjacent to pos; returns M as dict-of-rows"""
    n = L + 1; A = L; S = set(pos)
    M = [[0] * n for _ in range(n)]
    for i in range(L): M[i][i] = (i > 0) + (i < L - 1)
    for p in pos: M[p][p] += 1
    M[A][A] = len(pos)
    G = set()
    for i in range(L - 2):
        if not (i in S and i + 2 in S): G.add((i, i + 2))
    for p in pos:
        for w in (p - 1, p + 1):
            if 0 <= w < L and (2 * w - p) not in S: G.add((w, A))
    for p, r in itertools.combinations(pos, 2):
        if abs(p - r) != 2: G.add((p, r))
    for i, j in G: M[i][j] = M[j][i] = 1
    return M

L = 70; worstw = 0; okw = True
for sigma in range(1, 5):
    for gaps in itertools.product((2, 4, 6, 8), repeat=sigma - 1):
        pos = [20]
        for g in gaps: pos.append(pos[-1] + g)
        M = model(L, pos); w = [1] * L + [2]
        for i in range(L + 1):
            val = sum(M[i][j] * w[j] for j in range(L + 1))
            if not val < 9 * w[i]: okw = False
            worstw = max(worstw, val / w[i])
print('(c) weights (1 on S, 2 on a), sigma <= 4, all even gaps <= 8: every row ratio < 9: %s (max ratio %.3f)' % (okw, worstw))
ok &= okw
try:
    import numpy as np
    for sigma in range(1, 8):
        best = 0
        for gaps in itertools.product((2, 4, 6, 8), repeat=sigma - 1):
            pos = [20]
            for g in gaps: pos.append(pos[-1] + g)
            best = max(best, max(np.linalg.eigvalsh(np.array(model(L, pos), dtype=float))))
        print('(d) sigma=%d: max rho(M) over even gaps <= 8 = %.4f  (%s 9)' % (sigma, best, '<' if best < 9 else '>='))
except ImportError:
    print('(d) numpy unavailable: skipped')
s = 193; T = 512 - s
def moments_ok(n, F):
    tot = sum(n.values()); S1 = sum(k * v for k, v in n.items()); S2 = sum(k * (k - 1) // 2 * v for k, v in n.items())
    SM = sum((7 - k) * (6 - k) * v for k, v in n.items()) - 4 * F          # M = (r-2)(r-3) - t with r = 9 - sigma
    capq = sum((k - 1) * v for k, v in n.items()); capt = sum((9 - k) * (8 - k) // 2 * v for k, v in n.items())
    return (tot == T and S1 == 7 * s + 2 and S2 == 57 * s - 9202 + 2 * F and SM == 3076 - 12 * s
            and capq >= s - 2 and capt >= 4 * F and 2 * sum(n.values()) >= 16)
pop = {3: 1, 4: 240, 5: 78}
okm = moments_ok(pop, 212)
rangeF = []
for F in range(0, 1001):                     # sum sigma fixes n4 + 2 n5 = 396; scan n5 (exhaustive over {3,4,5}-populations)
    if any(moments_ok({3: T - (396 - 2 * n5) - n5, 4: 396 - 2 * n5, 5: n5}, F)
           for n5 in range(0, 199) if T - (396 - 2 * n5) - n5 >= 0):
        rangeF.append(F)
lo_hi = (min(rangeF), max(rangeF)) if rangeF else None
print('(e) S009 moments at s = 193: population %s with F = 212 satisfies the aggregate identities: %s; '
      'F-range for {3,4,5}-populations (exhaustive, 0 <= F <= 1000): %s' % (pop, okm, lo_hi))
ok &= okm and lo_hi == (212, 272)
# parity split: S has 97 vertices of the endpoint parity A (both ends) and 96 of parity B; exterior class B (160
# vertices) receives 97*9 - 192 = 681 S-incidences and all 16 endpoint incidences, class A (159) receives 96*9 - 192 = 672;
# three-S squares: the sole T-corner has the parity of the middle vertex: 95 (A) and 96 (B).
popA = {3: 0, 4: 123, 5: 36}; popB = {3: 1, 4: 117, 5: 42}
splitok = (sum(popA.values()) == 159 and sum(k * v for k, v in popA.items()) == 672 and
           sum(popB.values()) == 160 and sum(k * v for k, v in popB.items()) == 681 and
           all(popA[k] + popB[k] == pop[k] for k in pop) and
           sum((k - 1) * v for k, v in popA.items()) >= 95 and sum((k - 1) * v for k, v in popB.items()) >= 96 + 0)
print('(e) parity split: class A (159) %s, class B (160) %s, pooled %s: %s' % (popA, popB, pop, splitok))
ok &= splitok
if len(sys.argv) > 1:
    nlad = 0; worst = 0; lens = Counter()
    # Q5 snakes viewed in Q7 (n = 7): letters 5, 6 give long clean ladders; letters 0-4 test the dense case
    for mk in masks[:300]:
        S = mask_to_set(mk, 32); o = path_order(S, 5); Ss = set(S); L = len(o)
        w = [None] + [(o[k - 1] ^ o[k]).bit_length() - 1 for k in range(1, L)]     # w[k] = letter of edge s_{k-1} s_k
        for e in range(7):
            for i in range(L):
                for j in range(i, L):
                    inc = set(w[k] for k in range(max(i, 1), min(j + 1, L - 1) + 1) if w[k] is not None)
                    if i >= 1: inc.add(w[i])
                    if j + 1 <= L - 1: inc.add(w[j + 1])
                    if e in inc: break
                    T = [o[k] ^ (1 << e) for k in range(i, j + 1)]
                    if any(sum(1 for u in nbrs(t, 7) if u in Ss) != 1 for t in T): continue
                    r = gamma_rows(S + T, 7); nlad += 1; lens[len(T)] += 1
                    worst = max(worst, max(r.values()))
    print('(f) clean ladders on 300 Q5 snakes placed in Q7: %d (rungs: %s); max row of D + A_Gamma: %d (claim <= 5)' % (nlad, dict(sorted(lens.items())), worst))
    ok &= worst <= 5 and nlad > 0
print('ALL CHECKS PASS' if ok else 'FAILURE'); assert ok
