"""LP maxima of class masses in the S012 relaxation (repo verify_s012.py), both cases.

Any valid dual certificate 'mass(C) <= beta' implies LP max <= beta, so this
checks the first-step numbers quoted in the 239 note. Float LP (HiGHS); used
only as a consistency check, not as proof.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
sys.path.insert(0, os.path.join(HERE, '..'))
import verify_s012 as V

P = sorted(V.profiles())
idx = {p: i for i, p in enumerate(P)}
BOUNDS = {'A': 2, 'leafmarks': 4, (0, 'closure'): 2, (1, 'zcomp3'): 2,
          (0, 'jointclosure'): 24, (0, 'pureleaf'): 4}

ub_rows, eq_rows = {}, {}
ui, uj, uv, ei, ej, ev = [], [], [], [], [], []
for j, p in enumerate(P):
    for k, v in V.coeff(*p).items():
        i = ub_rows.setdefault(k, len(ub_rows)); ui.append(i); uj.append(j); uv.append(v)
    for k, v in V.eqcoef(*p).items():
        if v:
            i = eq_rows.setdefault(k, len(eq_rows)); ei.append(i); ej.append(j); ev.append(v)
A_ub = coo_matrix((uv, (ui, uj)), shape=(len(ub_rows), len(P))).tocsr()
A_eq = coo_matrix((ev, (ei, ej)), shape=(len(eq_rows), len(P))).tocsr()
b_ub = np.array([BOUNDS.get(k, 0) for k in ub_rows], float)
print('profiles', len(P), 'eq rows', len(eq_rows), 'ub rows', len(ub_rows))


def b_eq_for(case):
    target = {('v', p, j): v for p in (0, 1) for j, v in enumerate((135 + p, 375, 16 * p, 119 + p))}
    target.update(M=184, t=0, double=case)
    return np.array([target.get(k, 0) for k in eq_rows], float)


def solve(case, cls, alive=None):
    c = np.zeros(len(P))
    for j, p in enumerate(P):
        if cls(p):
            c[j] = -1
    bounds = [(0, None) if (alive is None or alive(p)) else (0, 0) for p in P]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq_for(case),
                  bounds=bounds, method='highs')
    return res.status, (-res.fun if res.status == 0 else None)


if __name__ == '__main__':
    # feasibility controls
    for case in (0, 2):
        print('case double=%d feasibility' % case, solve(case, lambda p: False))
    print('D>=4: max mass r=6  (note claims <= 0.673360):', solve(0, lambda p: p[1] == 6))
    print('D>=4: max mass r>=8 (note claims <= 0.774140):', solve(0, lambda p: p[1] >= 8))
    print('D=2 : max mass r=6  (note claims <= 0.538027):', solve(2, lambda p: p[1] == 6))
    print('D=2 : max mass r=8  (note claims <= 0.659301):', solve(2, lambda p: p[1] == 8))
    print('D=2 : max mass r=9  (note claims <= 0.856220):', solve(2, lambda p: p[1] == 9))
    alive = lambda p: p[1] in (1, 2, 3, 4, 5, 7)
    print('alive after step 1:', sum(alive(p) for p in P))
    for case in (0, 2):
        print('case %d LP feasible on alive set:' % case, solve(case, lambda p: False, alive))
