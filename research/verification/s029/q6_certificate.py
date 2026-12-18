"""S029 Q6 rung, computer-assisted Q5-level certificate (Lemma 4.6 of the report).
For each case of the hand reduction (Theorem 4.1, sections 4.2-4.4) the extremal half H runs over the Aut(Q5)-orbit
representatives of the extremal linear forests (Lemma 4.2, computer-assisted).  The hand-proved structural lemmas
(4.3 c=2, 4.4 c=3, 4.5 c=4) filter crossing sets X and Hb-neighbours ('picks'); every surviving configuration is
then refuted by the sound deduction rules D0-D3 of s029lib.deduce plus explicit binary branching on single vertices.
Writes the complete case tree to logs/q6_certificate.txt.  usage: python3 q6_certificate.py LISTDIR"""
import sys
from itertools import combinations, product
from collections import Counter
from s029lib import *
n = 5; LD = sys.argv[1]
def load(V, k): return [int(l) for l in open('%s/lf5_V%d_k%d.txt' % (LD, V, k))]
REPS = {(14, 1): orbit_reps(load(14, 1), n), (14, 2): orbit_reps(load(14, 2), n), (15, 3): orbit_reps(load(15, 3), n)}
def cube_for(Xt, H, tau):
    """Lemma 2.5(b): 3-subcubes K with Xt inside K^tau and K^(1-tau) disjoint from H"""
    out = []
    for dirs in combinations(range(n), 3):
        mask = sum(1 << d for d in dirs)
        if all(((x ^ Xt[0]) & ~mask) == 0 for x in Xt):
            K = [Xt[0] ^ s for s in range(32) if s & ~mask == 0]
            U = [v for v in K if par(v) != tau]
            if not any(u in H for u in U): out.append((dirs, mask, U))
    return out
def configurations(case):
    mode, c, (VH, kH), m, patterns = case
    for hi, hm in enumerate(REPS[(VH, kH)]):
        H = mask_to_set(hm, n); ends = end_vertices(H, n)
        for X in combinations(ends, c):
            if any(u in X for x in X for u in nbrs(x, n)): continue        # adjacent crossings: impossible
            P = [par(x) for x in X]
            if (P.count(0), P.count(1)) not in patterns: continue          # Lemmas 4.3-4.5 (type patterns)
            hdeg = {x: sum(1 for u in nbrs(x, n) if u in H) for x in X}
            if c == 3: caps = {P[0]: 3, 1 - P[0]: 4}                        # Lemma 4.4: crossings are majority type
            else: caps = {0: 16 - (28 - c) // 2, 1: 16 - (28 - c) // 2}
            opts = [[(u,) for u in nbrs(x, n) if u not in H] + ([()] if hdeg[x] == 1 else []) for x in X]
            for pick in product(*opts):
                pk = dict(zip(X, pick)); Ok0 = set(); note = []; ok = True
                for tau in (0, 1):
                    Xt = [x for x in X if par(x) == tau]
                    # P-end crossing (no Hb-neighbour): needs all of O^(1-tau) (= n-1 = 4 O-neighbours) -> caps>=4,
                    # and no second crossing of its type (they would share >= 3 neighbours, Lemma 2.5(a))
                    for x in Xt:
                        if pk[x] == () and (caps[1 - tau] < 4 or len(Xt) > 1): ok = False
                    # two crossings of one type share exactly two neighbours, both in O (Lemma 2.5(a), capacity 4)
                    if len(Xt) == 2:
                        x, y = Xt; com = set(nbrs(x, n)) & set(nbrs(y, n))
                        if len(com) != 2 or com & H or com & set(pk[x] + pk[y]): ok = False
                    # three or more: Lemma 2.5(b) cube structure, K^(1-tau) = O^(1-tau), path directions outside K
                    if len(Xt) >= 3:
                        cs = []
                        for dirs, mask, U in cube_for(Xt, H, tau):
                            if all(pk[x] != () and not ((pk[x][0] ^ x) & mask) and
                                   all(not ((u ^ x) & mask) for u in nbrs(x, n) if u in H) for x in Xt):
                                cs.append((dirs, U))
                        if not cs: ok = False
                        else:
                            # all valid cubes give the same constraints if unique; branch over them otherwise
                            if len(cs) > 1: note.append('cubes=%d' % len(cs))
                            Ok0 |= set(cs[0][1]); note.append('cube%s' % (tuple(d + 1 for d in cs[0][0]),))
                            if len(cs) > 1:   # conservative: yield each cube separately
                                for dirs, U in cs[1:]:
                                    yield (hi, H, X, pick, caps, set(U), 'alt-cube%s' % (tuple(d + 1 for d in dirs),))
                if ok: yield (hi, H, X, pick, caps, Ok0, ' '.join(note))
CASES = [  # mode, c, extremal half (V,k), |Hb|, allowed (#even,#odd) crossing patterns
    ('snake', 2, (14, 1), 14, {(1, 1)}),
    ('snake', 3, (14, 2), 14, {(3, 0), (0, 3)}),
    ('snake', 4, (14, 2), 14, {(4, 0), (2, 2), (0, 4)}),
    ('snake', 4, (15, 3), 13, {(3, 1), (1, 3)}),
    ('coil', 2, (14, 1), 14, {(1, 1)}),
    ('coil', 4, (14, 2), 14, {(4, 0), (2, 2), (0, 4)}),
]
out = open('logs/q6_certificate.txt', 'w')
out.write('S029 Q6 certificate: vertices of Q5 written as bit strings, coordinate 1 first.\n')
print('orbit representatives: path14=%d, 2-comp14=%d, 3-comp15=%d' % tuple(len(REPS[k]) for k in ((14, 1), (14, 2), (15, 3))))
allok = True
for case in CASES:
    mode, c, hk, m, pats = case
    nconf = 0; leaves = 0; maxd = 0; verdicts = Counter(); surv = 0
    out.write('\n=== %s, c=%d, H = extremal half %s, |Hb| = %d ===\n' % (mode, c, hk, m))
    for hi, H, X, pick, caps, Ok0, note in configurations(case):
        nconf += 1
        tree = refute_tree(H, X, pick, m, caps, n, mode, Ok0=Ok0)
        leaves += len(tree); maxd = max(maxd, max(len(p) for p, _ in tree))
        out.write('[%s c=%d #%d] H=class %d X=%s picks=%s %s\n' % (mode, c, nconf, hi, [bits(x, n) for x in X],
                  [bits(t[0], n) if t else '-' for t in pick], note))
        for p, v in tree:
            verdicts[v.split(' at ')[0].split(':')[0].split(' %')[0][:40]] += 1
            if v in ('SURVIVES', 'OPEN'): surv += 1
            out.write('    %s => %s\n' % (' ; '.join(p) if p else '(no branching)', v))
    allok &= (surv == 0)
    print('%-5s c=%d H%s |Hb|=%d: configurations %d, leaves %d, max branch depth %d, surviving/open leaves %d' %
          (mode, c, hk, m, nconf, leaves, maxd, surv))
print('ALL Q6 CASES REFUTED' if allok else 'SOME CASE NOT REFUTED')
