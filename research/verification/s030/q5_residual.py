r"""S030 Lemma 3.2 / 3.3 checks (Q4 level, exhaustive over labellings of a 14- or 13-vertex set).
Independent of the hand case analysis: for every labelling F/G of Q4 \ (O u X) the lifted set T is tested directly
for being an induced linear forest of Q5 with the stated number of components."""
from itertools import product
from collections import Counter
from s030lib import *
n = 4
x, y, o, o2 = vtx('0000'), vtx('1100'), vtx('1000'), vtx('0100')
evens = [v for v in range(16) if par(v) == 0 and v not in (x, y)]

def labellings(X, O):
    rest = [u for u in range(16) if u not in X and u not in O]
    for labs in product((0, 1), repeat=len(rest)):
        F = set(X) | {u for u, l in zip(rest, labs) if l == 0}
        G = set(X) | {u for u, l in zip(rest, labs) if l == 1}
        yield F, G

def hyp_square(F, G, X, maxdefect):
    """hypotheses of Lemma 3.3: F,G induced LFs; each crossing has exactly one F- and one G-neighbour;
    glued graph acyclic with max degree 2; at most maxdefect odd vertices of glued degree <= 1."""
    if is_lf(F, n) is None or is_lf(G, n) is None: return False
    for z in X:
        if sum(1 for u in nbrs(z, n) if u in F) != 1 or sum(1 for u in nbrs(z, n) if u in G) != 1: return False
    k, md, acyc, adj = glue(F, G, n)
    if md > 2 or not acyc: return False
    budget = sum(2 - len(adj[v]) for v in adj if par(v) == 1)         # weighted odd defect (Lemma 2.3)
    return budget <= maxdefect

print('Lemma 3.3 (square residual in Q4): x=0000, y=1100, O={1000,0100} or {1000,0100,w}, w even; odd defect budget sum(2-deg) <= 0 or 1')
for w in [None] + evens:
    O = [o, o2] + ([w] if w is not None else [])
    for md in (0, 1):
        surv = sum(1 for F, G in labellings([x, y], O) if hyp_square(F, G, [x, y], md))
        print('  w=%s  budget<=%d : configurations satisfying all hypotheses = %d' % (bits(w, 4) if w is not None else '-', md, surv))

print('Direct lift test (independent): induced LFs T of Q5 from these residuals, by (|T|, components)')
for w in [None] + evens:
    O = [o, o2] + ([w] if w is not None else [])
    c = Counter()
    for F, G in labellings([x, y], O):
        k = lift_is_lf(F, G, n)
        if k is not None: c[(len(F) + len(G), k)] += 1
    print('  w=%s : %s' % (bits(w, 4) if w is not None else '-', sorted(c.items())))

print('Lemma 3.4 (single-crossing residual in Q4): x=0000, O={1000,0100}, all even vertices in P')
O = [o, o2]
c = Counter(); surv = 0
for F, G in labellings([x], O):
    k = lift_is_lf(F, G, n)
    if k is not None: c[(len(F) + len(G), k)] += 1
print('  direct lift test: induced LFs of Q5 by (|T|, components): %s' % sorted(c.items()))
# hand-proof hypotheses: F,G induced LFs, x has one F- and one G-neighbour, every odd vertex of P has own-half degree 2
def hyp_single(F, G):
    if is_lf(F, n) is None or is_lf(G, n) is None: return False
    if sum(1 for u in nbrs(x, n) if u in F) != 1 or sum(1 for u in nbrs(x, n) if u in G) != 1: return False
    for v in range(16):
        if par(v) == 1 and v not in O:
            H = F if v in F else G
            if sum(1 for u in nbrs(v, n) if u in H) != 2: return False
    return True
print('  labellings satisfying the local hypotheses of the hand proof (2+2 rule): %d' % sum(1 for F, G in labellings([x], O) if hyp_single(F, G)))

print('Hand-proof cross-check: labellings surviving the LOCAL rules only (own-half degree <= 2, crossing rule,')
print('weighted odd defect budget <= 1), before any acyclicity test; each listed survivor must have a glued cycle.')
def local_ok(F, G, X, maxdefect):
    for z in X:
        if sum(1 for u in nbrs(z, n) if u in F) != 1 or sum(1 for u in nbrs(z, n) if u in G) != 1: return False
    dfx = 0
    for v in range(16):
        if v in X: continue
        if v in F: H = F
        elif v in G: H = G
        else: continue
        d = sum(1 for u in nbrs(v, n) if u in H)
        if d > 2: return False
        if par(v) == 1: dfx += 2 - d
    return dfx <= maxdefect
for w in [None, vtx('0011'), vtx('1010')]:
    O = [o, o2] + ([w] if w is not None else [])
    surv = [(F, G) for F, G in labellings([x, y], O) if local_ok(F, G, [x, y], 1)]
    print('  w=%s: %d local survivors' % (bits(w, 4) if w is not None else '-', len(surv)))
    for F, G in surv:
        k, md, acyc, adj = glue(F, G, n)
        print('     F\\X=%s G\\X=%s  glued acyclic=%s' % (sorted(bits(v, 4) for v in F - {x, y}), sorted(bits(v, 4) for v in G - {x, y}), acyc))
# orbits of w under the stabiliser of (x, y, {o, o'}) in Aut(Q4)
from itertools import permutations
stab = []
for p in permutations(range(4)):
    img = [sum(((v >> i) & 1) << p[i] for i in range(4)) for v in range(16)]
    for t in range(16):
        g = [img[v] ^ t for v in range(16)]
        if {g[x], g[y]} == {x, y} and {g[o], g[o2]} == {o, o2}: stab.append(g)
orb = {}
for w in evens: orb.setdefault(min(g[w] for g in stab), []).append(bits(w, 4))
print('  orbits of w under the stabiliser of {x,y} and {o,o\'} (order %d): %s' % (len(stab), list(orb.values())))
