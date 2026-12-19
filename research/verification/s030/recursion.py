"""S030 Theorem 2.6: the projection recursion R_n(k) for induced linear forests (exact integer arithmetic only).

U[m][k] is an upper bound for Lambda_m(k) (max vertices of an induced LF of Q_m with exactly k components;
-inf = None if no such LF).  R_n(k) is the largest V passing the direction test below in every coordinate,
i.e. such that V - k is a sum of n values c_1..c_n each passing test(n,V,k,c).  Every test is a proved
necessary condition (S030 Lemmas 2.1-2.5):
  c = 0      : V <= U[n-1][k]
  c >= 1     : some split k_F + k_G = k + c with |k_F - k_G| <= k and min(k_F,k_G) >= ceil(c/2), V <= U(k_F)+U(k_G);
               c <= floor((V+k)/3) (word fact, each component separately);
               type capacity: P has V-c vertices and k components, |P^0 - P^1| <= k, |P^t| <= 2^(n-2);
               crossing cost: each crossing needs >= n-3 opposite-type O-neighbours; bipartite incidence between
               the c_t crossings of type t and O^(1-t) has no K_{2,3} / K_{3,2} (Lemma 2.5(a)): pair counting on both sides.
  k = 1 only : position parity (Lemma 2.4) for c = 1 (type of x fixed by |F|) and c = 2 (x,y same type iff |G| odd)."""
from functools import lru_cache
NEG = None

def huang(m): return 1 << (m - 1) if m >= 4 else {1: 2, 2: 3, 3: 5}[m]  # Q1..Q3 exact maxima over all k

def C2(t): return t * (t - 1) // 2

def incidence_ok(ct, m, r, deg_cap):
    """can ct same-type crossings each have >= r neighbours in a set of m opposite-type vertices (pair-counting)?"""
    if ct == 0: return True
    if r <= 0: return True
    if m < r: return False
    D = r * ct; cap = min(deg_cap, ct)
    if D > m * cap: return False
    q, rem = divmod(D, m)
    if (m - rem) * C2(q) + rem * C2(q + 1) > 2 * C2(ct): return False   # pairs of crossings share <= 2 O-vertices
    if ct * C2(r) > 2 * C2(m): return False                           # pairs of O-vertices share <= 2 crossings
    return True

def capacity_ok(n, V, k, c, types=None):
    """type capacity and crossing cost; types = optional constraint on crossing types:
       ('pos1', tx_rel_majority) or ('pos2', same_type_bool)"""
    half = 1 << (n - 2); Pn = V - c
    if Pn > 2 * half: return False
    r = n - 3; degcap = n - 1
    for p0 in range(0, Pn + 1):
        p1 = Pn - p0
        if abs(p0 - p1) > k or p0 > half or p1 > half: continue
        O = (half - p0, half - p1)          # O^0, O^1
        for c0 in range(0, c + 1):
            c1 = c - c0
            if types is not None:
                kind, val = types
                if kind == 'pos1':           # single crossing: val = True if x has the majority type of P
                    if p0 == p1: pass
                    else:
                        maj = 0 if p0 > p1 else 1
                        tx = 0 if c0 == 1 else 1
                        if (tx == maj) != val: continue
                if kind == 'pos2':
                    same = (c0 in (0, 2))
                    if same != val: continue
            if incidence_ok(c0, O[1], r, degcap) and incidence_ok(c1, O[0], r, degcap):
                return True
    return False

