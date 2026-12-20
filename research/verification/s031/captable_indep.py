"""Independent re-enumeration of verify_s012.cap_table (used by the load-bearing closure row).

At a target y with e=q=t=0, r T-directions (columns), m=9-r S-directions (rows).
M[i][j]=1 iff y+i+j in S. Each row has exactly two 1s (y+i internal, q=0); the
sorted column sums determine K via k = 10 - r - colsum. A source triple of rows
is admissible iff no column has all three of its rows = 1, at most two columns
have exactly two of its rows = 1, and those double columns use distinct row pairs.
Capacity(K) = max over matrices with that K of the largest family of admissible
triples with at most two triples inside any 4-set of rows.
Written independently (column-sum enumeration by rows, brute-force families).
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys
from itertools import combinations, product
sys.path.insert(0, os.path.join(HERE, '..'))
import verify_s012 as V


def table(r):
    m = 9 - r
    rows = list(range(m))
    triples = list(combinations(rows, 3))
    fours = list(combinations(rows, 4))
    # all families of triples with <=2 inside every 4-set, as frozensets
    fams = []
    for mask in range(1 << len(triples)):
        fam = [triples[i] for i in range(len(triples)) if mask >> i & 1]
        if all(sum(set(tr) <= set(f) for tr in fam) <= 2 for f in fours):
            fams.append(frozenset(fam))
    best = {}
    for choice in product(list(combinations(range(r), 2)), repeat=m):
        colsum = [sum(j in choice[i] for i in rows) for j in range(r)]
        K = tuple(sorted(10 - r - s for s in colsum))
        ok = set()
        for tr in triples:
            hits = [tuple(i for i in tr if j in choice[i]) for j in range(r)]
            if any(len(h) == 3 for h in hits):
                continue
            dbl = [h for h in hits if len(h) == 2]
            if len(dbl) > 2 or len(set(dbl)) != len(dbl):
                continue
            ok.add(tr)
        size = max(len(f) for f in fams if f <= ok)
        best[K] = max(best.get(K, 0), size)
    return best


for r in (4, 5, 6):
    mine = table(r)
    theirs = V.cap_table(r)
    print(f'r={r}: {len(mine)} K-values; identical to repo cap_table: {mine == theirs}')
    if mine != theirs:
        for K in sorted(set(mine) | set(theirs)):
            if mine.get(K) != theirs.get(K):
                print('   differ', K, mine.get(K), theirs.get(K))
