"""S031: test the S012 system on genuine Q9 snakes, and measure which rows they exercise.

Instances (all with an odd number of vertices, i.e. same-parity endpoints):
  * every odd-length subpath with >= MINLEN vertices of the 191-edge record snake;
  * the 192-coil minus every window of w consecutive vertices, w odd (w = 1 gives D = 2);
  * every odd-length subpath with >= MINLEN vertices of the 100 Beam-Anchor 190-edge snakes.
For each instance: profile membership in verify_s012.profiles(), every inequality row
against its bound, and the equality rows against their general-s formulas.
Then: rows whose demand side is never positive on any instance ("never exercised"),
their intersection with the rows carrying weight in the 283 certificates
(logs/indep_weights.json from indep_verify.py), and the slack of each allowance
in the given certificates.
Usage: python3 realsnake.py INPUTS_DIR [MINLEN=161]
"""
import os, sys, csv, json, ast
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stress as ST

DATA = sys.argv[1]
MINLEN = int(sys.argv[2]) if len(sys.argv) > 2 else 161


def load():
    rec = [int(c) for c in open(os.path.join(DATA, 's9-lower-191.txt')).read() if c.isdigit()]
    coil = None
    for row in csv.DictReader(open(os.path.join(DATA, 'record_coils.csv'))):
        if row['n'] == '9':
            coil = [int(a) for a in row['actions'].split()]
            break
    beams = [[int(a) for a in row['actions'].split()]
             for row in csv.DictReader(open(os.path.join(DATA, 'beam_anchor_dim9_190.csv')))]
    return rec, coil, beams


def instances():
    rec, coil, beams = load()
    P = ST.verts_from_actions(rec)
    assert len(P) == 192 and ST.is_snake(P)
    for L in range(191, MINLEN - 1, -2):
        for i in range(len(P) - L + 1):
            yield f'rec191[{i}:{i+L}]', P[i:i + L]
    C = ST.verts_from_actions(coil)
    assert C[-1] == C[0] and len(C) == 193
    C = C[:-1]
    for w in range(1, 192 - MINLEN + 1, 2):
        for i in range(192):
            yield f'coil192-w{w}@{i}', [C[(i + w + k) % 192] for k in range(192 - w)]
    assert len(beams) == 100
    for b, acts in enumerate(beams):
        Q = ST.verts_from_actions(acts)
        assert len(Q) == 191
        for L in range(191, MINLEN - 1, -2):
            for i in range(len(Q) - L + 1):
                yield f'beam{b:03d}[{i}:{i+L}]', Q[i:i + L]


n = bad = eqbad = 0
Dcount = Counter(); misscount = Counter(); violcount = Counter()
seen = set(); special = Counter()
for label, path in instances():
    res = ST.check(path, label)
    n += 1
    Dcount[(res['s'], res['D'])] += 1
    bad += bool(res['missing'] or res['viol'])
    eqbad += bool(res['eqfail']) or res['M'] != res['M_formula']
    for y, P in res['missing']:
        misscount[P[1:5]] += 1
    for k in res['viol']:
        violcount[k] += 1
    prof, _ = ST.profiles_of(path)
    for y, P in prof:
        seen.add(P)
        key = P[1:5]
        special['A'] += key == (2, 0, 1, 0)
        special['B'] += key in ((2, 0, 1, 1), (2, 1, 0, 1), (2, 2, 0, 1))
        special['pure'] += key == (3, 0, 0, 0)
        special['marked leaf'] += P[1] == 1 and P[2] > 0
        special['src K137 t1'] += P[1] == 3 and P[4] == 1 and P[5] == (1, 3, 7)
print(f'instances {n} (minlen {MINLEN}); with a filter or row failure: {bad}; equality-formula failures: {eqbad}')
print('distribution (vertices, endpoint distance D):', sorted(Dcount.items())[:6], '...',
      'D=2 instances:', sum(c for (s, D), c in Dcount.items() if D == 2))
print('profiles outside the S012 list:', dict(misscount) or 'none')
print('inequality rows violated:', dict(violcount) or 'none')
print('low-degree structures met (total over all instances):', dict(special))
print('distinct complement profiles met:', len(seen))

# never-exercised rows
pos = set()
for P in seen:
    pos |= {k for k, v in ST.coeff(P).items() if v > 0}
never = ST.ROWKEYS - pos
print(f'\ninequality rows whose demand side is never positive on any instance: {len(never)} of {len(ST.ROWKEYS)}')
w = json.load(open(os.path.join(HERE, 'logs', 'indep_weights.json')))
used = set(w['0']) | set(w['2'])
lb = sorted(str(k) for k in never if str(k) in used)
print(f'of these, carrying weight in some certificate: {len(lb)}')
print('  ', lb)

# allowance sensitivity in the given certificates
PKG = os.path.join(HERE, 'muse_package')


def parse(s):
    try:
        return ast.literal_eval(s)
    except Exception:
        return s


UK = sorted(ST.ROWKEYS, key=str)
certs = []
for lab in ('r6', 'rge8'):
    c = json.load(open(f'{PKG}/primal/cert_{lab}.json'))
    certs.append(('D>=4 ' + lab, [parse(s) for s in c['uk']], c, 'mass'))
for l in open(f'{PKG}/exactify/certs.jsonl'):
    c = json.loads(l)
    certs.append((f"D>=4 seq{c['seq']}", UK, c, 'mass'))
certs.append(('D>=4 farkas', UK, json.load(open(f'{PKG}/exactify/cert_farkas.json')), 'farkas'))
pkg = json.load(open(f'{PKG}/d2cert/cert_package_d2.json'))
uk2 = [parse(s) for s in pkg['uk']]
for b in ('batch0', 'batch1'):
    for c in pkg[b]:
        certs.append((f"D=2 {c['label']}", uk2, c, 'mass'))
certs.append(('D=2 farkas', uk2, pkg['farkas'], 'farkas'))
print('\nallowance: smallest increase of the bound that breaks one of the given certificates')
for r in ['A', 'leafmarks', (0, 'closure'), (1, 'closure'), (1, 'zcomp3'), (0, 'jointclosure'), (0, 'pureleaf')]:
    best = None
    for name, uk, c, kind in certs:
        z = dict(zip(uk, c['Z'])).get(r, 0)
        if z:
            slack = (c['Q'] - c['obj_num']) if kind == 'mass' else -c['obj_num']
            if best is None or slack / z < best[0]:
                best = (slack / z, name)
    print(f'   {r!s:22} bound {ST.BOUNDS.get(r, 0):>2}:',
          'not used' if best is None else f'{best[0]:.6f} (certificate {best[1]})')
