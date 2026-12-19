"""S030 Theorem 4.2, case c = 2 (snake and coil), classification-free: saturation case trees in Q5.
Hypotheses (S029 Lemma 4.3 with S030 Theorem 3.1): halves in Q5 of sizes 14+14; snake: G = middle segment (a path
from x to y), F = two end segments; coil: both halves paths from x to y.  x, y opposite types; each crossing has one
F- and one G-neighbour ('picks') and its other three neighbours fill O^(opposite type); |O^0| = |O^1| = 3."""
import sys
from itertools import permutations
from s030lib import *
from satengine import tree
m = 5; N = 32
def autos():
    out = []
    for p in permutations(range(m)):
        img = [sum(((v >> i) & 1) << p[i] for i in range(m)) for v in range(N)]
        for t in range(N): out.append([w ^ t for w in img])
    return out
AUT = autos()
def configs(mode):
    x = 0; seen = set(); reps = []
    for y in range(N):
        if par(y) != 1 or bin(y).count('1') == 1: continue
        for fx in nbrs(x, m):
            for gx in nbrs(x, m):
                if gx == fx: continue
                for fy in nbrs(y, m):
                    for gy in nbrs(y, m):
                        if gy == fy: continue
                        cfg = (x, y, fx, gx, fy, gy)
                        alts = [cfg, (y, x, fy, gy, fx, gx)]
                        if mode == 'coil': alts += [(x, y, gx, fx, gy, fy), (y, x, gy, fy, gx, fx)]
                        key = min(tuple(a[v] for v in c) for a in AUT for c in alts)
                        if key in seen: continue
                        seen.add(key); reps.append(cfg)
    return reps
def run(mode):
    reps = configs(mode); total = 0; surv = 0; maxd = 0; report = []
    for cfg in reps:
        x, y, fx, gx, fy, gy = cfg
        lab = {x: 'X', y: 'X', fx: 'F', gx: 'G', fy: 'F', gy: 'G'}
        for z in (x, y):
            for u in nbrs(z, m):
                if u not in lab: lab[u] = 'O'
        sizes = (14, 14); comps = (2, 1) if mode == 'snake' else (1, 1)
        leaves = tree(m, lab, (3, 3), 1 if mode == 'snake' else 0, sizes, comps, mode)
        total += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
        maxd = max(maxd, max(len(p) for p, r in leaves))
        report.append((cfg, leaves))
    print('%s c=2: %d configurations (orbits of (y, picks) under Aut(Q5) stabilising {x,y}); leaves %d; max branch depth %d; survivors %d'
          % (mode, len(reps), total, maxd, surv))
    return report
if __name__ == '__main__':
    for mode in ('snake', 'coil'):
        rep = run(mode)
        if '-v' in sys.argv:
            for cfg, leaves in rep:
                x, y, fx, gx, fy, gy = cfg
                print('  y=%s fx=%s gx=%s fy=%s gy=%s : %d leaves' % tuple([bits(v, m) for v in (y, fx, gx, fy, gy)] + [len(leaves)]))
                for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
