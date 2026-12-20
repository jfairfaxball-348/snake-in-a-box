"""Stress-test the S012 same-parity system on real Q9 snakes.

For a real snake S with an odd number of vertices (same-parity endpoints),
translate so the endpoints have parity 0, compute every exterior vertex's
S012 profile (p,r,e,q,t,K), and check
  (a) the profile lies in verify_s012.profiles()  (filters),
  (b) every S012 inequality row  sum_y coeff(y)[k] <= bound[k],
  (c) the equality rows that do not depend on |S| (edge balance, t balance,
      double count) and the |S|-dependent ones against their general formulas.
Any failure in (a) or (b) on a genuine snake means a necessary condition of the
S012 system is false (unless the derivation genuinely needs |S| = 241).
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, json
from collections import Counter, defaultdict
from functools import lru_cache
sys.path.insert(0, os.path.join(HERE, '..'))
import verify_s012 as V

N = 9
BOUNDS = {'A': 2, 'leafmarks': 4, (0, 'closure'): 2, (1, 'zcomp3'): 2,
          (0, 'jointclosure'): 24, (0, 'pureleaf'): 4}
PROFILES = set(V.profiles())
ROWKEYS = set()
for P in PROFILES:
    ROWKEYS |= set(V.coeff(*P))


@lru_cache(None)
def coeff(P):
    return V.coeff(*P)


def verts_from_actions(acts, start=0):
    v = [start]
    for a in acts:
        v.append(v[-1] ^ (1 << a))
    return v


def is_snake(path):
    s = set(path)
    if len(s) != len(path):
        return False
    pos = {x: i for i, x in enumerate(path)}
    for i, x in enumerate(path):
        for d in range(N):
            y = x ^ (1 << d)
            if y in pos and abs(pos[y] - i) != 1:
                return False
        if i and bin(x ^ path[i - 1]).count('1') != 1:
            return False
    return True


def profiles_of(path):
    """Return list of (vertex, profile) for exterior vertices; endpoints parity 0."""
    if bin(path[0]).count('1') % 2:
        path = [x ^ 1 for x in path]
    assert bin(path[0]).count('1') % 2 == 0 and bin(path[-1]).count('1') % 2 == 0
    S = set(path)
    ends = {path[0], path[-1]}
    T = [y for y in range(1 << N) if y not in S]
    Tset = set(T)
    r = {y: sum((y ^ (1 << d)) in Tset for d in range(N)) for y in T}
    out = []
    for y in T:
        nb = [y ^ (1 << d) for d in range(N)]
        e = sum(z in ends for z in nb)
        q = t = 0
        for i in range(N):
            for j in range(i + 1, N):
                a, b, c = y ^ (1 << i), y ^ (1 << j), y ^ (1 << i) ^ (1 << j)
                if a in S and b in S and c in S:
                    q += 1
                if a in Tset and b in Tset and c in Tset:
                    t += 1
        K = tuple(sorted(r[z] for z in nb if z in Tset))
        p = bin(y).count('1') % 2
        out.append((y, (p, r[y], e, q, t, K)))
    return out, path


def check(path, label):
    assert is_snake(path), label
    s = len(path)
    assert s % 2 == 1
    prof, path = profiles_of(path)
    res = {'label': label, 's': s, 'missing': [], 'viol': {}, 'eqfail': []}
    tot = defaultdict(int)
    eq = defaultdict(int)
    for y, P in prof:
        if P not in PROFILES:
            res['missing'].append((y, P))
        for k, v in coeff(P).items():
            tot[k] += v
        for k, v in V.eqcoef(*P).items():
            eq[k] += v
    for k in ROWKEYS:
        if tot.get(k, 0) > BOUNDS.get(k, 0):
            res['viol'][str(k)] = (tot[k], BOUNDS.get(k, 0))
    # general equality targets for s odd, endpoints parity 0
    S0, S1 = (s + 1) // 2, (s - 1) // 2
    T0, T1 = 256 - S0, 256 - S1
    target = {('v', 0, 0): T0, ('v', 1, 0): T1,
              ('v', 0, 1): 9 * T0 - 7 * S1, ('v', 1, 1): 9 * T1 - 7 * S0 - 2,
              ('v', 0, 2): 0, ('v', 1, 2): 16,
              ('v', 0, 3): S0 - 2, ('v', 1, 3): S1, 't': 0}
    for k, v in target.items():
        if eq.get(k, 0) != v:
            res['eqfail'].append((str(k), eq.get(k, 0), v))
    for k, v in eq.items():
        if k[0] == 'edge' and v != 0:
            res['eqfail'].append((str(k), v, 0))
    res['double'] = eq.get('double', 0)
    res['M'] = eq.get('M', 0)
    res['M_formula'] = 3076 - 12 * s  # S004 formula as quoted for s=241
    ends = (path[0], path[-1])
    res['D'] = bin(ends[0] ^ ends[1]).count('1')
    return res


if __name__ == '__main__':
    print('profiles', len(PROFILES), 'inequality row keys', len(ROWKEYS))
