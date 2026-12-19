"""S030 Theorem 4.2, cases c = 3 and c = 4 (snake and coil), classification-free saturation case trees in Q5.
Hypotheses are S029 Lemmas 4.4-4.5 (proved by hand), with the sizes from S030 Theorem 3.1 (Lambda5(2)=14, Lambda5(3)=15):
  snake c=3: |F|=|G|=14, k=(2,2); 3 even crossings = 3 corners of K^even (K a 3-subcube), O^odd = K^odd,
             each crossing's P-neighbours are its two non-K neighbours (one F, one G); |O^even| = 3.
  c=4, pattern (4,0): crossings = K^even, O^odd = K^odd, picks in non-K directions; |O^even| = 4.
  c=4, pattern (2,2): even crossings x1,x2 at distance 2 (common neighbours in O), odd crossings x3,x4 likewise;
             each crossing has 2 picks (one F, one G) and its other 3 neighbours in O; O fully determined.
  c=4, pattern (3,1): 3 even crossings in K^even, O^odd = K^odd, picks in non-K directions; one odd crossing x4
             with 3 or 4 neighbours in O^even (|O^even| = 4), 2 or 1 P-neighbours.
  Sizes: snake c=4 (|F|,|G|) = (14,14) with k=(3,2) for (4,0),(2,2); (15,13) for (3,1); coil c=4 (14,14), k=(2,2)."""
import sys
from itertools import permutations, product, combinations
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
K = [v for v in range(N) if not (v >> 3)]                 # 3-subcube on coordinates 1,2,3
Kev = [v for v in K if par(v) == 0]; Kodd = [v for v in K if par(v) == 1]
def canon(lab, swap):
    keys = []
    items = sorted(lab.items())
    for a in AUT:
        for sw in ((False, True) if swap else (False,)):
            tr = {'F': 'G', 'G': 'F'} if sw else {}
            keys.append(tuple(sorted((a[v], tr.get(l, l)) for v, l in items)))
    return min(keys)
def run(name, labs, caps, kappa, sizes, comps, mode, swap, verbose):
    seen = set(); reps = []
    for lab in labs:
        if lab is None: continue
        key = canon(lab, swap)
        if key in seen: continue
        seen.add(key); reps.append(lab)
    tot = 0; surv = 0; maxd = 0
    for lab in reps:
        leaves = tree(m, lab, caps, kappa, sizes, comps, mode)
        tot += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
        maxd = max(maxd, max(len(p) for p, r in leaves))
        if verbose:
            print('  config: ' + ' '.join('%s=%s' % (bits(v, m), l) for v, l in sorted(lab.items()) if l != 'O')
                  + ' | O: ' + ' '.join(bits(v, m) for v, l in sorted(lab.items()) if l == 'O'))
            for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
    print('%s: %d configurations; leaves %d; max branch depth %d; survivors %d' % (name, len(reps), tot, maxd, surv))
    sys.stdout.flush()
def cube_labs(ncross, oddx=None):
    """crossings = first ncross of K^even orbit (WLOG), picks in directions 4,5; O^odd = K^odd"""
    out = []
    for X in combinations(Kev, ncross):
        for fl in product((0, 1), repeat=ncross):
            lab = {v: 'O' for v in Kodd}
            for z, f in zip(X, fl):
                lab[z] = 'X'; lab[z ^ 8] = 'F' if f == 0 else 'G'; lab[z ^ 16] = 'G' if f == 0 else 'F'
            out.append(lab)
    return out
def c31_labs():
    out = []
    for base in cube_labs(3):
        for x4 in range(N):
            if par(x4) != 1 or x4 in base: continue
            if any(base.get(u) == 'X' for u in nbrs(x4, m)): continue
            for npick in (1, 2):                       # x4 interior (2 picks) or a P-end (1 pick)
                free = [u for u in nbrs(x4, m)]
                for picks in combinations(free, npick):
                    for labs_p in product('FG', repeat=npick):
                        if npick == 2 and labs_p[0] == labs_p[1]: continue
                        lab = dict(base); ok = True
                        if lab.get(x4) is not None: continue
                        lab[x4] = 'X'
                        for u, l in zip(picks, labs_p):
                            if lab.get(u, l) != l: ok = False
                            lab[u] = l
                        for u in free:
                            if u not in picks:
                                if lab.get(u, 'O') != 'O': ok = False
                                lab[u] = 'O'
                        if ok: out.append(lab)
    return out
