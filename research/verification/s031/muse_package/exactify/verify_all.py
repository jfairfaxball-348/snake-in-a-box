"""Independent exact verification of the full D>=4 (double=0) infeasibility proof.

Rebuilds profiles/coeff/eqcoef from ../verify_s012.py (no cache, no solver).
Integer arithmetic only (numpy int64 matvec with an asserted overflow bound;
objectives in Python big ints).

Chain:
 1. primal/cert_r6.json, primal/cert_rge8.json: subset mass <1 over ALL profiles
    => integer x supported on r in {1,2,3,4,5,7} (20,965 cols).
 2. certs.jsonl + cert_cols.npz: sequential subset-mass certs.  Verifier
    maintains alive set; each cert must satisfy, on current alive,
    lhs_j >= Q on subset S, lhs_j >= 0 on alive\\S, Z>=0, obj<Q, S<=alive.
    Then S is removed.  => integer x supported on final alive.
 3. cert_farkas.json: lhs_j>=0 on final alive, Z>=0, obj<0
    => no x>=0 supported on final alive satisfies Em x=be, Um x<=bu.
Conclusion: no integer aggregate for double=0.
Column indices = order of verify_s012.profiles().
"""
import sys, os, json, ast, hashlib, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from scipy import sparse
from collections import defaultdict
from verify_s012 import profiles, coeff, eqcoef

HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
P = list(profiles())
assert len(P) == 57638, len(P)
eqrows = defaultdict(list); ubrows = defaultdict(list)
for j, x in enumerate(P):
    for k, v in eqcoef(*x).items(): eqrows[k].append((j, v))
    for k, v in coeff(*x).items(): ubrows[k].append((j, v))
def mat(rows):
    ks = sorted(rows, key=str); data = []; ri = []; ci = []
    for i, k in enumerate(ks):
        for j, v in rows[k]: ri.append(i); ci.append(j); data.append(v)
    return ks, sparse.csr_matrix((np.array(data, dtype=np.int64), (ri, ci)),
                                  shape=(len(ks), len(P)))
ek, Em = mat(eqrows); uk, Um = mat(ubrows)
target = {('v', p, j): v for p in (0, 1) for j, v in enumerate((135 + p, 375, 16 * p, 119 + p))}
target.update(M=184, t=0, double=0)
bounds = {'A': 2, 'leafmarks': 4, (0, 'closure'): 2, (1, 'zcomp3'): 2,
          (0, 'jointclosure'): 24, (0, 'pureleaf'): 4}
be = [target.get(k, 0) for k in ek]
bu = [bounds.get(k, 0) for k in uk]
EmT = Em.T.tocsr(); UmT = Um.T.tocsr()
col_abs = np.asarray(abs(Em).sum(axis=0)).ravel() + np.asarray(abs(Um).sum(axis=0)).ravel()
COL_ABS_MAX = int(col_abs.max())
print(f'rebuilt: {len(P)} profiles, eq {Em.shape}, ub {Um.shape}, '
      f'col_abs_max={COL_ABS_MAX}, {time.time()-t0:.1f}s', flush=True)

