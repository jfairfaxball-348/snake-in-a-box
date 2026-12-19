"""S033 Theorem 5 (layered joining, Taylor-type constructions): combinatorial checks and calibration arithmetic.

 (a) Reflected Gray code g(i) = i ^ (i >> 1) on Q_m, positions 0..2^m-1.  Taylor's scheme (arXiv 2609.27483, sec. 4):
     even positions carry I-paths, odd positions O-paths; position pairs (2x, 2x+1) share a root, pairs (2x-1, 2x)
     (x = 1..2^(m-1)-1) share a tip.  Checked for m <= 14:
       - Q_m-adjacent layers always have opposite position parity (so an I-path meets only O-paths);
       - root rule r_(x mod 2): no two root pairs with the same root have Q_m-adjacent layers;
       - the tip conflict graph (x ~ y iff a layer of pair x is Q_m-adjacent to a layer of pair y) equals Taylor's
         formula x ~ y iff x != y and |x - y| <= lambda(x + y) (lambda = largest power of 2 dividing);
       - its clique number is 3 (m >= 3, computed for m <= 12), yet it is NOT 4-colourable for m = 8 (complete
         backtracking over all colourings, DSATUR branching order, no symmetry breaking), hence for every m >= 8
         (the graphs are nested: the formula does not depend on m); explicit proper 5-colourings are found and
         verified edge by edge for m <= 10 (Taylor's Lemma 2 gives every m).  So five tips are necessary and
         sufficient for this tip-pairing scheme once m >= 8, while m <= 7 needs only 4.
 (b) Calibration of densities against merge losses: a family of 2^(n-4) disjoint induced 8-cycles covering half of
     Q_n merged into one coil with total loss l * 2^(n-4) has density 1/2 - l/16.  Taylor's 928503/2621440 and
     Snevily's conjectured 3/8, and the record coil/snake values, are converted to l (exact rationals).
 (c) Upper bounds and lower bounds tabulated for n = 9..20 (vertices of snakes/coils as stated; exact rationals).
usage: python3 layering.py"""
from fractions import Fraction
from math import comb, isqrt, sqrt, floor

def gray(i): return i ^ (i >> 1)
def adj(a, b): return bin(a ^ b).count('1') == 1
def lam(x): return x & -x

