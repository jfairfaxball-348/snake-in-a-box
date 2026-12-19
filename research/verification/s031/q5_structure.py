"""S031 Task 1 checks (Q5/Q4 only; small exhaustive checks of stated lemmas).

(a) Orbit structure of the extremal Q5 objects (S029 lf_count lists, independent of this script's logic):
    (14,1): 15,360 snakes, 4 orbits under Aut(Q5); (14,2): 63,360 sets, 24 orbits; (15,3): 1,920 sets, 1 orbit.
(b) Letter-once lemma (computer-assisted): every 14-vertex Q5 snake has letter counts (1,2,3,3,4); the letter used
    once sits at the middle edge (positions 7|8), so the halves along it have 7 + 7 vertices.
(c) Single-use-letter classification (Proposition 1.2 of the S031 report; hand proof, checked here): with x = 0000,
    O = {o, o', w}, o = 1000, o' = 0100, w in {y, e5, e6, e1}, the number of ordered (F, G) pairs of 7-vertex induced
    paths of Q4 with F & G = {x}, x an endpoint of both, F | G = Q4 \\ O is 0 / 8 / 8 / 4.
(d) The c = 2 letter: 3,072 snakes have a letter used exactly twice; 4 classes up to Aut(Q4) x reversal, with
    segment sizes as printed.
usage: python3 q5_structure.py LISTDIR"""
import sys
from itertools import product
from collections import Counter
from s031lib import *

L = sys.argv[1].rstrip('/') + '/'
m = 5; N = 32; AUT = autos(5)

print('(a) orbits of extremal Q5 objects')
for (V, k) in [(14, 1), (14, 2), (15, 3)]:
    masks = load_masks(L + 'lf5_V%d_k%d.txt' % (V, k))
    reps = orbit_reps(masks, AUT)
    print('  (V,k)=(%d,%d): %d sets, %d orbits, orbit sizes %s' % (V, k, len(masks), len(reps), sorted(Counter(s for _, s in reps).items())))
    for r, s in reps:
        S = mask_to_set(r, N); comps, adj = components(S, m)
        lc = sorted(sum(1 for v in S if (v ^ (1 << b)) in S and v < (v ^ (1 << b))) for b in range(m))
        prof = [0] * 6
        for u in range(N):
            if u not in S: prof[sum(1 for w in nbrs(u, m) if w in S)] += 1
        if (V, k) != (14, 2):
            print('    rep %d: component sizes %s, letter counts %s, exterior S-degree profile (deg 0..5) %s'
                  % (r, sorted(len(c) for c in comps), lc, prof))

print('(b) letter-once lemma on all 15,360 14-vertex snakes')
masks = load_masks(L + 'lf5_V14_k1.txt')
lcs = Counter(); midpos = Counter()
for mk in masks:
    S = mask_to_set(mk, N); order = path_order(S, m); lc = letter_counts(order, m)
    lcs[tuple(sorted(lc))] += 1
    once = [b for b in range(m) if lc[b] == 1]
    for b in once:
        i = [j for j in range(13) if order[j] ^ order[j + 1] == 1 << b][0]
        midpos[i] += 1
print('  sorted letter counts:', dict(lcs))
print('  position of the single-use edge (0-based edge index, 6 = middle edge 7|8):', dict(midpos))
assert set(lcs) == {(1, 2, 3, 3, 4)} and set(midpos) == {6}

print('(c) single-use-letter classification: ordered (F,G) solutions in Q4')
m4 = 4; N4 = 16
x = vtx('0000'); o = vtx('1000'); op = vtx('0100')
names = {vtx('1100'): 'y', vtx('1010'): 'e1', vtx('0110'): 'e2', vtx('1001'): 'e3', vtx('0101'): 'e4', vtx('0011'): 'e5',
         vtx('1111'): 'e6', vtx('0010'): 'a', vtx('0001'): 'b', vtx('1110'): 'p1', vtx('1101'): 'p2', vtx('1011'): 'p3',
         vtx('0111'): 'p4', x: 'x', o: 'o', op: "o'"}
expect = {'y': 0, 'e5': 8, 'e6': 8, 'e1': 4}
for wname in ['y', 'e5', 'e6', 'e1']:
    w = [v for v, nm in names.items() if nm == wname][0]
    rest = [v for v in range(N4) if v not in (x, o, op, w)]
    sols = []
    for labs in product('FG', repeat=len(rest)):
        F = [x] + [v for v, l in zip(rest, labs) if l == 'F']; G = [x] + [v for v, l in zip(rest, labs) if l == 'G']
        if len(F) != 7 or len(G) != 7: continue
        pf = path_order(F, m4); pg = path_order(G, m4)
        if pf is None or pg is None: continue
        if x not in (pf[0], pf[-1]) or x not in (pg[0], pg[-1]): continue
        if pf[0] != x: pf = pf[::-1]
        if pg[0] != x: pg = pg[::-1]
        sols.append((pf, pg))
    print('  w=%s: %d ordered (F,G) solutions' % (wname, len(sols)))
    for pf, pg in sols:
        print('     F:', ' '.join(names[v] for v in pf), '   G:', ' '.join(names[v] for v in pg))
    assert len(sols) == expect[wname]

print('(d) snakes with a letter used exactly twice (the c = 2 letter)')
AUT4 = autos(4); seen = set(); cls = []; n2 = 0; types = Counter()
for mk in masks:
    S = mask_to_set(mk, N); order = path_order(S, m); lc = letter_counts(order, m)
    for b in range(m):
        if lc[b] != 2: continue
        n2 += 1
        # relabel so that b is the top coordinate (index 4)
        perm = [i for i in range(m) if i != b] + [b]
        rel = lambda v: sum(((v >> perm[i]) & 1) << i for i in range(m))
        od = [rel(v) for v in order]
        idx = [i for i in range(13) if (od[i] ^ od[i + 1]) == 16]
        segs = [od[:idx[0] + 1], od[idx[0] + 1:idx[1] + 1], od[idx[1] + 1:]]
        types['same' if par(od[idx[0]] & 15) == par(od[idx[1]] & 15) else 'opposite'] += 1
        best = None
        for a in AUT4:
            for rev in (False, True):
                s0, s1, s2 = segs if not rev else (segs[2][::-1], segs[1][::-1], segs[0][::-1])
                key = (tuple(a[v & 15] for v in s0), tuple(a[v & 15] for v in s1), tuple(a[v & 15] for v in s2))
                if best is None or key < best: best = key
        if best in seen: continue
        seen.add(best); cls.append((len(best[0]), len(best[1]), len(best[2]), tuple(lc)))
print('  (snake, letter used twice) pairs: %d; crossing types %s; classes up to Aut(Q4) x reversal: %d' % (n2, dict(types), len(cls)))
for c in cls: print('    segment sizes (%d,%d,%d)' % c[:3])
print('done')
