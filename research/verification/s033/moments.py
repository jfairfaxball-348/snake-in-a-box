"""S033 Theorem 1 (general-n moment identities): exhaustive checks.

For an arbitrary vertex set S of Q_n, with T = complement, s = |S|, E = induced edges, W = sum_S C(deg,2) (cherries),
F4 = squares inside S, F_j = squares with j corners in S (F2 split adjacent/opposite), and for x in T:
sigma = S-degree, r = n - sigma, t = all-T squares at x, q = three-S squares with sole T corner x,
e = sum over S-neighbours u of (2 - deg_S u), K = exterior degrees of the exterior neighbours of x:

 (G1) sum_T sigma = n s - 2E
 (G2) sum_T C(sigma,2) = 2 F2opp + F3 ,  W = F3 + 4 F4
 (G3) sum_T t = 4 F0 ,  sum_T C(r,2) = 4 F0 + F1
 (G4) F2adj = (n-1)E - 2F3 - 4F4 ;  F1 + 2F2adj + 2F2opp + 3F3 + 4F4 = s C(n,2) ;  sum_j F_j = C(n,2) 2^(n-2)
 (G5) sum_T C(sigma,2) = n(n-1)s - n(n-1)2^(n-2) + 2F0 - 2(n-1)E + W - 2F4
 (G6) sum_T [(r-2)(r-3) - t] = 2^(n-1)(n^2-9n+12) - s(n^2-9n+6) + 2W - 4F4 - 8E
 (G7) sum_T e = sum_S (2 - deg)(n - deg)
 (G8) sum_T q = F3
 (L)  local identity at every x in T: 2q = sum(K) - r(n+1-r) + 2 sigma - e - 2t
Checked on every subset of Q3 and Q4, and (L) plus the snake/coil/LF closed forms on every 14-vertex snake of Q5
(S029 list) and on the rule-defined exact-half 8-cycle sets of Q4..Q7.

Closed forms (Delta(S) <= 2 with p path components of >= 2 vertices, i isolated vertices, F4 4-cycle components):
  E = s - p - i, W = s - 2p - i, and sum_T M = (n^2-9n+12)(2^(n-1)-s) + 4p + 6i - 4F4.
usage: python3 moments.py LISTDIR"""
import sys
from math import comb
from s033lib import (structure, square_occupancy, exterior_profiles, degs, eight_cycle_half, load_masks,
                     mask_to_list)

def check_set(S, n, local=True):
    s, E, W, F4, p, iso = structure(S, n)
    F = square_occupancy(S, n)
    prof = exterior_profiles(S, n)
    d = degs(S, n)
    sig = sum(v['sigma'] for v in prof.values())
    c2s = sum(comb(v['sigma'], 2) for v in prof.values())
    c2r = sum(comb(v['r'], 2) for v in prof.values())
    tt = sum(v['t'] for v in prof.values())
    qq = sum(v['q'] for v in prof.values())
    ee = sum(v['e'] for v in prof.values())
    MM = sum((v['r'] - 2) * (v['r'] - 3) - v['t'] for v in prof.values())
    N2 = comb(n, 2) * (1 << (n - 2))
    ok = True
    ok &= sig == n * s - 2 * E                                                       # G1
    ok &= c2s == 2 * F['2opp'] + F[3] and W == F[3] + 4 * F[4]                      # G2
    ok &= tt == 4 * F[0] and c2r == 4 * F[0] + F[1]                                  # G3
    ok &= F['2adj'] == (n - 1) * E - 2 * F[3] - 4 * F[4]                            # G4
    ok &= F[1] + 2 * F['2adj'] + 2 * F['2opp'] + 3 * F[3] + 4 * F[4] == s * comb(n, 2)
    ok &= sum(F.values()) == N2
    ok &= F[4] == F4
    ok &= c2s == n * (n - 1) * s - n * (n - 1) * (1 << (n - 2)) + 2 * F[0] - 2 * (n - 1) * E + W - 2 * F4   # G5
    ok &= MM == (1 << (n - 1)) * (n * n - 9 * n + 12) - s * (n * n - 9 * n + 6) + 2 * W - 4 * F4 - 8 * E      # G6
    ok &= ee == sum((2 - d[v]) * (n - d[v]) for v in S)                             # G7
    ok &= qq == F[3]                                                                 # G8
    if local:
        for x, v in prof.items():
            ok &= 2 * v['q'] == sum(v['K']) - v['r'] * (n + 1 - v['r']) + 2 * v['sigma'] - v['e'] - 2 * v['t']
    return ok, (s, E, W, F4, p, iso, MM, F[0])

