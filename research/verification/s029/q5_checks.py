"""S029 independent brute-force checks of the stated lemmas in dimensions <= 5 (and the bounded local geometry
lemma in n <= 6).  Re-confirmation only: none of these replaces the hand proofs of the report."""
from itertools import combinations
from collections import Counter
from s029lib import *
def snakes(n, total=None):
    """all induced paths (as vertex lists, each undirected path once) of Q_n; if total given, only that many vertices"""
    N = 1 << n; out = []
    def dfs(path, inp):
        if total is None or len(path) == total:
            if len(path) >= 2 and path[0] < path[-1]: out.append(list(path))
            if total is not None: return
        v = path[-1]
        for u in nbrs(v, n):
            if inp[u] or any(inp[w] and w != v for w in nbrs(u, n)): continue
            inp[u] = 1; path.append(u); dfs(path, inp); path.pop(); inp[u] = 0
    for s in range(N):
        inp = [0] * N; inp[s] = 1; dfs([s], inp)
    return out
def longest(n, mode):
    N = 1 << n; best = 0
    def dfs(path, inp):
        nonlocal best
        v = path[-1]
        if mode == 'snake': best = max(best, len(path) - 1)
        elif len(path) >= 4 and path[0] in nbrs(v, n): best = max(best, len(path))
        for u in nbrs(v, n):
            if inp[u]: continue
            if any(inp[w] and w != v and not (mode == 'coil' and w == path[0]) for w in nbrs(u, n)): continue
            inp[u] = 1; path.append(u); dfs(path, inp); path.pop(); inp[u] = 0
    inp = [0] * N; inp[0] = 1; dfs([0], inp)          # vertex-transitivity: start at 0
    return best
print('A. re-confirmation of known values (edge convention):')
for n in (3, 4, 5):
    print('   n=%d  s(n)=%d  c(n)=%d' % (n, longest(n, 'snake'), longest(n, 'coil')))
print('B. Huang signed matrices: A_n^2 = n I and A_n symmetric with entries supported on Q_n edges')
def huang(n):
    A = [[0]]
    for k in range(1, n + 1):
        m = len(A); I = [[int(i == j) for j in range(m)] for i in range(m)]
        A = [A[i] + I[i] for i in range(m)] + [I[i] + [-a for a in A[i]] for i in range(m)]
    return A
for n in (3, 4, 5, 6):
    A = huang(n); N = 1 << n
    sq = all(sum(A[i][k] * A[k][j] for k in range(N)) == (n if i == j else 0) for i in range(N) for j in range(N))
    supp = all((A[i][j] != 0) == (bin(i ^ j).count('1') == 1) for i in range(N) for j in range(N))
    print('   n=%d: A^2=nI %s, support = cube edges %s' % (n, sq, supp))
print('C. crossing-cost lemma, projection theorem and Lemma 2.3 on every snake of Q4 and Q5 (all lengths >= 2 edges):')
for n in (4, 5):
    tot = 0; bad = 0
    for path in snakes(n):
        L = len(path) - 1
        for b in range(n):
            word = [(path[i] ^ path[i + 1]).bit_length() - 1 for i in range(L)]
            if b not in word: continue
            proj = [v & ~(1 << b) for v in path]
            P = [proj[0]]
            D = []
            for i in range(L):
                if word[i] == b: D.append(len(P) - 1)
                else: P.append(proj[i + 1])
            tot += 1
            Pset = set(P); pos = {v: i for i, v in enumerate(P)}
            if len(Pset) != len(P): bad += 1; continue                       # simple path
            for i, v in enumerate(P):
                for u in nbrs(v, n):
                    u &= ~(1 << b)
                    if u == v or u not in Pset: continue
                    j = pos[u]
                    if abs(i - j) == 1: continue
                    # chord: must avoid D and separate an odd number of D positions
                    if i in D or j in D: bad += 1
                    lo, hi = min(i, j), max(i, j)
                    if sum(1 for d in D if lo < d < hi) % 2 == 0: bad += 1
    print('   n=%d: (snake, direction) pairs %d, violations %d' % (n, tot, bad))
