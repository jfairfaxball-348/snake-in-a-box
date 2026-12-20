"""Does the 283-step chain survive with the families I did not re-derive deleted?

Replays Muse's elimination order (same classes, same alive sets) but, for each
step, solves the LP max of the class mass over the alive set WITHOUT the rows of
the dropped families. Float LP (HiGHS): a robustness check, not a proof.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, json, re
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
sys.path.insert(0, os.path.join(HERE, '..'))
import verify_s012 as V

DROP = set(sys.argv[1].split(',')) if len(sys.argv) > 1 else {'lateral', 'lateral_all', 'g3', 'g3all'}
PKG = os.path.join(HERE, 'muse_package')
P = list(V.profiles())
BOUNDS = {'A': 2, 'leafmarks': 4, (0, 'closure'): 2, (1, 'zcomp3'): 2, (0, 'jointclosure'): 24, (0, 'pureleaf'): 4}


def fam(k):
    m = re.findall(r"'([A-Za-z0-9_]+)'", repr(k))
    return m[0] if m else repr(k)


ub, eq = {}, {}
ui, uj, uv, ei, ej, ev = [], [], [], [], [], []
for j, p in enumerate(P):
    for k, v in V.coeff(*p).items():
        if fam(k) in DROP:
            continue
        i = ub.setdefault(k, len(ub)); ui.append(i); uj.append(j); uv.append(v)
    for k, v in V.eqcoef(*p).items():
        if v:
            i = eq.setdefault(k, len(eq)); ei.append(i); ej.append(j); ev.append(v)
A_ub = coo_matrix((uv, (ui, uj)), shape=(len(ub), len(P))).tocsc()
A_eq = coo_matrix((ev, (ei, ej)), shape=(len(eq), len(P))).tocsc()
b_ub = np.array([BOUNDS.get(k, 0) for k in ub], float)
print('dropped families', sorted(DROP), '-> ub rows kept', len(ub), flush=True)


def b_eq(case):
    t = {('v', p, j): v for p in (0, 1) for j, v in enumerate((135 + p, 375, 16 * p, 119 + p))}
    t.update(M=184, t=0, double=case)
    return np.array([t.get(k, 0) for k in eq], float)


def lpmax(case, alive, cls):
    cols = sorted(alive)
    c = np.array([-1.0 if j in cls else 0.0 for j in cols])
    res = linprog(c, A_ub=A_ub[:, cols], b_ub=b_ub, A_eq=A_eq[:, cols], b_eq=b_eq(case), method='highs')
    if res.status == 2:
        return 'infeasible'
    assert res.status == 0, res.message
    return -res.fun


worst = {}
# D>=4
allp = set(range(len(P)))
w = max(lpmax(0, allp, {j for j in allp if P[j][1] == 6}), lpmax(0, allp, {j for j in allp if P[j][1] >= 8}))
alive = {j for j in allp if P[j][1] in (1, 2, 3, 4, 5, 7)}
cols = json.load(open(f'{PKG}/exactify/cert_cols.json'))
for l in open(f'{PKG}/exactify/certs.jsonl'):
    c = json.loads(l); sub = set(cols[f"cert{c['seq']}"])
    v = lpmax(0, alive, sub)
    if v == 'infeasible':
        print('D>=4: LP already infeasible at step', c['seq'], flush=True); break
    w = max(w, v)
    if v >= 1 - 1e-7:
        print('D>=4 step', c['seq'], 'FAILS without dropped rows: LP max', v, flush=True)
    alive -= sub
print('D>=4: worst class LP max', round(w, 6), '; final LP on', len(alive), 'alive:', lpmax(0, alive, set()), flush=True)
# D=2
pkg = json.load(open(f'{PKG}/d2cert/cert_package_d2.json'))


def feats(x):
    p, r, e, q, t, K = x
    return dict(p=p, r=r, e=e, q=q, t=t, n1=K.count(1), n2=K.count(2), n3=K.count(3),
                kmax=max(K), kmin=min(K), sumk=sum(K), nhigh=sum(1 for k in K if k >= 7))


FT = [feats(x) for x in P]
alive = set(allp); w = 0
for b in ('batch0', 'batch1'):
    rem = set()
    for c in pkg[b]:
        cls = {j for j in alive if all(FT[j][k] == v for k, v in c['spec'].items())}
        v = lpmax(2, alive, cls)
        if v == 'infeasible':
            print('D=2: LP infeasible at', c['label'], flush=True); break
        w = max(w, v)
        if v >= 1 - 1e-7:
            print('D=2', c['label'], 'FAILS without dropped rows: LP max', v, flush=True)
        rem |= cls
    alive -= rem
print('D=2: worst class LP max', round(w, 6), '; final LP on', len(alive), 'alive:', lpmax(2, alive, set()), flush=True)
