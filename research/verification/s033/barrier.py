r"""S033 Theorem 2 (exact-half 8-cycle structure) and the component-blind barrier: checks on rule-defined objects.

H_n = {(w,u) in Q4 x Q_(n-4) : w in C if |u| even, w in C' if |u| odd}, C = prefix/suffix 8-cycle of Q4, C' = Q4 \ C.
For n = 4..10 (explicit objects, defined by the rule, not found by search):
  (a) H_n and its complement T_n are both induced 2-regular, every component an induced 8-cycle, |H_n| = 2^(n-1);
  (b) every exterior vertex has sigma = n-2 (r = 2), q = 1, t = 0, e = 0, K = (2,2): S009 flag A = (r,e,q,t) = (2,0,1,0);
  (c) the BHS LP (arXiv 2610.36461; constraints C1-C5 as transcribed in the S033 report, y_m = number of exterior
      vertices with m coil neighbours) at z = N = 2^(n-1), y_(n-2) = N: (C1), (C2) hold, (C4) holds with equality,
      (C3) and (C5) fail (evaluated for n = 13..40, the paper's range starts at n = 13; C6, C7 not evaluated);
      and the component-blind sub-LP {C1, C2, C4, 0 <= m <= n-1} is feasible at z* = 2N(n-1)/(2n-3) > N with the
      two-point solution y_(n-1) = (n-2)z*/(n-1), y_0 = 2N - z* - y_(n-1) (exact rationals; optimality of z* is the
      convexity argument of the report);
  (d) H_n minus one vertex (an induced subgraph with exactly two vertices of degree 1, all others of degree 2,
      2^(n-1)-1 vertices) satisfies the snake moment identities of Theorem 1 with s = 2^(n-1)-1;
  (e) Huang-square criterion: for n = 5, 6, 7 and one exterior vertex a of each orbit type, rho(D + A_Gamma) on H u {a}
      is >= n (floating point; forced by S031 Theorem 4.2 since |H u {a}| > 2^(n-1)); no exterior vertex satisfies
      sigma <= n-5 (so no isolated augmentation of Theorem 4.5' exists) and no rung has sigma = 1 (no clean ladder);
  (f) the CDI of Theorem 3 is tight: sum_T (4 - r)_+ = 2|T| = sum_H (4 - deg_H).
usage: python3 barrier.py"""
import math
from fractions import Fraction
import numpy as np
from math import comb
from s033lib import eight_cycle_half, degs, structure, exterior_profiles, popc

def comps(S, n):
    Sset = set(S); seen = set(); out = []
    for v in S:
        if v in seen: continue
        st = [v]; seen.add(v); c = []
        while st:
            u = st.pop(); c.append(u)
            for i in range(n):
                w = u ^ (1 << i)
                if w in Sset and w not in seen: seen.add(w); st.append(w)
        out.append(c)
    return out

def M_rho(H, n):
    """spectral radius of D_H + A(Gamma_H) (S031 Theorem 4.2), floating point"""
    Hs = set(H); idx = {v: k for k, v in enumerate(H)}; m = len(H)
    M = np.zeros((m, m))
    for v in H:
        M[idx[v], idx[v]] = sum(1 for i in range(n) if v ^ (1 << i) in Hs)
        for i in range(n):
            for j in range(i + 1, n):
                w = v ^ (1 << i) ^ (1 << j)
                if w in Hs and ((v ^ (1 << i) in Hs) != (v ^ (1 << j) in Hs)):
                    M[idx[v], idx[w]] = 1
    return max(abs(np.linalg.eigvals(M)))

