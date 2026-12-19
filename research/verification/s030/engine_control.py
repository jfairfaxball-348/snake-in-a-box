"""S030 soundness/completeness control of the saturation engine in Q5 (halves in Q4).
For every induced path / cycle / linear forest T of Q5 of the listed sizes and the projection along coordinate 5,
the engine is started from the true crossings X and the true outside set O (all other vertices unlabelled).
Sound: no real T is ever refuted.  Complete: the number of SURVIVES leaves equals the number of real T with that
(X, O).  Q5 objects are enumerated directly (independent of the engine)."""
from collections import defaultdict, Counter
from s030lib import *
from satengine import tree
n = 5; m = 4
import os, sys
LISTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s030lists'
def all_lfs(V, k):
    """induced LFs of Q5 with (V,k), listed by the S029 direct-DFS program lf_count (independent of the engine)"""
    with open(os.path.join(LISTS, 'lf5_V%d_k%d.txt' % (V, k))) as f:
        return [frozenset(v for v in range(32) if int(line) >> v & 1) for line in f if line.strip()]
def control(V, kwant, mode):
    objs = all_lfs(V, kwant)
    groups = defaultdict(list)
    for T in objs:
        F = frozenset(v for v in T if not v >> 4); G = frozenset(v & 15 for v in T if v >> 4)
        X = F & G
        if not X: continue
        O = frozenset(range(16)) - (F | G)
        groups[(X, O)].append((F, G))
    real = sum(len(g) for g in groups.values()); surv = 0; wrong = 0
    for (X, O), lst in groups.items():
        lab = {v: 'X' for v in X}; lab.update({v: 'O' for v in O})
        caps = (sum(1 for v in O if par(v) == 0), sum(1 for v in O if par(v) == 1))
        leaves = tree(m, lab, caps, kwant, mode='snake' if kwant == 1 else 'lf', allow_isolated=(kwant > 1))
        s = sum(1 for p, r in leaves if r == 'SURVIVES')
        surv += s
        if s != len(lst): wrong += 1
    print('  V=%d k=%d: real objects with c_5>=1: %d in %d (X,O) groups; engine SURVIVES leaves: %d; groups with mismatch: %d'
          % (V, kwant, real, len(groups), surv, wrong))
print('Saturation engine control in Q5 (projection along coordinate 5):')
control(14, 1, 'snake')
control(13, 1, 'snake')
control(14, 2, 'lf')
control(15, 3, 'lf')