def check_scheme(m):
    P = 1 << m; L = [gray(i) for i in range(P)]
    ok = True
    for i in range(P):
        for j in range(i + 1, P):
            if adj(L[i], L[j]) and (i - j) % 2 == 0: ok = False
    # root pairs (2x, 2x+1), x = 0..P/2-1, root index x mod 2
    R = P // 2
    for x in range(R):
        for y in range(x + 1, R):
            if (x - y) % 2: continue
            if any(adj(L[a], L[b]) for a in (2 * x, 2 * x + 1) for b in (2 * y, 2 * y + 1)): ok = False
    # tip pairs (2x-1, 2x), x = 1..P/2-1
    X = list(range(1, P // 2)); E = set()
    for x in X:
        for y in X:
            if x < y and any(adj(L[a], L[b]) for a in (2 * x - 1, 2 * x) for b in (2 * y - 1, 2 * y)):
                E.add((x, y))
    formula = set((x, y) for x in X for y in X if x < y and abs(x - y) <= lam(x + y))
    ok &= E == formula
    return ok, X, E

def clique_number(X, E, cap=7):
    nb = {x: set() for x in X}
    for a, b in E: nb[a].add(b); nb[b].add(a)
    best = 0
    def grow(cl, cand):
        nonlocal best
        best = max(best, len(cl))
        if best >= cap: return
        for v in sorted(cand):
            if len(cl) + len([u for u in cand if u >= v]) <= best: return
            grow(cl + [v], {u for u in cand if u > v and u in nb[v]})
    grow([], set(X))
    return best

def colouring(X, E, k):
    """complete backtracking search for a proper k-colouring (DSATUR branching order); returns dict or None"""
    nb = {x: set() for x in X}
    for a, b in E: nb[a].add(b); nb[b].add(a)
    col = {}
    def pick():
        best = bk = None
        for x in X:
            if x in col: continue
            key = (len({col[u] for u in nb[x] if u in col}), len(nb[x]), -x)
            if bk is None or key > bk: bk, best = key, x
        return best
    def rec():
        if len(col) == len(X): return True
        v = pick(); used = {col[u] for u in nb[v] if u in col}
        for c in range(k):
            if c in used: continue
            col[v] = c
            if rec(): return True
            del col[v]
        return False
    if rec():
        assert all(col[a] != col[b] for a, b in E)
        return dict(col)
    return None

def main():
    allok = True
    print('(a) Taylor layering scheme on Q_m:')
    import sys
    sys.setrecursionlimit(100000)
    for m in range(2, 15):
        ok, X, E = check_scheme(m)
        w = clique_number(X, E) if m <= 12 else None
        c4 = colouring(X, E, 4) if m <= 8 else None
        c5 = colouring(X, E, 5) if m <= 10 else None
        print('   m=%2d: parity/root/tip-formula checks %s; tip pairs %d, conflict edges %d, clique number %s, 4-colourable %s, 5-colouring verified %s'
              % (m, ok, len(X), len(E), w, (c4 is not None) if m <= 8 else 'not tested', (c5 is not None) if m <= 10 else 'not tested'))
        allok &= ok and (w is None or m < 3 or w == 3)
        if m <= 7: allok &= c4 is not None
        if m == 8: allok &= c4 is None
        if m <= 10: allok &= c5 is not None
    print('(b) merge-loss calibration: density = 1/2 - l/16, l = loss per 8-cycle of the exact-half 8-cycle family')
    taylor = Fraction(928503, 2621440)
    for name, dens in (('Snevily conjecture 3/8', Fraction(3, 8)), ('Taylor 928503/2621440', taylor),
                       ('Taylor rounded 17/48', Fraction(17, 48)), ('Abbott-Katchalski 77/256', Fraction(77, 256))):
        l = 16 * (Fraction(1, 2) - dens)
        print('   %-26s density %s = %.6f  ->  l = %s = %.6f' % (name, dens, float(dens), l, float(l)))
    print('   exact/record values (vertices v; l = 16(2^(n-1) - v)/2^n... per 8-cycle: l = (2^(n-1) - v)/2^(n-4)):')
    recs = [('coil', 5, 14), ('coil', 6, 26), ('coil', 7, 48), ('coil', 8, 96), ('coil', 9, 192),
            ('snake', 5, 14), ('snake', 6, 27), ('snake', 7, 51), ('snake', 8, 99), ('snake', 9, 192),
            ('coil', 20, 371586), ('snake', 20, 371712)]
    for kind, n, v in recs:
        l = Fraction((1 << (n - 1)) - v, 1 << (n - 4))
        print('     %-5s n=%2d  %7d vertices  density %.5f  l = %s (%.4f)' % (kind, n, v, v / 2 ** n, l, float(l)))
    allok &= 16 * (Fraction(1, 2) - Fraction(3, 8)) == 2 and 16 * (Fraction(1, 2) - Fraction(17, 48)) == Fraction(7, 3)
    print('(c) upper-bound factors relative to N = 2^(n-1) (bound = factor * N, vertices, as stated for snakes/coils):')
    print('    n       N   Lukito 1-1/(4n-9)  Zemor(rational)  BHS L_n   best possible from isolated augmentation, 1-2/(n+1)')
    for n in range(9, 21):
        N = 2 ** (n - 1); M = (3 * n) // 4
        luk = Fraction(4 * n - 10, 4 * n - 9)
        zem = 6 * n / (6 * n + sqrt(n) / (6 * sqrt(6)) - 7)   # Zemor's rational form as quoted by BHS; > 1 until n ~ 10585
        Ln = Fraction(8 * n * (n - 1) * (5 * n - 14), 40 * n ** 3 - 131 * n ** 2 + 4 * n + 136 - (5 * n - 14) * M)
        ham = 1 - Fraction(2 ** n, n + 1) / N    # best conceivable bound from isolated additions with d >= 3
        print('   %2d  %6d             %.5f            %.5f          %.5f   %.5f' % (n, N, float(luk), zem, float(Ln), float(ham)))
    print('ALL CHECKS PASS' if allok else 'FAILURE')

if __name__ == '__main__':
    main()
