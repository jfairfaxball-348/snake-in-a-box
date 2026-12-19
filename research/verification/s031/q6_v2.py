"""S031: the S030 Theorem 4.2 configuration families (S030 q6_c2.py, q6_c34.py, unchanged generators) rerun with
saturation engine v2 (R1-R5: S030 rules plus the typed balance identity).  Prints the same summary lines; -v prints trees."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's030'))
import satengine2 as E
import q6_c2, q6_c34
from s030lib import bits, nbrs
m = 5
V = '-v' in sys.argv
def run_c2(mode):
    reps = q6_c2.configs(mode); tot = 0; surv = 0; maxd = 0; roots = 0
    for cfg in reps:
        x, y, fx, gx, fy, gy = cfg
        lab = {x: 'X', y: 'X', fx: 'F', gx: 'G', fy: 'F', gy: 'G'}
        for z in (x, y):
            for u in nbrs(z, m):
                if u not in lab: lab[u] = 'O'
        comps = (2, 1) if mode == 'snake' else (1, 1)
        leaves = E.tree(m, lab, (3, 3), 1 if mode == 'snake' else 0, (14, 14), comps, mode)
        tot += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
        maxd = max(maxd, max(len(p) for p, r in leaves)); roots += (len(leaves) == 1 and not leaves[0][0])
        if V:
            print('  y=%s fx=%s gx=%s fy=%s gy=%s' % tuple(bits(v, m) for v in (y, fx, gx, fy, gy)))
            for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
    print('%s c=2: %d configurations; leaves %d (configurations dead at root: %d); max depth %d; survivors %d'
          % (mode, len(reps), tot, roots, maxd, surv)); sys.stdout.flush()
def run_list(name, reps, caps, kappa, sizes, comps, mode):
    tot = 0; surv = 0; maxd = 0; roots = 0
    for lab in reps:
        leaves = E.tree(m, lab, caps, kappa, sizes, comps, mode)
        tot += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
        maxd = max(maxd, max(len(p) for p, r in leaves)); roots += (len(leaves) == 1 and not leaves[0][0])
        if V:
            print('  config: ' + ' '.join('%s=%s' % (bits(v, m), l) for v, l in sorted(lab.items()) if l != 'O')
                  + ' | O: ' + ' '.join(bits(v, m) for v, l in sorted(lab.items()) if l == 'O'))
            for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
    print('%s: %d configurations; leaves %d (configurations dead at root: %d); max depth %d; survivors %d'
          % (name, len(reps), tot, roots, maxd, surv)); sys.stdout.flush()
def reps_of(labs, swap):
    seen = set(); out = []
    for lab in labs:
        if lab is None: continue
        key = q6_c34.canon(lab, swap)
        if key in seen: continue
        seen.add(key); out.append(lab)
    return out
def reps_family(fams, swap):
    out = []
    for labs, H in fams:
        seen = set()
        for lab in labs:
            keys = []
            for a in H:
                for sw in ((False, True) if swap else (False,)):
                    tr = {'F': 'G', 'G': 'F'} if sw else {}
                    keys.append(tuple(sorted((a[v], tr.get(l, l)) for v, l in lab.items())))
            key = min(keys)
            if key in seen: continue
            seen.add(key); out.append(lab)
    return out
if __name__ == '__main__':
    which = [a for a in sys.argv[1:] if not a.startswith('-')] or ['c2', 'c3', 'c40', 'c31', 'c22']
    if 'c2' in which: run_c2('snake'); run_c2('coil')
    if 'c3' in which: run_list('snake c=3 (3-cube, k=(2,2), 14+14)', reps_of(q6_c34.cube_labs(3), True), (3, 4), 1, (14, 14), (2, 2), 'snake')
    if 'c40' in which:
        run_list('snake c=4 (4,0) (k=(3,2), 14+14)', reps_of(q6_c34.cube_labs(4), False), (4, 4), 1, (14, 14), (3, 2), 'snake')
        run_list('coil  c=4 (4,0) (k=(2,2), 14+14)', reps_of(q6_c34.cube_labs(4), True), (4, 4), 0, (14, 14), (2, 2), 'coil')
    if 'c31' in which: run_list('snake c=4 (3,1) (k=(3,2), 15+13)', reps_of(q6_c34.c31_labs(), False), (4, 4), 1, (15, 13), (3, 2), 'snake')
    if 'c22' in which:
        F22 = q6_c34.c22_families()
        run_list('snake c=4 (2,2) (k=(3,2), 14+14)', reps_family(F22, False), (4, 4), 1, (14, 14), (3, 2), 'snake')
        run_list('coil  c=4 (2,2) (k=(2,2), 14+14)', reps_family(F22, True), (4, 4), 0, (14, 14), (2, 2), 'coil')
    print('balance-rule kills: %d' % E.STATS['balance_kills'])
