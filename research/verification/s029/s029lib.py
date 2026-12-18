"""S029 shared library (pure Python, deterministic).  Vertices of Q_n are integers 0..2^n-1; bit i = coordinate i+1.
Edge convention throughout: snake length = edges, coil length = edges = vertices."""
from itertools import combinations, permutations, product

def nbrs(v, n): return [v ^ (1 << i) for i in range(n)]
def par(v): return bin(v).count('1') & 1
def bits(v, n): return ''.join(str((v >> i) & 1) for i in range(n))      # coordinate 1 first

def lf_struct(S, n):
    """(deg, #components, comp) if S induces a linear forest in Q_n, else None"""
    S = set(S); deg = {v: sum(1 for u in nbrs(v, n) if u in S) for v in S}
    if S and max(deg.values()) > 2: return None
    comp = {}; k = 0
    for v in S:
        if v in comp: continue
        st = [v]; comp[v] = k
        while st:
            u = st.pop()
            for w in nbrs(u, n):
                if w in S and w not in comp: comp[w] = k; st.append(w)
        k += 1
    if sum(deg.values()) // 2 != len(S) - k: return None
    return deg, k, comp

def end_vertices(H, n):
    st = lf_struct(H, n); deg = st[0]
    return sorted(v for v in H if deg[v] <= 1)

def automorphisms(n):
    out = []
    for p in permutations(range(n)):
        img = [sum(((v >> i) & 1) << p[i] for i in range(n)) for v in range(1 << n)]
        for t in range(1 << n): out.append([w ^ t for w in img])
    return out

def orbit_reps(masks, n):
    """orbit representatives (minimum mask of each orbit, sorted) of an Aut(Q_n)-closed list of bitmasks"""
    maps = automorphisms(n); marked = set(); reps = []
    for m in masks:
        if m in marked: continue
        orb = {sum(1 << mp[v] for v in range(1 << n) if m >> v & 1) for mp in maps}
        marked |= orb; reps.append(min(orb))
    return sorted(reps)

def mask_to_set(m, n): return set(v for v in range(1 << n) if m >> v & 1)

def is_snake_or_coil(S, n, mode):
    """direct test in Q_n: does S induce a path (mode 'snake') or a cycle (mode 'coil')?"""
    S = list(S); Ss = set(S)
    if not S: return False
    deg = {v: sum(1 for u in nbrs(v, n) if u in Ss) for v in S}
    if max(deg.values()) > 2: return False
    seen = {S[0]}; st = [S[0]]
    while st:
        u = st.pop()
        for w in nbrs(u, n):
            if w in Ss and w not in seen: seen.add(w); st.append(w)
    if len(seen) != len(S): return False
    e = sum(deg.values()) // 2
    return e == len(S) - 1 if mode == 'snake' else (e == len(S) and min(deg.values()) == 2)

