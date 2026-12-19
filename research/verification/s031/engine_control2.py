"""S031 soundness/completeness control of saturation engine v2 (rules R1-R5) in Q5 (halves in Q4).
As S030 engine_control.py, but objects are grouped by (X, O, sizes, components), since rule R5 needs sizes and
component counts.  Sound: no real object refuted.  Complete: SURVIVES leaves = real objects, group by group.
Q5 objects are the S029 lf_count lists (independent of the engine).  usage: python3 engine_control2.py LISTDIR"""
import os, sys
from collections import defaultdict
from s031lib import par, is_lf
import satengine2 as E
m = 4
LISTS = sys.argv[1]
def control(V, kwant):
    with open(os.path.join(LISTS, 'lf5_V%d_k%d.txt' % (V, kwant))) as f:
        objs = [frozenset(v for v in range(32) if int(line) >> v & 1) for line in f if line.strip()]
    groups = defaultdict(list)
    for T in objs:
        F = frozenset(v for v in T if not v >> 4); G = frozenset(v & 15 for v in T if v >> 4)
        X = F & G
        if not X: continue
        O = frozenset(range(16)) - (F | G)
        groups[(X, O, (len(F), len(G)), (is_lf(F, m), is_lf(G, m)))].append((F, G))
    real = sum(len(g) for g in groups.values()); surv = 0; wrong = 0
    for (X, O, sizes, comps), lst in groups.items():
        lab = {v: 'X' for v in X}; lab.update({v: 'O' for v in O})
        caps = (sum(1 for v in O if par(v) == 0), sum(1 for v in O if par(v) == 1))
        leaves = E.tree(m, lab, caps, kwant, sizes, comps, mode='snake' if kwant == 1 else 'lf', allow_isolated=(kwant > 1))
        s = sum(1 for p, r in leaves if r == 'SURVIVES')
        surv += s
        if s != len(lst): wrong += 1
    print('  V=%d k=%d: real objects with c_5>=1: %d in %d (X,O,sizes,comps) groups; v2 SURVIVES leaves: %d; groups with mismatch: %d'
          % (V, kwant, real, len(groups), surv, wrong)); sys.stdout.flush()
print('Saturation engine v2 (R1-R5) control in Q5 (projection along coordinate 5):')
for V, k in ((14, 1), (13, 1), (14, 2), (15, 3)): control(V, k)
print('balance-rule kills during control: %d' % E.STATS['balance_kills'])