print('D. Lemma 2.5 (bounded local geometry), n = 4, 5, 6:')
for n in (4, 5, 6):
    N = 1 << n
    a = max(len(set(nbrs(u, n)) & set(nbrs(v, n))) for u in range(N) for v in range(u + 1, N) if par(u) == par(v))
    odd = [v for v in range(N) if par(v) == 1]; res = Counter()
    for U in combinations(odd, 4):
        Us = set(U); k = sum(1 for w in range(N) if par(w) == 0 and len(Us & set(nbrs(w, n))) >= 3)
        x = U[0]; span = 0
        for u in U: span |= u ^ x
        cube = bin(span).count('1') == 3 and len(U) == 4
        res[(cube, k)] += 1
    print('   n=%d: max common neighbours of same-parity pair = %d; (U is odd class of a 3-cube, #even vertices with >=3 nbrs in U) -> count: %s' % (n, a, dict(sorted(res.items()))))
print('E. word facts on all 14-vertex snakes of Q5 (and 8-vertex snakes of Q4):')
for n, tot in ((4, 8), (5, 14)):
    sn = snakes(n, tot); bad = 0; sm = s = {4: 4, 5: 7}[n]   # s(n-1)
    cnts = Counter()
    for p in sn:
        w = [(p[i] ^ p[i + 1]).bit_length() - 1 for i in range(len(p) - 1)]
        cnts[tuple(sorted(Counter(w).values()))] += 1
        for i in range(len(w)):
            for j in range(i + 2, len(w) + 1):
                f = w[i:j]
                if sum(1 for v in Counter(f).values() if v % 2) < 2: bad += 1
                if len(f) >= sm + 1 and len(set(f)) < n: bad += 1
    print('   n=%d: %d snakes with %d vertices, violations %d, sorted letter counts: %s' % (n, len(sn), tot, bad, dict(cnts)))
print('F. Q5 rung, case c=2 (Theorem 3.1, section 3.3): explicit table')
n = 4
def V(s): i, j, k, l = map(int, s.replace('|', '')); return i | j << 1 | k << 2 | l << 3
name = {V('00|00'): 'x', V('11|00'): 'y', V('10|00'): 'o', V('01|00'): "o'", V('00|10'): 'a1', V('00|01'): 'a2', V('11|10'): 'b1',
        V('11|01'): 'b2', V('10|10'): 'e1', V('10|01'): 'e2', V('01|10'): 'e3', V('01|01'): 'e4', V('00|11'): 'e5', V('11|11'): 'e6',
        V('10|11'): 'f1', V('01|11'): 'f2'}
inv = {v: k for k, v in name.items()}
x, y, o, o2 = inv['x'], inv['y'], inv['o'], inv["o'"]; E = [inv['e%d' % i] for i in range(1, 7)]
# all induced 7-vertex paths x..y in Q4 avoiding o,o' (no WLOG): verify the a2-normalisation and the table
allG = [p for p in snakes(4, 7) if {p[0], p[-1]} == {x, y} and o not in p and o2 not in p]
allG = [p if p[0] == x else p[::-1] for p in allG]
print('   induced 7-vertex x-y paths avoiding o,o\': %d (%d through a2, %d through a1)' % (len(allG),
      sum(1 for p in allG if p[1] == inv['a2']), sum(1 for p in allG if p[1] == inv['a1'])))
survivors = 0
for G in sorted(allG, key=lambda p: [name[v] for v in p]):
    if G[1] != inv['a2']: continue
    Gp = G[1:-1]; row = []
    for oa in E:
        if oa in G: continue
        lhs = sum(1 for m in (G[2], G[4]) if m in (inv['e5'], inv['e6']))
        rhs = sum(1 for v in Gp if oa in nbrs(v, n)) + (1 if oa in E[:4] else 0)
        F = set(range(16)) - {o, o2, oa} - set(Gp)
        if lhs != rhs: row.append('%s:identity %d!=%d' % (name[oa], lhs, rhs)); continue
        d = {v: sum(1 for u in nbrs(v, n) if u in F) for v in F}
        w = [name[v] for v in F if d[v] >= 3]
        if not w: survivors += 1
        row.append('%s:deg3 in F at %s' % (name[oa], w))
    print('   %s | %s' % ('-'.join(name[v] for v in G), '; '.join(row)))
print('   configurations surviving: %d' % survivors)
