"""S031 Lemma W (Q6, c = 2) and the W-tests for the c = 3, c = 4 families.  Q5 only; small exhaustive checks.

Lemma W (proved by hand in the S031 report, section 2; checked here independently by brute force).
  Let x, y be the two crossings of a c = 2 configuration (x, y of opposite types, d(x,y) in {3,5}; S029
  Lemma 4.3 / S030 Theorem 3.1).  W := Q5 \\ (N[x] u N[y]) has 20 vertices.  There is no partition W = F_W u G_W into two
  induced linear forests of 10 vertices each with k(F_W) + k(G_W) <= 3.
  (In every snake/coil c = 2 configuration W lies inside P and the two sides are induced linear forests with
  (k_F, k_G) in {(2,1), (1,2), (1,1)}; so Lemma W closes c = 2.)
Structure facts used by the hand proof are asserted:
  d = 5: W = weight-2 u weight-3 vertices, cubic bipartite, = incidence graph of edges vs triangles of K5.
  d = 3: (x = 0, y = 11100) W = three 6-cycles C10, C01, C11 (middle layer of the {1,2,3}-cube, times u in {10,01,11})
         plus hubs h = (000|11), z = (111|11); C11 vertices have W-degree 5, all others 3.
W-tests for other families (negative results, recorded as barriers): pure W-splits exist for
  c = 4 pattern (2,2), c = 3 (3-cube), c = 4 pattern (4,0); so Lemma W alone does not close them.
usage: python3 lemma_w.py"""
from itertools import combinations
from collections import Counter
from s031lib import *

m = 5; N = 32

def W_of(Xs, extraO=()):
    NX = set(Xs) | set(extraO)
    for v in Xs: NX |= set(nbrs(v, m))
    return sorted(v for v in range(N) if v not in NX)

def wdeg(W):
    Ws = set(W); return {v: sum(1 for u in nbrs(v, m) if u in Ws) for v in W}

print('Lemma W: c = 2 geometries')
for yb in ('11111', '11100'):
    x = 0; y = vtx(yb); d = yb.count('1')
    W = W_of([x, y]); dg = wdeg(W)
    assert len(W) == 20
    if d == 5:
        assert sorted(popc(v) for v in W) == [2] * 10 + [3] * 10 and set(dg.values()) == {3}
        # incidence of 2-sets (edges of K5) and 3-sets (triangles of K5) by inclusion
        for u in W:
            for v in W:
                if popc(u) == 2 and popc(v) == 3:
                    assert ((v in nbrs(u, m)) == (u & v == u))
        print('  d=5: W = weight 2 u weight 3, cubic, = edge/triangle incidence graph of K5: verified')
    else:
        # coordinates 1,2,3 = bits 0,1,2 ; 4,5 = bits 3,4
        M = [v for v in range(8) if popc(v) in (1, 2)]
        C = {u: [w | (u << 3) for w in M] for u in (1, 2, 3)}
        h = 3 << 3; z = 7 | (3 << 3)
        assert sorted(W) == sorted(C[1] + C[2] + C[3] + [h, z])
        for u in (1, 2):
            assert all(dg[v] == 3 for v in C[u])
        assert all(dg[v] == 5 for v in C[3]) and dg[h] == 3 and dg[z] == 3
        assert set(u for u in nbrs(h, m) if u in W) == set(w | (3 << 3) for w in M if popc(w) == 1)
        assert set(u for u in nbrs(z, m) if u in W) == set(w | (3 << 3) for w in M if popc(w) == 2)
        print('  d=3: W = C10 u C01 u C11 (6-cycles) + hubs h, z; C11 degree 5, others 3; hub attachments: verified')
    cnt = Counter()
    for A in combinations(W[1:], 9):
        Fw = [W[0]] + list(A); Gw = [v for v in W if v not in Fw]
        kf = is_lf(Fw, m); kg = is_lf(Gw, m)
        if kf is None or kg is None: continue
        cnt[tuple(sorted((kf, kg)))] += 1
    print('  d=%d: unordered partitions of W into two induced 10-vertex LFs, by sorted (k,k\'): %s' % (d, dict(sorted(cnt.items()))))
    bad = [kk for kk in cnt if sum(kk) <= 3]
    print('  d=%d: partitions with k_F + k_G <= 3: %d  -> Lemma W %s' % (d, len(bad), 'HOLDS' if not bad else 'FAILS'))
    assert not bad

print('W-tests for the other Q6 families (negative results)')
K = [v for v in range(N) if not (v >> 3)]
Kev = [v for v in K if par(v) == 0]; Kod = [v for v in K if par(v) == 1]
def cube_test(Xs, nOev, size, kmax, label):
    W = W_of(Xs, Kod); evW = [v for v in W if par(v) == 0]
    cnt = Counter()
    for Oe in combinations(evW, nOev):
        rest = [v for v in W if v not in Oe]
        for A in combinations(rest, size):
            Gw = [v for v in rest if v not in A]
            kf = is_lf(list(A), m); kg = is_lf(Gw, m)
            if kf is None or kg is None: continue
            if kf <= kmax[0] and kg <= kmax[1]: cnt[(kf, kg)] += 1
    print('  %s: |W|=%d; (O^even choice, ordered split) with k_F<=%d, k_G<=%d: %s' % (label, len(W), kmax[0], kmax[1], dict(cnt)))
cube_test(Kev[1:], 3, 8, (2, 2), 'c=3 snake (3-cube)')
cube_test(Kev, 4, 6, (3, 2), 'c=4 (4,0) snake')
cube_test(Kev, 4, 6, (2, 2), 'c=4 (4,0) coil')
# (2,2): x1, x2 even at distance 2; x3, x4 odd at distance 2; X independent; up to Aut(Q5)
AUT = autos(5); seen = set(); reps = []
ev = [v for v in range(N) if par(v) == 0]; od = [v for v in range(N) if par(v) == 1]
for a, b in combinations(ev, 2):
    if popc(a ^ b) != 2: continue
    for c, d in combinations(od, 2):
        if popc(c ^ d) != 2: continue
        Xs = (a, b, c, d)
        if any(popc(p ^ q) == 1 for p, q in combinations(Xs, 2)): continue
        key = min(tuple(sorted(g[v] for v in Xs)) for g in AUT)
        if key in seen: continue
        seen.add(key); reps.append(key)
print('  c=4 (2,2): %d crossing placements up to Aut(Q5)' % len(reps))
for Xs in reps:
    W = W_of(Xs); Ws = set(W)
    eW = sum(1 for v in W for u in nbrs(v, m) if u in Ws) // 2
    c32 = 0; c22 = 0; mink = 99
    for A in combinations(W, 6):
        Gw = [v for v in W if v not in A]
        kf = is_lf(list(A), m); kg = is_lf(Gw, m)
        if kf is None or kg is None: continue
        mink = min(mink, kf + kg)
        if kf <= 3 and kg <= 2: c32 += 1
        if kf <= 2 and kg <= 2: c22 += 1
    print('    X=%s |W|=%d e(W)=%d: splits 6/6 with k_F<=3,k_G<=2: %d; with both <=2: %d; min k_F+k_G=%d'
          % ([bits(v, 5) for v in Xs], len(W), eW, c32, c22, mink))
print('done')
