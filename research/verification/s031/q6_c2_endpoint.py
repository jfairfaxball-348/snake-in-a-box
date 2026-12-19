"""S031 Lemma 4.3 residual: Q6 snake c = 2 after the W-parity lemma (exactly one F-pick is an end of P).
For each S030 c=2 snake configuration (q6_c2.configs), run engine v2 with f_x (resp. f_y) seeded as a P-endpoint."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's030'))
import satengine2 as E
import q6_c2
from s030lib import bits, nbrs
m = 5; V = '-v' in sys.argv
tot = 0; surv = 0; rows = []
for cfg in q6_c2.configs('snake'):
    x, y, fx, gx, fy, gy = cfg
    for end in (fx, fy):
        lab = {x: 'X', y: 'X', fx: 'F', gx: 'G', fy: 'F', gy: 'G'}
        for z in (x, y):
            for u in nbrs(z, m):
                if u not in lab: lab[u] = 'O'
        E.ENDS = {end}
        leaves = E.tree(m, lab, (3, 3), 1, (14, 14), (2, 1), 'snake')
        tot += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
        rows.append((bin(y).count('1'), cfg, end, leaves))
for d in (3, 5):
    sel = [r for r in rows if r[0] == d]
    print('d(x,y)=%d: %d (configuration, endpoint) runs, %d leaves' % (d, len(sel), sum(len(r[3]) for r in sel)))
print('total leaves %d, survivors %d' % (tot, surv))
if V:
    for d, cfg, end, leaves in rows:
        x, y, fx, gx, fy, gy = cfg
        print('  y=%s fx=%s gx=%s fy=%s gy=%s  endpoint=%s : %d leaves' % tuple([bits(v, m) for v in (y, fx, gx, fy, gy, end)] + [len(leaves)]))
        for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