def c22_families():
    """pattern (2,2): WLOG x1 = 00000, x2 = 11000 (S5 is transitive on weight-2 vertices), common neighbours
    10000, 01000 in O; x1's third O-neighbour r1 = 00100 (S3 on coordinates 3,4,5); x2's third O-neighbour r2 in
    {11100, 11010} (the two orbits left).  Returns a list of (labellings, symmetry group of the family)."""
    fams = []
    x1, x2, r1 = vtx('00000'), vtx('11000'), vtx('00100')
    common = [vtx('10000'), vtx('01000')]
    for r2 in (vtx('11100'), vtx('11010')):
        Oodd = set(common) | {r1, r2}
        p1 = [u for u in nbrs(x1, m) if u not in Oodd]; p2 = [u for u in nbrs(x2, m) if u not in Oodd]
        H = [a for a in AUT if {a[x1], a[x2]} == {x1, x2} and {a[v] for v in Oodd} == Oodd]
        labs = []
        for x3 in range(N):
            if par(x3) != 1 or x3 in Oodd or x3 in p1 or x3 in p2: continue
            for x4 in range(x3 + 1, N):
                if par(x4) != 1 or x4 in Oodd or x4 in p1 or x4 in p2: continue
                if bin(x3 ^ x4).count('1') != 2: continue
                cm = [u for u in nbrs(x3, m) if u in nbrs(x4, m)]
                for r3 in [u for u in nbrs(x3, m) if u not in cm]:
                    for r4 in [u for u in nbrs(x4, m) if u not in cm]:
                        Oev = set(cm) | {r3, r4}
                        if len(Oev) != 4 or x1 in Oev or x2 in Oev: continue
                        p3 = [u for u in nbrs(x3, m) if u not in Oev]; p4 = [u for u in nbrs(x4, m) if u not in Oev]
                        for fl in product((0, 1), repeat=4):
                            lab = {v: 'O' for v in Oodd | Oev}; ok = True
                            for z, pp, f in ((x1, p1, fl[0]), (x2, p2, fl[1]), (x3, p3, fl[2]), (x4, p4, fl[3])):
                                if lab.get(z, 'X') != 'X': ok = False
                                lab[z] = 'X'
                                for u, l in zip(pp, ('F', 'G') if f == 0 else ('G', 'F')):
                                    if lab.get(u, l) != l: ok = False
                                    lab[u] = l
                            if ok: labs.append(lab)
        fams.append((labs, H))
    return fams
def run_family(name, fams, caps, kappa, sizes, comps, mode, swap, verbose):
    tot = 0; surv = 0; maxd = 0; nconf = 0
    for labs, H in fams:
        seen = set(); reps = []
        for lab in labs:
            keys = []
            for a in H:
                for sw in ((False, True) if swap else (False,)):
                    tr = {'F': 'G', 'G': 'F'} if sw else {}
                    keys.append(tuple(sorted((a[v], tr.get(l, l)) for v, l in lab.items())))
            key = min(keys)
            if key in seen: continue
            seen.add(key); reps.append(lab)
        for lab in reps:
            leaves = tree(m, lab, caps, kappa, sizes, comps, mode)
            tot += len(leaves); surv += sum(1 for p, r in leaves if r in ('SURVIVES', 'OPEN'))
            maxd = max(maxd, max(len(p) for p, r in leaves))
            if verbose:
                print('  config: ' + ' '.join('%s=%s' % (bits(v, m), l) for v, l in sorted(lab.items()) if l != 'O')
                      + ' | O: ' + ' '.join(bits(v, m) for v, l in sorted(lab.items()) if l == 'O'))
                for p, r in leaves: print('      %s -> %s' % (', '.join(p) if p else '(no branching)', r))
        nconf += len(reps)
    print('%s: %d configurations; leaves %d; max branch depth %d; survivors %d' % (name, nconf, tot, maxd, surv))
    sys.stdout.flush()
if __name__ == '__main__':
    v = '-v' in sys.argv
    run('snake c=3 (3-cube, k=(2,2), 14+14)', cube_labs(3), (3, 4), 1, (14, 14), (2, 2), 'snake', True, v)
    run('snake c=4 (4,0) (k=(3,2), 14+14)', cube_labs(4), (4, 4), 1, (14, 14), (3, 2), 'snake', False, v)
    run('coil  c=4 (4,0) (k=(2,2), 14+14)', cube_labs(4), (4, 4), 0, (14, 14), (2, 2), 'coil', True, v)
    run('snake c=4 (3,1) (k=(3,2), 15+13)', c31_labs(), (4, 4), 1, (15, 13), (3, 2), 'snake', False, v)
    F22 = c22_families()
    run_family('snake c=4 (2,2) (k=(3,2), 14+14)', F22, (4, 4), 1, (14, 14), (3, 2), 'snake', False, v)
    run_family('coil  c=4 (2,2) (k=(2,2), 14+14)', F22, (4, 4), 0, (14, 14), (2, 2), 'coil', True, v)
