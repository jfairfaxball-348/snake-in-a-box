"""S032 Task 3(a): Q7 rigidity layer -- crossing patterns with free O-count 0 (S032 report, Proposition 3.1).
Setting: S a 52-vertex snake of Q7, coordinate b with c crossings (2 <= c <= 7).  In Q6: |P| = 52 - c, |O| = 12 + c; an interior crossing has exactly 4 O-neighbours, an end crossing 5, all of the
opposite type.
free = |O| - |N_O(X)|.  Part 1 (counting, exact): type splits and the overlaps they force when free = 0.
Part 2 (bounded orbit count in Q6, < 1 minute): for c = 4 the free-0 crossing sets are 2 even + 2 odd crossings with
pairwise disjoint neighbourhoods (same-type distance >= 4); count them up to Aut(Q6) and record |W| = 64 - |N[X]|.
A same-type pair at distance 2 has two common neighbours v, v'; if both lay in P they would be picks of both crossings,
in different halves (a crossing has one pick per half), and the lift would contain the 6-cycle x v x' x'|b v'|b x|b.
So at least one lies in O and the pair costs overlap >= 1.
usage: python3 q7_free0.py"""
from itertools import combinations, permutations
from s032lib import *

print('Part 1: free-0 type splits (tau0 = type of the first vertex of P)')
print('  interior crossings have 4 O-neighbours; a crossing at an end of P has 5 (F- or G-degree 0)')
table = {}
for c in range(2, 8):
    Pn = 52 - c; hi = (Pn + 1) // 2; lo = Pn // 2
    Oa, Ob = 32 - hi, 32 - lo            # |O^tau0|, |O^(1-tau0)|
    last_t = 0 if Pn % 2 == 1 else 1     # type of the last vertex of P, relative to tau0 (0 = tau0)
    sols = []
    for first_end in (0, 1):
        for last_end in (0, 1):
            ends = first_end + last_end
            e0 = first_end + (last_end if last_t == 0 else 0)   # end crossings of type tau0
            e1 = ends - e0                                         # end crossings of type 1 - tau0
            for i0 in range(c - ends + 1):                         # interior crossings of type tau0
                i1 = c - ends - i0
                cov_b = 4 * i0 + 5 * e0          # O-incidences into O^(1-tau0) (from type-tau0 crossings)
                cov_a = 4 * i1 + 5 * e1          # O-incidences into O^tau0
                if cov_a >= Oa and cov_b >= Ob:
                    sols.append(dict(ends=(first_end, last_end), tau0=i0 + e0, other=i1 + e1,
                                     overlap=(cov_a - Oa, cov_b - Ob)))
    table[c] = sols
    print('  c=%d: |P|=%d, |O|=%d (|O^tau0|=%d, |O^(1-tau0)|=%d); free-0 patterns: %s' % (c, Pn, 12 + c, Oa, Ob,
          '; '.join('ends %s, crossings (tau0, other) = (%d, %d), forced overlap (in O^tau0, O^(1-tau0)) = %s'
                    % (d['ends'], d['tau0'], d['other'], d['overlap']) for d in sols) or 'none'))
assert table[2] == [] and table[3] == []
assert [d for d in table[4] if d['ends'] == (0, 0)] == [dict(ends=(0, 0), tau0=2, other=2, overlap=(0, 0))]
print('Part 2: c = 4 free-0 placements with all crossings interior, up to Aut(Q6)')
m = 6; N = 64
def perm_img(v, p): return sum(((v >> i) & 1) << p[i] for i in range(m))
reps = set()
for x2 in (vtx('111100'), vtx('111111')):
    # stabiliser of {0, x2}: coordinate permutations fixing supp(x2) setwise, optionally composed with translation by x2
    sup = [i for i in range(m) if (x2 >> i) & 1]; non = [i for i in range(m) if not (x2 >> i) & 1]
    stab = []
    for p in permutations(range(m)):
        if sorted(p[i] for i in sup) != sup: continue
        for t in (0, x2): stab.append((p, t))
    odd = [v for v in range(N) if par(v)]
    for x3, x4 in combinations(odd, 2):
        if popc(x3 ^ x4) < 4: continue
        X = (0, x2, x3, x4)
        if any(popc(a ^ b) == 1 for a, b in combinations(X, 2)): continue
        key = min(tuple(sorted(perm_img(v, p) ^ t for v in X)) for p, t in stab)
        reps.add((x2, key))
def canon(X):
    # full Aut(Q6) canonical form: an image of minimal sorted tuple contains 0, so translate some x in X to 0, then permute
    best = None
    for t in X:
        for p in permutations(range(m)):
            k = tuple(sorted(perm_img(v ^ t, p) for v in X))
            if best is None or k < best: best = k
    return best
dist = lambda X: tuple(sorted(popc(a ^ b) for a, b in combinations(X, 2)))
full = {}
for x2, key in sorted(reps):
    full.setdefault(canon(key), key)
print('  placements up to Stab({x1,x2}): %d; up to Aut(Q6): %d' % (len(reps), len(full)))
for k, X in sorted(full.items()):
    NX = set(X)
    for v in X: NX |= set(nbrs(v, m))
    W = 64 - len(NX)
    print('   orbit %s: pairwise distances %s, |W| = %d' % ([bits(v, m) for v in X], dist(X), W))
    assert W == 36   # = 52 - 4c with c = 4: the 24 O-neighbours are pairwise distinct and |N[X]| = 28
print('ALL CHECKS PASS')