def main():
    allok = True
    for n in range(4, 11):
        N = 1 << n
        H = eight_cycle_half(n); Hs = set(H); T = [x for x in range(N) if x not in Hs]
        dH = degs(H, n); dT = degs(T, n)
        cH = comps(H, n); cT = comps(T, n)
        ok_a = (len(H) == N // 2 and all(d == 2 for d in dH.values()) and all(d == 2 for d in dT.values())
                and all(len(c) == 8 for c in cH) and all(len(c) == 8 for c in cT))
        prof = exterior_profiles(H, n)
        types = set((v['sigma'], v['r'], v['e'], v['q'], v['t'], tuple(v['K'])) for v in prof.values())
        ok_b = types == {(n - 2, 2, 0, 1, 0, (2, 2))}
        cdi_l = sum(max(4 - v['r'], 0) for v in prof.values()); cdi_r = sum(4 - d for d in dH.values())
        ok_f = cdi_l == cdi_r == 2 * len(T)
        # (d) H minus a vertex
        Hm = H[1:]
        s, E, W, F4, p, iso = structure(Hm, n)
        profm = exterior_profiles(Hm, n)
        dm = degs(Hm, n)
        ok_d = (sorted(dm.values()).count(1) == 2 and all(d in (1, 2) for d in dm.values()) and s == N // 2 - 1
                and sum(v['sigma'] for v in profm.values()) == (n - 2) * s + 2
                and sum(v['e'] for v in profm.values()) == 2 * (n - 1)
                and sum(v['q'] for v in profm.values()) == s - 2
                and sum((v['r'] - 2) * (v['r'] - 3) - v['t'] for v in profm.values()) == (n * n - 9 * n + 12) * (N // 2 - s) + 4 - 4 * F4 + 4 * (p - 1))
        # p counts path components: H minus a vertex has exactly one path (7 vertices) and no 4-cycles
        ok_d &= p == 1 and F4 == 0
        ok_e = True; rhos = []
        if n in (5, 6, 7):
            for a in T[:2]:
                rho = M_rho(H + [a], n); rhos.append(round(rho, 4)); ok_e &= rho >= n - 1e-9
        ok_e &= all(v['sigma'] > n - 5 for v in prof.values()) and all(v['sigma'] != 1 for v in prof.values())
        print('n=%2d: (a) %s  (b) exterior type %s %s  (d) %s  (e) %s rho(H+a)=%s  (f) CDI %d = %d %s'
              % (n, ok_a, sorted(types), ok_b, ok_d, ok_e, rhos, cdi_l, cdi_r, ok_f))
        allok &= ok_a and ok_b and ok_d and ok_e and ok_f
    # (c) BHS constraints at the eight-cycle half, z = N, y_(n-2) = N (all other y_m = 0)
    print('(c) BHS LP constraints at z = N, y_(n-2) = N:')
    for n in range(13, 41):
        N = 1 << (n - 1); z = N; M = (3 * n) // 4; q = n * n - 3 * n + 3
        y = {m: 0 for m in range(n)}; y[n - 2] = N
        C1 = sum(y.values()) == 2 * N - z
        C2 = sum(m * y[m] for m in y) == (n - 2) * z
        C3 = (n - 1) * y[n - 1] + 4 * y[n - 2] - y[n - 3] <= 2 * z
        C4lhs = q * z - sum(comb(m, 2) * y[m] for m in y); C4 = C4lhs <= comb(n, 2) * N; C4eq = C4lhs == comb(n, 2) * N
        C5 = 8 * sum(m * y[m] for m in y if m <= M) >= z
        if n in (13, 20, 40):
            print('   n=%d: C1 %s, C2 %s, C3 %s (lhs %d*N vs 2N), C4 %s (equality %s), C5 %s (lhs 0 vs N/8)'
                  % (n, C1, C2, C3, ((n - 1) * y[n - 1] + 4 * y[n - 2] - y[n - 3]) // N, C4, C4eq, C5))
        allok &= C1 and C2 and C4 and C4eq and (not C3) and (not C5)
        # component-blind sub-LP: two-point solution at z* = 2N(n-1)/(2n-3)
        zs = Fraction(2 * N * (n - 1), 2 * n - 3); y1 = Fraction(n - 2, n - 1) * zs; y0 = 2 * N - zs - y1
        okLP = (y0 >= 0 and y0 + y1 == 2 * N - zs and (n - 1) * y1 == (n - 2) * zs
                and q * zs - comb(n - 1, 2) * y1 <= comb(n, 2) * N and zs > N)
        if n in (13, 20, 40):
            print('   n=%d: sub-LP {C1,C2,C4} feasible at z* = N*%s = %.5f N: %s' % (n, zs / N, float(zs / N), okLP))
        allok &= okLP
    print('ALL CHECKS PASS' if allok else 'FAILURE')

if __name__ == '__main__':
    main()
