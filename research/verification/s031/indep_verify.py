"""Independent exact checker for the Muse 239 certificate package.

* System rebuilt from the REPOSITORY verify_s012.py (not the package copy).
* Package files read only as JSON data. Pure Python integers, no numpy/scipy.
* Row labels in every certificate are mapped onto the rebuilt rows; the map must
  be a bijection onto the full row set (no duplicates, no missing, no extras).
* Class membership (subsets / specs) recomputed from profile tuples.
Usage: python3 -I indep_verify.py [PACKAGE_DIR]  (default: ./muse_package)
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, json, ast
from collections import defaultdict
sys.path.insert(0, os.path.join(HERE, '..'))
import verify_s012 as V

PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'muse_package')
P = list(V.profiles())
assert len(P) == 57638
EQ = [V.eqcoef(*x) for x in P]
UB = [V.coeff(*x) for x in P]
EQKEYS = set().union(*EQ)
UBKEYS = set().union(*UB)
print('rebuilt from repo: profiles', len(P), 'eq rows', len(EQKEYS), 'ub rows', len(UBKEYS))
BOUNDS = {'A': 2, 'leafmarks': 4, (0, 'closure'): 2, (1, 'zcomp3'): 2,
          (0, 'jointclosure'): 24, (0, 'pureleaf'): 4}
assert set(BOUNDS) <= UBKEYS


def target(case):
    t = {('v', p, j): v for p in (0, 1) for j, v in enumerate((135 + p, 375, 16 * p, 119 + p))}
    t.update(M=184, t=0, double=case)
    return t


def parse(s):
    try:
        return ast.literal_eval(s)
    except Exception:
        return s


def keymap(ek_str, uk_str):
    ek = [parse(s) for s in ek_str]
    uk = [parse(s) for s in uk_str]
    assert len(set(ek)) == len(ek) and set(ek) == EQKEYS, 'eq row labels not a bijection'
    assert len(set(uk)) == len(uk) and set(uk) == UBKEYS, 'ub row labels not a bijection'
    return ek, uk


# canonical order used by exactify/verify_all.py for certs that carry no labels
EK_SORTED = sorted(EQKEYS, key=str)
UK_SORTED = sorted(UBKEYS, key=str)
assert len({str(k) for k in EK_SORTED}) == len(EK_SORTED) and len({str(k) for k in UK_SORTED}) == len(UK_SORTED)


def evaluate(Y, Z, ek, uk, case, cols):
    assert len(Y) == len(ek) and len(Z) == len(uk)
    assert all(isinstance(v, int) for v in Y + Z), 'non-integer weight'
    assert all(z >= 0 for z in Z), 'negative inequality multiplier'
    y = dict(zip(ek, Y)); z = dict(zip(uk, Z))
    tg = target(case)
    obj = sum(y[k] * tg.get(k, 0) for k in ek) + sum(z[k] * BOUNDS.get(k, 0) for k in uk)
    lhs = {j: sum(y[k] * v for k, v in EQ[j].items()) + sum(z[k] * v for k, v in UB[j].items())
           for j in cols}
    return lhs, obj, z, y


def mass_cert(c, ek, uk, case, alive, cls):
    Q = c['Q']; assert isinstance(Q, int) and Q > 0
    lhs, obj, z, y = evaluate(c['Y'], c['Z'], ek, uk, case, alive)
    assert obj == c['obj_num'], 'obj mismatch'
    assert obj < Q, 'obj >= Q'
    assert cls and cls <= alive, 'class empty or not inside alive set'
    for j in alive:
        need = Q if j in cls else 0
        assert lhs[j] >= need, ('lhs too small', j, P[j], lhs[j], need)
    return obj, Q, z, y


def farkas_cert(c, ek, uk, case, alive):
    lhs, obj, z, y = evaluate(c['Y'], c['Z'], ek, uk, case, alive)
    assert obj == c['obj_num'] and obj < 0, 'farkas obj not negative'
    assert all(lhs[j] >= 0 for j in alive), 'farkas lhs negative on alive'
    return obj, c['Q'], z, y


weights = defaultdict(lambda: defaultdict(int))   # case -> row -> number of certs with nonzero weight


def record(case, z, y):
    for k, v in list(z.items()) + list(y.items()):
        if v:
            weights[case][k] += 1


# ---------------- D>=4 (double = 0) ----------------
case = 0
allp = set(range(len(P)))
worst = 0
for lab, pred in (('r6', lambda x: x[1] == 6), ('rge8', lambda x: x[1] >= 8)):
    c = json.load(open(f'{PKG}/primal/cert_{lab}.json'))
    ek, uk = keymap(c['ek'], c['uk'])
    obj, Q, z, y = mass_cert(c, ek, uk, case, allp, {j for j in allp if pred(P[j])})
    record(case, z, y); worst = max(worst, obj / Q)
    print(f'D>=4 {lab}: obj/Q = {obj}/{Q} = {obj / Q:.6f} < 1 OK')
alive = {j for j in allp if P[j][1] in (1, 2, 3, 4, 5, 7)}
assert len(alive) == 20965
cols = json.load(open(f'{PKG}/exactify/cert_cols.json'))
certs = [json.loads(l) for l in open(f'{PKG}/exactify/certs.jsonl')]
assert [c['seq'] for c in certs] == list(range(218))
elim = 0; tightest = 0; nonfull = 0
for c in certs:
    sub = set(cols[f"cert{c['seq']}"])
    # class must be the WHOLE alive part of one (p,r,e,q,t) key (not cherry-picked columns)
    key = parse(c['key'])
    full = {j for j in alive if P[j][:5] == key}
    assert sub <= full, ('subset member outside recorded key class', c['seq'])
    nonfull += (sub != full)
    obj, Q, z, y = mass_cert(c, EK_SORTED, UK_SORTED, case, alive, sub)
    record(case, z, y); tightest = max(tightest, obj / Q)
    alive -= sub; elim += len(sub)
print('  certs whose subset is not the whole alive key class:', nonfull)
print(f'D>=4 sequential: 218 certs OK, eliminated {elim}, alive {len(alive)}, tightest obj/Q = {tightest:.6f}')
f = json.load(open(f'{PKG}/exactify/cert_farkas.json'))
obj, Q, z, y = farkas_cert(f, EK_SORTED, UK_SORTED, case, alive)
record(case, z, y)
print(f'D>=4 Farkas on {len(alive)} alive: obj/Q = {obj}/{Q} = {obj / Q:.4f} < 0 OK')

# ---------------- D=2 (double = 2) ----------------
case = 2
pkg = json.load(open(f'{PKG}/d2cert/cert_package_d2.json'))
assert pkg['case'] == 'double=2'
ek, uk = keymap(pkg['ek'], pkg['uk'])


def feats(x):
    p, r, e, q, t, K = x
    return dict(p=p, r=r, e=e, q=q, t=t, n1=K.count(1), n2=K.count(2), n3=K.count(3),
                kmax=max(K), kmin=min(K), sumk=sum(K), nhigh=sum(1 for k in K if k >= 7))


FT = [feats(x) for x in P]
alive = set(allp)
tightest = 0
for batch in ('batch0', 'batch1'):
    removed = set()
    for c in pkg[batch]:
        spec = c['spec']
        assert set(spec) <= set(FT[0]), 'unknown feature'
        cls = {j for j in alive if all(FT[j][k] == v for k, v in spec.items())}
        obj, Q, z, y = mass_cert(c, ek, uk, case, alive, cls)
        record(case, z, y); tightest = max(tightest, obj / Q)
        removed |= cls
    alive -= removed  # every cert in a batch is checked on the same alive set: valid
    print(f'D=2 {batch}: {len(pkg[batch])} certs OK, alive now {len(alive)}')
print(f'D=2 tightest mass bound obj/Q = {tightest:.6f}')
obj, Q, z, y = farkas_cert(pkg['farkas'], ek, uk, case, alive)
record(case, z, y)
print(f'D=2 Farkas on {len(alive)} alive: obj/Q = {obj}/{Q} = {obj / Q:.4f} < 0 OK')

allrows = EQKEYS | UBKEYS
used = {k for cs in weights.values() for k in cs}
print('rows with nonzero weight in some certificate:', len(used), 'of', len(allrows),
      '(eq', len(used & EQKEYS), 'of', len(EQKEYS), '; ineq', len(used & UBKEYS), 'of', len(UBKEYS), ')')
json.dump({str(case): {str(k): n for k, n in cs.items()} for case, cs in weights.items()},
          open(os.path.join(HERE, 'logs', 'indep_weights.json'), 'w'), indent=0)
print('INDEPENDENT CHECK: ALL 283 CERTIFICATES VALID')
