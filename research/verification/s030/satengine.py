"""S030 saturation engine: classification-free case trees for halves configurations (Lemma 2.4 / 2.5 rules).

Setting: a snake/coil/LF T of Q_{m+1} projected along one coordinate; halves F, G in Q_m with F & G = X.
Every vertex of Q_m gets a label: 'F', 'G' (non-crossing vertices of the halves), 'X' (crossings), 'O' (outside P).
Rules (each a proved necessary condition, S030 Lemmas 2.1-2.5):
  R1  own-half degree: a vertex labelled F (G) has at most 2 neighbours labelled F or X (G or X);
      a crossing has at most 1 neighbour labelled F (resp. G) and none labelled X.
  R2  saturation: if |O^t| is known exactly (caps), the type counts of P are known, hence the defect budget
      delta_t = kappa - (|P^(1-t)| - |P^t|) = sum over t-vertices of P of (2 - deg_P); vertices whose
      final own-half degree is < 2 consume the budget (an isolated P-vertex consumes 2).
  R3  capacity: exactly caps[t] vertices of type t are labelled O.
  R4  F and G are acyclic; at the end the glued graph has the required shape and |F|,|G|,k_F,k_G match.
Branching: on the unlabelled vertex with the most labelled neighbours, values F, G (and O while capacity remains).
Returns the list of leaves (path, reason)."""
from s030lib import nbrs, par, bits, is_lf, glue

class Dead(Exception): pass

def analyse(m, lab, caps, kappa, sizes=None, comps=None, mode='snake', allow_isolated=False):
    """forced propagation on a partial labelling (dict vertex->label); raises Dead(reason) or returns lab"""
    N = 1 << m
    lab = dict(lab)
    Pt = [(N >> 1) - caps[t] for t in (0, 1)]
    bud = [kappa - (Pt[1 - t] - Pt[t]) for t in (0, 1)]          # defect budget per type (Lemma 2.3)
    while True:
        for t in (0, 1):
            k = sum(1 for v, l in lab.items() if l == 'O' and par(v) == t)
            if k > caps[t]: raise Dead('O^%d overflow (%d > %d)' % (t, k, caps[t]))
        for v, l in lab.items():
            nb = nbrs(v, m)
            if l in ('F', 'G'):
                cnt = sum(1 for u in nb if lab.get(u) in (l, 'X'))
                if cnt > 2: raise Dead('%s-vertex %s has %d own-half neighbours' % (l, bits(v, m), cnt))
            if l == 'X':
                for h in ('F', 'G'):
                    if sum(1 for u in nb if lab.get(u) == h) > 1:
                        raise Dead('crossing %s has two %s-neighbours' % (bits(v, m), h))
                if any(lab.get(u) == 'X' for u in nb): raise Dead('adjacent crossings')
        for h in ('F', 'G'):
            if is_lf([v for v, l in lab.items() if l in (h, 'X')], m) is None:
                raise Dead('labelled %s part is not a linear forest' % h)
        # defect budget (saturation)
        used = [0, 0]
        for v, l in lab.items():
            if l == 'O': continue
            nb = nbrs(v, m); u = sum(1 for w in nb if w not in lab)
            if l == 'X':
                nF = sum(1 for w in nb if lab.get(w) == 'F'); nG = sum(1 for w in nb if lab.get(w) == 'G')
                pot = min(2, min(1, nF + u) + min(1, nG + u))
            else:
                pot = min(2, sum(1 for w in nb if lab.get(w) in (l, 'X')) + u)
            if pot == 0 and not allow_isolated: raise Dead('P-vertex %s would be isolated' % bits(v, m))
            used[par(v)] += 2 - pot
        for t in (0, 1):
            if used[t] > bud[t]: raise Dead('defect budget of type %d exceeded (%d > %d)' % (t, used[t], bud[t]))
        # domains of unlabelled vertices
        forced = None
        for v in range(N):
            if v in lab: continue
            dom = []
            for l in ('F', 'G'):
                nb = nbrs(v, m)
                if sum(1 for u in nb if lab.get(u) in (l, 'X')) > 2: continue
                if any(lab.get(u) == l and sum(1 for w in nbrs(u, m) if lab.get(w) in (l, 'X')) >= 2 for u in nb): continue
                if any(lab.get(u) == 'X' and sum(1 for w in nbrs(u, m) if lab.get(w) == l) >= 1 for u in nb): continue
                dom.append(l)
            if sum(1 for u, ll in lab.items() if ll == 'O' and par(u) == par(v)) < caps[par(v)]: dom.append('O')
            if not dom: raise Dead('vertex %s has no possible label' % bits(v, m))
            if len(dom) == 1: forced = (v, dom[0]); break
        if forced is None: return lab
        lab[forced[0]] = forced[1]