def main():
    listdir = sys.argv[1]
    allok = True
    for n in (3, 4):
        N = 1 << n; bad = 0
        for mask in range(1 << N):
            S = [v for v in range(N) if (mask >> v) & 1]
            ok, _ = check_set(S, n, local=True)
            bad += not ok
        print('(G1)-(G8) and (L) on all %d subsets of Q%d: %d failures' % (1 << N, n, bad))
        allok &= bad == 0
    # closed form for Delta <= 2 on all Delta<=2 subsets of Q4
    n = 4; N = 16; bad = 0; cnt = 0
    for mask in range(1 << N):
        S = [v for v in range(N) if (mask >> v) & 1]
        if max(degs(S, n).values(), default=0) > 2: continue
        cnt += 1
        ok, (s, E, W, F4, p, iso, MM, F0) = check_set(S, n, local=False)
        F4comp = F4   # in a Delta<=2 set every square inside S is a 4-cycle component
        ok &= E == s - p - iso - 0 and W == s - 2 * p - iso
        ok &= MM == (n * n - 9 * n + 12) * ((1 << (n - 1)) - s) + 4 * p + 6 * iso - 4 * F4comp
        bad += not ok
    print('closed forms E = s-p-i, W = s-2p-i, sum M = (n^2-9n+12)(2^(n-1)-s)+4p+6i-4F4 on all %d Delta<=2 subsets of Q4: %d failures' % (cnt, bad))
    allok &= bad == 0
    # Q5 snakes (S029 list)
    masks = load_masks(listdir + '/lf5_V14_k1.txt')
    n = 5; N = 32; bad = 0
    for mk in masks:
        S = mask_to_list(mk, N)
        ok, (s, E, W, F4, p, iso, MM, F0) = check_set(S, n)
        ok &= (s, E, W, F4, p, iso) == (14, 13, 12, 0, 1, 0)
        ok &= MM == (n * n - 9 * n + 12) * (16 - 14) + 4
        bad += not ok
    print('all identities + snake closed forms on the %d 14-vertex snakes of Q5: %d failures' % (len(masks), bad))
    allok &= bad == 0 and len(masks) == 15360
    # rule-defined exact-half 8-cycle sets
    for n in (4, 5, 6, 7):
        H = eight_cycle_half(n)
        ok, (s, E, W, F4, p, iso, MM, F0) = check_set(H, n)
        prof = exterior_profiles(H, n)
        sigmas = sorted(set(v['sigma'] for v in prof.values()))
        ts = sorted(set(v['t'] for v in prof.values()))
        qs = sorted(set(v['q'] for v in prof.values()))
        print('eight-cycle half of Q%d: |H|=%d E=%d (2-regular: %s) F0=%d sum M=%d; exterior sigma values %s, t values %s, q values %s; identities %s'
              % (n, s, E, E == s and all(x == 2 for x in degs(H, n).values()), F0, MM, sigmas, ts, qs, ok))
        allok &= ok and s == (1 << (n - 1)) and sigmas == [n - 2] and ts == [0] and MM == 0
    print('ALL CHECKS PASS' if allok else 'FAILURE')

if __name__ == '__main__':
    main()
