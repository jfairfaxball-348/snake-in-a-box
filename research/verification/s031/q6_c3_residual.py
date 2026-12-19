"""S031: the Q6 c = 3 case after the hand lemmas (Proposition 2.6 of the S031 report).  Q5 only; small exhaustive check.

Configuration (S029 Lemma 4.4, S030 cube_labs; WLOG by the even translations of K): K = 3-cube on coordinates 1,2,3
(bits 0..2) with bits 3,4 = 0; X = three even corners of K; O^odd = K^odd (4 vertices); |O^even| = 3; picks x+e4, x+e5.
Hand lemma (proved in the report): every odd vertex of F (resp. G) has own-half degree exactly 2, every crossing has
exactly one F-pick and one G-pick, hence |F'^odd| = |G'^odd| = 6 and |F'^even| = |G'^even| = 5.
This script enumerates all labellings of the 19 W-vertices (W = Q5 \\ (N[X] u K^odd)) by F/G/O compatible with the
degree-exactness of the hand lemma, then applies the linear-forest and gluing tests, and prints the residual counts:
  F-side alone: labellings passing degree exactness; those inducing an LF with <= 2 components; pick patterns.
  pairs: labellings of both halves passing degree exactness; LF with k <= 2 on both sides; the glued P.
usage: python3 q6_c3_residual.py"""
from itertools import combinations, product
from collections import Counter
from s031lib import *
from s030lib import glue

m = 5; N = 32
X = [3, 5, 6]; Kod = [1, 2, 4, 7]
NX = set(X) | set(Kod)
for x in X: NX |= set(nbrs(x, m))
picks = {x: (x | 8, x | 16) for x in X}
W = sorted(v for v in range(N) if v not in NX)
Wodd = [v for v in W if par(v) == 1]; Wev = [v for v in W if par(v) == 0]
nb = {v: set(nbrs(v, m)) for v in range(N)}
assert len(W) == 19 and len(Wodd) == 6 and len(Wev) == 13
assert set(NX) == set(X) | set(Kod) | {p for x in X for p in picks[x]}

print('F-side alone (one half; the G-side problem is identical by the F<->G symmetry)')
fside = Counter(); fpat = Counter()
for ch in product([0, 1], repeat=3):
    Fp = [picks[x][c] for x, c in zip(X, ch)]
    for Fo in combinations(Wodd, 3):
        for Fe in combinations(Wev, 5):
            Fes = set(Fe)
            if any(len(nb[p] & Fes) != 1 for p in Fp): continue
            if any(len(nb[v] & Fes) != 2 for v in Fo): continue
            fside['degree-exact'] += 1
            k = is_lf(X + Fp + list(Fo) + list(Fe), m)
            if k is not None and k <= 2:
                fside['LF, k<=2'] += 1; fpat['uniform' if len(set(ch)) == 1 else 'mixed'] += 1
print('  ', dict(fside), ' pick-direction patterns among LF ones:', dict(fpat))
assert fpat['uniform'] == 0

print('pairs (both halves, O^even = the 3 unlabelled even W-vertices)')
st = Counter(); gl = Counter()
for ch in product([0, 1], repeat=3):
    Fp = [picks[x][c] for x, c in zip(X, ch)]; Gp = [picks[x][1 - c] for x, c in zip(X, ch)]
    for Fo in combinations(Wodd, 3):
        Go = [v for v in Wodd if v not in Fo]
        for Fe in combinations(Wev, 5):
            Fes = set(Fe)
            if any(len(nb[p] & Fes) != 1 for p in Fp): continue
            if any(len(nb[v] & Fes) != 2 for v in Fo): continue
            rest = [v for v in Wev if v not in Fes]
            for Ge in combinations(rest, 5):
                Ges = set(Ge)
                if any(len(nb[p] & Ges) != 1 for p in Gp): continue
                if any(len(nb[v] & Ges) != 2 for v in Go): continue
                st['degree-exact'] += 1
                F = X + Fp + list(Fo) + list(Fe); G = X + Gp + Go + list(Ge)
                kf = is_lf(F, m); kg = is_lf(G, m)
                if kf is None or kg is None or kf > 2 or kg > 2: continue
                st['both LF, k<=2'] += 1
                nc, md, acyc, adj = glue(F, G, m)
                gl['P: %d components, max degree %d, %s' % (nc, md, 'acyclic' if acyc else 'contains a cycle')] += 1
                if nc == 1 and md <= 2 and acyc: st['P a path (survivor)'] += 1
print('  ', dict(st))
print('   glued P:', dict(gl))
assert st['P a path (survivor)'] == 0
print('done')
