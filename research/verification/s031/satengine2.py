"""S031 saturation engine v2 = S030 engine (satengine.py, rules R1-R4, unchanged) plus
  R5  typed balance identity (S031 Lemma 2.2): for each type t,
          D_t := e(F'_t, O) - e(G'_{1-t}, O)  must equal  K_t := m(|F|-c-|P'^{1-t}|) - (e(F)-e(G)) + e_F(X_t) - e_G(X_{1-t}).
      Used as a pruning rule by interval arithmetic on the partial labelling (sound relaxation):
      a labelled F-vertex v of type t contributes [o_min(v), o_max(v)] to D_t, a labelled G-vertex of type 1-t contributes
      -[o_min, o_max]; an unlabelled vertex contributes [0, o_max] to D_t (type t, might be F) and [-o_max, 0] (type 1-t,
      might be G); e_F(X_t) is bounded likewise.  Dead if K_t's interval and D_t's interval are disjoint.
Requires sizes and comps (|F|,|G|), (k_F,k_G).  Everything else as in satengine.py."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's030'))
import satengine as S1
from satengine import Dead, final_check
from s030lib import nbrs, par, bits

STATS = {'balance_kills': 0}

def balance_ok(m, lab, caps, sizes, comps):
    N = 1 << m; half = N >> 1
    X = [v for v, l in lab.items() if l == 'X']; c = len(X)
    nO = [sum(1 for v, l in lab.items() if l == 'O' and par(v) == t) for t in (0, 1)]
    Ppr = [half - caps[t] - sum(1 for x in X if par(x) == t) for t in (0, 1)]   # |P'^t|
    eF = sizes[0] - comps[0]; eG = sizes[1] - comps[1]
    def omm(v):
        lo = sum(1 for u in nbrs(v, m) if lab.get(u) == 'O')
        hi = lo + sum(1 for u in nbrs(v, m) if u not in lab and nO[par(u)] < caps[par(u)])
        return lo, hi
    for t in (0, 1):
        # e_F(X_t) and e_G(X_{1-t}) intervals
        fx_lo = fx_hi = 0
        for x in X:
            if par(x) == t:
                nf = sum(1 for u in nbrs(x, m) if lab.get(u) == 'F'); un = sum(1 for u in nbrs(x, m) if u not in lab)
                fx_lo += min(1, nf); fx_hi += min(1, nf + un)
        gx_lo = gx_hi = 0
        for x in X:
            if par(x) == 1 - t:
                ng = sum(1 for u in nbrs(x, m) if lab.get(u) == 'G'); un = sum(1 for u in nbrs(x, m) if u not in lab)
                gx_lo += min(1, ng); gx_hi += min(1, ng + un)
        base = m * (sizes[0] - c - Ppr[1 - t]) - (eF - eG)
        K_lo = base + fx_lo - gx_hi; K_hi = base + fx_hi - gx_lo
        D_lo = D_hi = 0
        for v in range(N):
            l = lab.get(v)
            if l == 'X' or l == 'O': continue
            lo, hi = omm(v)
            if par(v) == t:
                if l == 'F': D_lo += lo; D_hi += hi
                elif l is None: D_hi += hi
            else:
                if l == 'G': D_lo -= hi; D_hi -= lo
                elif l is None: D_lo -= hi
        if D_hi < K_lo or D_lo > K_hi:
            return 'balance identity violated for type %d (D in [%d,%d], K in [%d,%d])' % (t, D_lo, D_hi, K_lo, K_hi)
    return None

def analyse(m, lab, caps, kappa, sizes=None, comps=None, mode='snake', allow_isolated=False):
    lab = S1.analyse(m, lab, caps, kappa, sizes, comps, mode, allow_isolated)
    r = balance_ok(m, lab, caps, sizes, comps)
    if r is not None:
        STATS['balance_kills'] += 1
        raise Dead(r)
    return lab

def choose(m, lab, unl, caps, kappa, sizes, comps, mode, allow_isolated):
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

# ---- optional seed: vertices that must be P-endpoints (own-half degree exactly 1), used for S031 Lemma 4.3 residuals
ENDS = set()
_analyse_core = analyse
def analyse(m, lab, caps, kappa, sizes=None, comps=None, mode='snake', allow_isolated=False):
    lab = _analyse_core(m, lab, caps, kappa, sizes, comps, mode, allow_isolated)
    for v in ENDS:
        l = lab.get(v)
        if l in ('F', 'G') and sum(1 for u in nbrs(v, m) if lab.get(u) in (l, 'X')) >= 2:
            raise Dead('seeded endpoint %s has two own-half neighbours' % bits(v, m))
    return lab
