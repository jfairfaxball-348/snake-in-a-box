"""S029 red-team for the Q6 rung (computer-assisted, Q5 level).  usage: python3 q6_crosscheck.py LISTDIR
 (1) control: completions() run on ALL induced linear forests of Q4 reproduces the brute-force counts of Q5 snakes and
     coils (14 vertices) split by number of crossings in coordinate 5, and finds no 15-vertex snake / 16-vertex coil;
 (2) soundness control of the certificate engine (s029lib.deduce/refute_tree): on every real 14-vertex snake and
     14-coil of Q5, split along coordinate 5, the engine run with the true crossings, picks and capacities must keep a
     surviving leaf (it never refutes a true configuration);
 (3) Q6 cases: generic completions() over all (orbit rep H, X subset of ends) -- no hand lemmas used;
 (4) Q6 cases: independent direct test -- for each orbit rep H and EVERY induced LF Hb of the complementary (V,k)
     with |H & Hb| = c, test in Q6 whether H x{0} u Hb x{1} induces a path / cycle."""
import sys, time
from itertools import combinations
from collections import Counter
from s029lib import *
LD = sys.argv[1]
t0 = time.time()
# ---------------- brute force Q5 by DFS (independent of the projection machinery)
def brute(total, mode, n=5):
    N = 1 << n; cnt = Counter(); objs = []
    def dfs(path, inp):
        v = path[-1]
        if len(path) == total:
            if mode == 'snake' and path[0] < path[-1]:
                cnt[sum(1 for a, b in zip(path, path[1:]) if a ^ b == 16)] += 1; objs.append(list(path))
            if mode == 'coil' and path[0] in nbrs(v, n) and path[0] == min(path) and path[1] < path[-1]:
                cyc = path + [path[0]]; cnt[sum(1 for a, b in zip(cyc, cyc[1:]) if a ^ b == 16)] += 1; objs.append(list(path))
            return
        for u in nbrs(v, n):
            if inp[u]: continue
            if any(inp[w] and w != v and not (mode == 'coil' and w == path[0] and len(path) == total - 1) for w in nbrs(u, n)): continue
            inp[u] = 1; path.append(u); dfs(path, inp); path.pop(); inp[u] = 0
    for s in range(N):
        inp = [0] * N; inp[s] = 1; dfs([s], inp)
    return cnt, objs
B = {}
for total, mode in ((14, 'snake'), (15, 'snake'), (14, 'coil'), (16, 'coil')):
    B[(total, mode)] = brute(total, mode)
    print('(1) brute force Q5 %s %d vertices, by crossings in coordinate 5:' % (mode, total), dict(sorted(B[(total, mode)][0].items())), flush=True)
LF4 = [S for S in (mask_to_set(m, 4) for m in range(1 << 16)) if lf_struct(S, 4) is not None]
print('    Q4 induced linear forests:', len(LF4))
for total, mode in ((14, 'snake'), (15, 'snake'), (14, 'coil'), (16, 'coil')):
    cnt = Counter()
    for H in LF4:
        m = total - len(H)
        if m < 0: continue
        ends = end_vertices(H, 4) if H else []
        for c in range(1, 7):
            if mode == 'coil' and c % 2: continue
            for X in combinations(ends, c):
                if m < c: continue
                cnt[c] += len(completions(H, X, m, 4, mode))
    ok = dict((k, v) for k, v in cnt.items() if v) == dict(B[(total, mode)][0])
    print('    completions() %s %d: %s  match=%s' % (mode, total, dict(sorted((k, v) for k, v in cnt.items() if v)), ok), flush=True)
# ---------------- (2) engine soundness on real Q5 objects
for total, mode in ((14, 'snake'), (14, 'coil')):
    bad = 0; tested = 0
    for path in B[(total, mode)][1]:
        S = set(path); H = set(v & 15 for v in S if v < 16); Hb = set(v & 15 for v in S if v >= 16)
        X = sorted(H & Hb)
        if not X: continue
        pick = []
        for x in X:
            pick.append(tuple(u for u in nbrs(x, 4) if u in Hb and u not in H))
        P = H | Hb; caps = {t: 8 - sum(1 for v in P if par(v) == t) for t in (0, 1)}
        tree = refute_tree(H, X, pick, len(Hb), caps, 4, mode, maxdepth=40)
        tested += 1
        if not any(v == 'SURVIVES' for _, v in tree): bad += 1
    print('(2) engine soundness on real Q5 %ss (%d vertices): configurations %d, wrongly refuted %d' % (mode, total, tested, bad), flush=True)
# ---------------- (3),(4) Q6 cases
def load(V, k): return [int(l) for l in open('%s/lf5_V%d_k%d.txt' % (LD, V, k))]
reps = {(V, k): orbit_reps(load(V, k), 5) for V, k in ((14, 1), (14, 2), (15, 3))}
cases = [('snake', 2, (14, 1), (14, 2)), ('snake', 3, (14, 2), (14, 2)), ('snake', 4, (14, 2), (14, 3)),
         ('snake', 4, (15, 3), (13, 2)), ('coil', 2, (14, 1), (14, 1)), ('coil', 4, (14, 2), (14, 2))]
for mode, c, hk, bk in cases:
    tot = 0; nx = 0
    for hm in reps[hk]:
        H = mask_to_set(hm, 5)
        for X in combinations(end_vertices(H, 5), c):
            nx += 1; tot += len(completions(H, X, bk[0], 5, mode))
    hits = 0; pairs = 0
    for hm in reps[hk]:
        for bm in load(*bk):
            if bin(hm & bm).count('1') != c: continue
            pairs += 1
            S = [v for v in range(32) if hm >> v & 1] + [v | 32 for v in range(32) if bm >> v & 1]
            if is_snake_or_coil(S, 6, mode): hits += 1
    print('(3,4) Q6 %s c=%d H%s Hb%s: completions over %d (H,X) = %d ; direct Q6 test over %d pairs = %d' %
          (mode, c, hk, bk, nx, tot, pairs, hits), flush=True)
print('elapsed %.1fs' % (time.time() - t0))