def check_cert(cert, alive, subset, kind):
    """kind='mass': lhs>=Q on subset, >=0 on alive\\subset, obj<Q.
       kind='farkas': lhs>=0 on alive, obj<0 (subset ignored)."""
    Y = cert['Y']; Z = cert['Z']; Q = cert['Q']
    assert len(Y) == len(ek) and len(Z) == len(uk), 'row count mismatch'
    assert all(z >= 0 for z in Z), 'negative Z'
    assert Q > 0
    wmax = max([abs(v) for v in Y] + [abs(v) for v in Z] + [0])
    assert COL_ABS_MAX * wmax < 2**62, f'int64 overflow risk {COL_ABS_MAX*wmax}'
    lhs = EmT @ np.array(Y, dtype=np.int64) + UmT @ np.array(Z, dtype=np.int64)
    obj = sum(b * y for b, y in zip(be, Y)) + sum(b * z for b, z in zip(bu, Z))
    assert obj == cert['obj_num'], f"obj mismatch {obj} != {cert['obj_num']}"
    alive_arr = np.array(sorted(alive))
    if kind == 'mass':
        assert subset <= alive, 'subset not in alive'
        s_arr = np.array(sorted(subset))
        rest = np.array(sorted(alive - subset))
        min_s = int(lhs[s_arr].min()) if len(s_arr) else Q
        min_rest = int(lhs[rest].min()) if len(rest) else 0
        assert min_s >= Q, f'lhs on subset {min_s} < Q={Q}'
        assert min_rest >= 0, f'lhs on alive\\subset {min_rest} < 0'
        assert obj < Q, f'obj {obj} >= Q {Q}'
        return {'obj': obj, 'bound': obj / Q, 'min_slack_subset': min_s - Q,
                'min_slack_rest': min_rest}
    else:
        min_alive = int(lhs[alive_arr].min())
        assert min_alive >= 0, f'farkas lhs min {min_alive} < 0'
        assert obj < 0, f'farkas obj {obj} >= 0'
        return {'obj': obj, 'obj_over_Q': obj / Q, 'min_lhs_alive': min_alive}

# 1. r-class certs from primal/
all_cols = set(range(len(P)))
for label, pred in [('r6', lambda x: x[1] == 6), ('rge8', lambda x: x[1] >= 8)]:
    cert = json.load(open(os.path.join(HERE, '..', 'primal', f'cert_{label}.json')))
    # cert ek/uk order must match rebuilt order
    assert cert['ek'] == [str(k) for k in ek] and cert['uk'] == [str(k) for k in uk], label
    subset = {j for j, x in enumerate(P) if pred(x)}
    r = check_cert(cert, all_cols, subset, 'mass')
    print(f"{label}: |S|={len(subset)} bound={r['bound']:.6f} <1  OK", flush=True)

alive = {j for j, x in enumerate(P) if x[1] in (1, 2, 3, 4, 5, 7)}
print(f'initial alive (r in 1,2,3,4,5,7): {len(alive)}', flush=True)
assert len(alive) == 20965

# 2. sequential subset certs
certs = [json.loads(l) for l in open(os.path.join(HERE, 'certs.jsonl'))]
cols = dict(np.load(os.path.join(HERE, 'cert_cols.npz')))
assert [c['seq'] for c in certs] == list(range(len(certs)))
elim_total = 0; worst_bound = 0.0
for c in certs:
    subset = {int(j) for j in cols[f"cert{c['seq']}"]}
    assert len(subset) == c['n_subset']
    # subset is a single (p,r,e,q,t) class, matching recorded key
    keys = {P[j][:5] for j in subset}
    assert len(keys) == 1 and str(next(iter(keys))) == c['key'], (c['seq'], keys, c['key'])
    r = check_cert(c, alive, subset, 'mass')
    worst_bound = max(worst_bound, r['bound'])
    alive -= subset; elim_total += len(subset)
print(f"sequential certs: {len(certs)} certs, eliminated {elim_total} cols, "
      f'worst bound {worst_bound:.6f} <1, alive now {len(alive)}  OK', flush=True)

# 3. Farkas
fcert = json.load(open(os.path.join(HERE, 'cert_farkas.json')))
h = hashlib.sha256(np.array(sorted(alive), dtype=np.int64).tobytes()).hexdigest()[:16]
assert h == fcert['alive_hash'] and len(alive) == fcert['n_alive'], (h, len(alive))
r = check_cert(fcert, alive, set(), 'farkas')
print(f"farkas: alive={len(alive)} obj/Q={r['obj_over_Q']:.6f} <0, "
      f"min_lhs_alive={r['min_lhs_alive']} >=0  OK", flush=True)

print(f'\nALL CHECKS PASS ({time.time()-t0:.1f}s): no integer aggregate for double=0 (D>=4).')
print('Chain: r6/r>=8 mass<1 -> 20965 alive; '
      f'{len(certs)} subset certs -> {len(alive)} alive; Farkas -> LP empty on remainder.')