def glue_ok(H, Hb, n, mode):
    """Projection gluing: union graph on H u Hb with the induced edges of H and of Hb (crossings X = H & Hb are
    identified) must be one path (snake) or one cycle (coil). Returns None if OK, else a reason."""
    H = set(H); Hb = set(Hb); U = H | Hb
    adj = {v: set() for v in U}
    for v in U:
        for u in nbrs(v, n):
            if u in U and ((v in H and u in H) or (v in Hb and u in Hb)): adj[v].add(u)
    bad = [v for v in U if len(adj[v]) > 2]
    if bad: return 'glued graph has degree 3 at %s' % bad
    seen = set(); comps = []
    for s in sorted(U):
        if s in seen: continue
        st = [s]; seen.add(s); nv = 0; ne = 0
        while st:
            u = st.pop(); nv += 1; ne += len(adj[u])
            for w in adj[u]:
                if w not in seen: seen.add(w); st.append(w)
        comps.append((nv, ne // 2))
    if len(comps) == 1:
        nv, ne = comps[0]
        if mode == 'snake' and ne == nv - 1: return None
        if mode == 'coil' and ne == nv: return None
    return 'glued graph is not a single %s: components (vertices,edges)=%s' % (
        'path' if mode == 'snake' else 'cycle', comps)

def completions(H, X, m, n, mode):
    """All Hb with Hb & H = X, |Hb| = m, Hb an induced LF of Q_{n}, crossings with Hb-degree <= 1 and
    H-degree <= 1, and the glued union a single path/cycle.  (Generic; validated against brute force in Q5.)"""
    H = set(H); X = list(X); Xs = set(X); res = []
    for x in X:
        if sum(1 for u in nbrs(x, n) if u in H and u not in Xs) > 1: return res
        if any(u in Xs for u in nbrs(x, n)): return res
    forb = set(); choices = []
    for x in X:
        free = [u for u in nbrs(x, n) if u not in H]
        hdeg = sum(1 for u in nbrs(x, n) if u in H)
        choices.append([(u,) for u in free] + ([()] if hdeg == 1 else []))
        forb |= set(free)
    base = [v for v in range(1 << n) if v not in H and v not in forb]
    for pick in product(*choices):
        pv = sorted(set(u for t in pick for u in t))
        if any(sum(1 for p in pv if p in nbrs(x, n)) != len(t) for x, t in zip(X, pick)): continue
        rest = m - len(X) - len(pv)
        if rest < 0 or rest > len(base): continue
        for extra in combinations(base, rest):
            Hb = Xs | set(pv) | set(extra)
            st = lf_struct(Hb, n)
            if st is None: continue
            if any(st[0][x] != len(t) for x, t in zip(X, pick)): continue
            if glue_ok(H, Hb, n, mode) is None: res.append(frozenset(Hb))
    return res

# ---------------------------------------------------------------- certificate engine (hand-style deductions)
class Refuted(Exception): pass

def deduce(H, X, pick, m, caps, n, Ok0=(), Fb0=()):
    """Sound forced-move propagation.  Known: H (one half), X = H & Hb (crossings), pick[i] = the Hb-neighbour of
    crossing X[i] (empty tuple: none), |Hb| = m, |O^t| = caps[t] where O = Q_{n} minus (H u Hb).
    Rules (each a valid deduction):
      D0  a free (non-H) neighbour of a crossing other than its pick lies in O  (crossing-cost lemma);
      D1  if O^t already has caps[t] known members, every other t-vertex outside H lies in Hb;
      D2  a vertex outside H with >= 3 neighbours already in Hb lies in O (Hb is a linear forest);
      D3  Hb minus X is drawn from the vertices outside H not known to be in O: if exactly m - |X| remain, all are in Hb.
    Contradictions: a vertex forced into both Hb and O; |O^t| > caps[t]; forced part of Hb not a linear forest;
    a crossing acquiring a second Hb-neighbour; |forced Hb| > m; fewer than m candidates.
    Returns (Fb, Ok, trace) or raises Refuted(reason)."""
    N = 1 << n; H = set(H); Xs = set(X); trace = []
    Ok = set(Ok0); Fb = set(Xs) | set(u for t in pick for u in t) | set(Fb0)
    for x, t in zip(X, pick): Ok |= set(u for u in nbrs(x, n) if u not in H and u not in t)
    for _ in range(4 * N):
        both = Ok & Fb
        if both: raise Refuted('vertex %s forced into both Hb and O' % [bits(v, n) for v in sorted(both)])
        for t in (0, 1):
            k = sum(1 for v in Ok if par(v) == t)
            if k > caps[t]: raise Refuted('O^%s would have %d > %d vertices' % ('even' if t == 0 else 'odd', k, caps[t]))
        st = lf_struct(Fb, n)
        if st is None:
            d = {v: sum(1 for u in nbrs(v, n) if u in Fb) for v in Fb}
            w = [bits(v, n) for v in sorted(Fb) if d[v] >= 3]
            raise Refuted(('forced Hb has degree >= 3 at %s' % w) if w else 'forced Hb contains a cycle')
        for x, t in zip(X, pick):
            if st[0][x] != len(t): raise Refuted('crossing %s gets a second Hb-neighbour' % bits(x, n))
        if len(Fb) > m: raise Refuted('forced Hb has %d > %d vertices' % (len(Fb), m))
        changed = False
        for t in (0, 1):
            if sum(1 for v in Ok if par(v) == t) == caps[t]:
                new = set(v for v in range(N) if par(v) == t and v not in H and v not in Ok) - Fb
                if new: Fb |= new; changed = True; trace.append('D1:O^%s full=>Hb+%d' % ('even' if t == 0 else 'odd', len(new)))
        for v in range(N):
            if v in H or v in Fb or v in Ok: continue
            if sum(1 for u in nbrs(v, n) if u in Fb) >= 3: Ok.add(v); changed = True; trace.append('D2:%s->O' % bits(v, n))
        cand = [v for v in range(N) if v not in H and v not in Ok]
        if len(cand) + len(Xs) < m: raise Refuted('only %d vertices available for |Hb|=%d' % (len(cand) + len(Xs), m))
        if len(cand) + len(Xs) == m and set(cand) - Fb:
            Fb |= set(cand); changed = True; trace.append('D3:fill')
        if not changed: return Fb, Ok, trace
    return Fb, Ok, trace

def refute_tree(H, X, pick, m, caps, n, mode, Ok0=(), Fb0=(), depth=0, maxdepth=8):
    """Case tree: propagate; if Hb is fully forced test the gluing; otherwise branch on the undecided vertex with
    most forced-Hb neighbours (ties: smallest label) being in Hb or in O.  Returns list of leaves
    (path, verdict); verdict 'SURVIVES' marks a consistent completion (should never occur in the Q6 cases)."""
    try:
        Fb, Ok, tr = deduce(H, X, pick, m, caps, n, Ok0, Fb0)
    except Refuted as e:
        return [((), str(e))]
    if len(Fb) == m:
        g = glue_ok(H, Fb, n, mode)
        if g is None and lf_struct(Fb, n) is not None: return [((), 'SURVIVES')]
        return [((), 'Hb forced = %d vertices; %s' % (m, g))]
    if depth >= maxdepth: return [((), 'OPEN')]
    N = 1 << n
    cand = [v for v in range(N) if v not in H and v not in Ok and v not in Fb]
    v = max(cand, key=lambda v: (sum(1 for u in nbrs(v, n) if u in Fb), -v))
    out = []
    for path, verdict in refute_tree(H, X, pick, m, caps, n, mode, Ok, Fb | {v}, depth + 1, maxdepth):
        out.append((('%s in Hb' % bits(v, n),) + path, verdict))
    for path, verdict in refute_tree(H, X, pick, m, caps, n, mode, Ok | {v}, Fb, depth + 1, maxdepth):
        out.append((('%s in O' % bits(v, n),) + path, verdict))
    return out
