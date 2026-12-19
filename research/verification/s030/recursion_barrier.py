"""S030 Theorem 2.8 (recursion barrier) and the per-crossing-count tables of sections 5-6 (exact arithmetic).

R is monotone in its inputs U (every test only gets easier when U grows).  Any valid input satisfies
U_m(k) >= Lambda_m(k) >= L_m(k), where L_m(k) = Lambda_m(1) - (k-1) (delete k-1 interior vertices of a longest
snake; valid for k <= ceil(Lambda_m(1)/2)) and L_m(k) = 0 otherwise.  Hence R computed from L is a lower bound for
what the recursion can ever prove, whatever exact lower-dimensional values are fed in."""
from recursion import make_recursion, capacity_ok
LAM1 = {4: 8, 5: 14, 6: 27, 7: 51, 8: 99}                 # Lambda_m(1) = s(m)+1 (literature; Q5 by hand)
EXACT5 = {1: 14, 2: 14, 3: 15, 4: 16, 5: 15, 6: 16, 7: 15, 8: 16, 9: 15, 10: 14, 11: 13, 12: 14, 13: 13, 14: 14, 15: 15, 16: 16}
def Lmin(m):
    def f(k):
        if k > (1 << (m - 1)): return None
        if m == 5: return EXACT5.get(k)
        if k <= (LAM1[m] + 1) // 2: return LAM1[m] - (k - 1)
        return k   # trivial (k isolated vertices exist for k <= 2^(m-1))
    return f
print('Recursion barrier: R_n(1) computed from the smallest admissible inputs L_{n-1}(k) (any valid upper bounds give >= this)')
for n in (6, 7, 8, 9):
    R = make_recursion(n, Lmin(n - 1))
    print('  n=%d: R_n(1) >= %d vertices, i.e. the recursion cannot prove s(%d) < %d edges; true s(%d)+1 = %s'
          % (n, R(1), n, R(1) - 1, n, {6: 27, 7: 51, 8: 99, 9: '192..241'}[n]))
print()
print('Per-crossing-count tests at the target lengths (literature inputs: U5 exact; U6(1)=27, U6(k)<=min(32,26+k);'
      ' U7(1)=51, U7(k)<=min(64,52+k); U8(1)=99, U8(k)<=128)')
U = {5: lambda k: EXACT5.get(k) if k <= 16 else None,
     6: lambda k: (27 if k == 1 else min(32, 26 + k)) if k <= 32 else None,
     7: lambda k: (51 if k == 1 else min(64, 52 + k)) if k <= 64 else None,
     8: lambda k: (99 if k == 1 else 128) if k <= 128 else None}
for n, V in ((6, 28), (7, 52), (8, 100), (9, 193)):
    from recursion import make_recursion as mk
    import recursion
    R = mk(n, U[n - 1])
    # reach into the closure: rebuild the single-direction test
    passing = []
    cmax = (V - 1) // n
    for c in range(0, cmax + 1):
        # replicate test(V,1,c) from make_recursion
        ok = False
        if c == 0: ok = U[n - 1](1) >= V
        else:
            for kF in range((c + 1) // 2, 1 + c + 1):
                kG = 1 + c - kF
                if kG < (c + 1) // 2 or abs(kF - kG) > 1: continue
                uF, uG = U[n - 1](kF), U[n - 1](kG)
                if uF is None or uG is None or uF + uG < V: continue
                if c == 1:
                    for a in range(1, uF + 1):
                        if 1 <= V - a <= uG:
                            Pn = V - 1; val = None if Pn % 2 == 0 else ((a - 1) % 2 == 0)
                            if capacity_ok(n, V, 1, c, None if val is None else ('pos1', val)): ok = True
                elif c == 2:
                    if kG != 1: continue
                    for b in range(1, uG + 1):
                        if 2 <= V - b <= uF and capacity_ok(n, V, 1, c, ('pos2', b % 2 == 1)): ok = True
                elif capacity_ok(n, V, 1, c): ok = True
        passing.append((c, ok))
    half = 1 << (n - 2)
    print('  Q%d, %d-vertex snake: min c_b <= %d; c passing all counting tests: %s; failing: %s'
          % (n, V, cmax, [c for c, ok in passing if ok], [c for c, ok in passing if not ok]))
    print('        slack sigma = %d, |O| = sigma + c, opposite-type supply ~ %d per type vs demand %d per crossing'
          % ((1 << (n - 1)) - V, ((1 << (n - 1)) - V + 1) // 2, n - 3))

print()
print('Conditional barrier (Theorem 2.8(b)): floor inputs U_{n-1}(k) = Lambda_{n-1}(1) for k <= K (and the trivial value k beyond).')
print('If Lambda_{n-1}(k) >= Lambda_{n-1}(1) for all k <= K, monotonicity of R means no valid input proves R_n(1) below the value printed.')
for n in (6, 7, 8, 9):
    lam = LAM1[n - 1]
    for K in range(1, 40):
        def Uf(k, lam=lam, n=n, K=K):
            if k > (1 << (n - 2)): return None
            return lam if k <= K else k
        val = make_recursion(n, Uf)(1)
        if val >= 2 * lam:
            print('  n=%d: floor Lambda_%d(k) >= %d for k <= %d gives R_%d(1) = %d = 2*Lambda_%d(1) (the B1 value)'
                  % (n, n - 1, lam, K, n, val, n - 1)); break
print('  Q5 check: exact Lambda_5(k) >= 14 holds for k <= 10 (S029 table), so the n=6 instance is unconditional.')