def make_recursion(n, Uprev):
    """Uprev(k) -> upper bound for Lambda_{n-1}(k) or None.  Returns function giving R_n(k)."""
    def U(kk):
        return Uprev(kk) if kk >= 1 else 0
    def test(V, k, c):
        if c == 0:
            u = U(k); return u is not None and V <= u
        if c > (V + k) // 3: return False
        ok = False
        for kF in range((c + 1) // 2, k + c + 1):
            kG = k + c - kF
            if kG < (c + 1) // 2 or abs(kF - kG) > k: continue
            uF, uG = U(kF), U(kG)
            if uF is None or uG is None or uF + uG < V: continue
            if k == 1 and c == 1:
                # |F| = a, |G| = V - a; x at position a-1 of P (V-1 vertices)
                for a in range(1, uF + 1):
                    if V - a < 1 or V - a > uG: continue
                    Pn = V - 1
                    val = None if Pn % 2 == 0 else ((a - 1) % 2 == 0)
                    if capacity_ok(n, V, k, c, None if val is None else ('pos1', val)):
                        return True
                continue
            if k == 1 and c == 2:
                # G = middle segment (k_G = 1); F = two end segments (k_F = 2)
                if kG != 1: continue
                for b in range(1, uG + 1):
                    if V - b < 2 or V - b > uF: continue
                    if capacity_ok(n, V, k, c, ('pos2', b % 2 == 1)):
                        return True
                continue
            if capacity_ok(n, V, k, c): return True
        return ok
    def passes(V, k):
        E = V - k
        cmax = min(E, (V + k) // 3)
        good = [c for c in range(0, cmax + 1) if test(V, k, c)]
        # is E a sum of n elements of good?
        reach = {0}
        for _ in range(n):
            reach = {s + g for s in reach for g in good if s + g <= E}
        return E in reach
    @lru_cache(maxsize=None)
    def R(k):
        top = 1 << n
        best = None
        for V in range(k, min(top, 1 << (n - 1) if n >= 4 else top) + 1):
            if passes(V, k): best = V
        return best
    R.passes = passes
    return R

if __name__ == '__main__':
    import sys
    KMAX = 8
    exact5 = {1: 14, 2: 14, 3: 15, 4: 16, 5: 15, 6: 16, 7: 15, 8: 16, 9: 15, 10: 14, 11: 13, 12: 14, 13: 13, 14: 14, 15: 15, 16: 16}
    exact4 = {1: 8, 2: 8, 3: 8, 4: 8, 5: 7, 6: 6, 7: 7, 8: 8}
    exact3 = {1: 5, 2: 4, 3: 3, 4: 4}
    def cap(m, k):
        if k > (1 << (m - 1)): return None
        return huang(m)
    print('S030 projection recursion R_n(k) (vertices).  Columns k = 1..%d.' % KMAX)
    print('Literature / earlier values for comparison: Lambda4 = 8 (k<=4); Lambda5 = 14,14,15,16,15,16,15,16 (S029, computer-assisted;'
          ' k<=3 by hand in S030); Lambda6(1) = 27, Lambda7(1) = 51, Lambda8(1) = 99 (exhaustive literature);'
          ' snakepit maxima (Orland et al. App. D): 26 edges in Q6, 52 edges in Q7 (k_min 1 and 4).')
    for label, seeds in [
        ('A: Huang only from Q4 (U_4 = 8; U_3 exact)', {3: exact3, 4: {k: 8 for k in range(1, 9)}}),
        ('B: exact Q4 and Q5 tables as input to Q5->Q6; then recursion', {3: exact3, 4: exact4, 5: exact5}),
        ('C: literature seeds: Q6 U(1)=27, U(k)<=min(32,26+k); Q7 U(1)=51, U(k)<=min(64,52+k); Q8 U(1)=99', None)]:
        print('\n' + label)
        U = {}
        def mkU(m):
            d = U.get(m, {})
            return lambda k: d.get(k, cap(m, k)) if k <= (1 << (m - 1)) else None
        if seeds is not None:
            for m, d in seeds.items(): U[m] = dict(d)
            start = max(seeds) + 1
        else:
            U[5] = dict(exact5)
            U[6] = {k: min(32, 26 + k) for k in range(1, 33)}; U[6][1] = 27
            U[7] = {k: min(64, 52 + k) for k in range(1, 65)}; U[7][1] = 51
            U[8] = {1: 99}
            start = 6
        for n in range(start, 10):
            R = make_recursion(n, mkU(n - 1))
            row = [R(k) for k in range(1, KMAX + 1)]
            print('  R_%d(k) = %s   (Huang 2^(n-1) = %d)' % (n, row, 1 << (n - 1)))
            if seeds is not None:
                U[n] = {k: R(k) for k in range(1, KMAX + 1)}
            sys.stdout.flush()