def final_check(m, lab, sizes, comps, mode, kappa=None):
    N = 1 << m
    F = [v for v in range(N) if lab[v] in ('F', 'X')]; G = [v for v in range(N) if lab[v] in ('G', 'X')]
    kF, kG = is_lf(F, m), is_lf(G, m)
    if kF is None or kG is None: return 'half not a linear forest'
    if sizes and (len(F), len(G)) != sizes: return 'sizes %s != %s' % ((len(F), len(G)), sizes)
    if comps and (kF, kG) != comps: return 'components %s != %s' % ((kF, kG), comps)
    k, md, acyc, adj = glue(F, G, m)
    if md > 2: return 'glued degree 3'
    if mode == 'snake' and not (acyc and k == 1): return 'glued graph not a single path (components %d, acyclic %s)' % (k, acyc)
    if mode == 'coil' and not (k == 1 and not acyc and len(adj) == sum(len(a) for a in adj.values()) // 2): return 'glued graph not a single cycle'
    if mode == 'lf' and not acyc: return 'glued graph has a cycle'
    if mode == 'lf' and kappa is not None and k != kappa: return 'glued graph has %d components, not %d' % (k, kappa)
    return None

def choose(m, lab, unl, caps, kappa, sizes, comps, mode, allow_isolated):
    """one-level lookahead: branch on the vertex with the fewest labels surviving propagation
    (ties: most labelled neighbours, then smallest label)"""
    best = None
    for v in unl:
        alive = 0
        for l in ('F', 'G', 'O'):
            if l == 'O' and sum(1 for u, ll in lab.items() if ll == 'O' and par(u) == par(v)) >= caps[par(v)]: continue
            lab2 = dict(lab); lab2[v] = l
            try:
                analyse(m, lab2, caps, kappa, sizes, comps, mode, allow_isolated); alive += 1
            except Dead:
                pass
        key = (alive, -sum(1 for u in nbrs(v, m) if u in lab), v)
        if best is None or key < best[0]: best = (key, v)
        if alive <= 1: break
    return best[1]

def tree(m, lab, caps, kappa, sizes=None, comps=None, mode='snake', depth=0, maxdepth=40, allow_isolated=False):
    try:
        lab = analyse(m, lab, caps, kappa, sizes, comps, mode, allow_isolated)
    except Dead as e:
        return [((), str(e))]
    N = 1 << m
    unl = [v for v in range(N) if v not in lab]
    if not unl:
        r = final_check(m, lab, sizes, comps, mode, kappa)
        return [((), 'SURVIVES' if r is None else r)]
    if depth >= maxdepth: return [((), 'OPEN')]
    v = choose(m, lab, unl, caps, kappa, sizes, comps, mode, allow_isolated)
    out = []
    for l in ('F', 'G', 'O'):
        if l == 'O' and sum(1 for u, ll in lab.items() if ll == 'O' and par(u) == par(v)) >= caps[par(v)]: continue
        lab2 = dict(lab); lab2[v] = l
        for p, r in tree(m, lab2, caps, kappa, sizes, comps, mode, depth + 1, maxdepth, allow_isolated):
            out.append((('%s=%s' % (bits(v, m), l),) + p, r))
    return out
