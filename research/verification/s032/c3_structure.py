"""S032 Task 2: structure of the Q6 c = 3 residual (S032 report, Proposition 2.1).  Q5 only; small exhaustive check.
Setting as in S031 Propositions 2.5-2.6 (q6_c3_residual.py): K = 3-cube on coordinates 1-3, X = {110,101,011}|00,
O^odd = K^odd, picks x|10, x|01, odd vertices of F and G have own-half degree exactly 2, one pick per half.
Records, for each pick pattern, the F-side families and the pair 'partner rule':
  family I : F = (x_s - pick - end) + 11-vertex inner path joining the two non-singleton crossings;
  family II: F = 7 + 7, the inner path contains the singleton crossing s;
  pairs    : both halves are family II with the SAME partner of s, hence glue to a cycle + a path.
usage: python3 c3_structure.py"""
from itertools import combinations, product
from collections import Counter
from s032lib import *

m = 5; N = 32
X = [3, 5, 6]; Kod = [1, 2, 4, 7]
NX = set(X) | set(Kod)
for x in X: NX |= set(nbrs(x, m))
picks = {x: (x | 8, x | 16) for x in X}
W = sorted(v for v in range(N) if v not in NX)
Wodd = [v for v in W if par(v)]; Wev = [v for v in W if not par(v)]
nb = {v: set(nbrs(v, m)) for v in range(N)}

def fsides(ch):
    Fp = [picks[x][c] for x, c in zip(X, ch)]
    for Fo in combinations(Wodd, 3):
        for Fe in combinations(Wev, 5):
            Fes = set(Fe)
            if any(len(nb[p] & Fes) != 1 for p in Fp): continue
            if any(len(nb[v] & Fes) != 2 for v in Fo): continue
            F = X + Fp + list(Fo) + list(Fe)
            k = is_lf(F, m)
            if k is not None and k <= 2: yield F, set(Fo), Fes

def family(F, s):
    comps, adj = components(F, m)
    inner = [c for c in comps if sum(1 for v in c if v in X) == 2][0]
    return ('II' if s in inner else 'I'), tuple(sorted(len(c) for c in comps)), frozenset(v for v in inner if v in X)

fam = Counter(); pairs = Counter(); ok = True
for ch in product([0, 1], repeat=3):
    if len(set(ch)) == 1: continue
    s = [x for x, c in zip(X, ch) if ch.count(c) == 1][0]
    Gch = tuple(1 - c for c in ch)
    Fl = list(fsides(ch)); Gl = list(fsides(Gch))
    for F, _, _ in Fl: fam[family(F, s)[:2]] += 1
    for F, Fo, Fe in Fl:
        for G, Go, Ge in Gl:
            if Fo & Go or Fe & Ge: continue
            if len(set(Wev) - Fe - Ge) != 3: continue
            fF = family(F, s); fG = family(G, s)
            nc, md, acyc, _ = glue(F, G, m)
            pairs[(fF[0], fG[0], 'same inner pair' if fF[2] == fG[2] else 'different', 'path' if nc == 1 and acyc else 'cycle+path')] += 1
print('F-sides over the 6 mixed patterns, by (family, component sizes):', dict(fam))
print('pairs (F family, G family, inner pairs, glue):', dict(pairs))
ok &= set(fam) == {('I', (3, 11)), ('II', (7, 7))}
ok &= set(pairs) == {('II', 'II', 'same inner pair', 'cycle+path')} and sum(pairs.values()) == 24
print('ALL CHECKS PASS' if ok else 'FAILURE'); assert ok
