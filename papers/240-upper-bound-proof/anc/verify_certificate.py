#!/usr/bin/env python3
"""Exact check of the finite inequality in "A 240-edge upper bound for snakes
in the nine-dimensional hypercube" (Proposition 5.2 and the final count).

Standard library only, integer arithmetic only. Runs in about a second.
Variable names follow the paper. Exits with an error if any check fails.
"""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb

# Coefficients of (1, r, e, q, M), where M = (r-2)(r-3) - t.
Y = (6628, -2136, -1178, -906, 136)
MOMENTS = (270, 734, 16, 240, 172)

# Antisymmetric edge weights: w(r,k) for r < k; w(k,r) = -w(r,k).
W = {(1, 2): 38, (1, 3): -234, (1, 4): -476, (1, 5): 672, (1, 7): 1578,
     (2, 3): -272, (2, 4): -544, (2, 5): -506,
     (3, 4): -272, (3, 5): -544, (3, 6): -506, (3, 7): -468, (3, 8): -800,
     (4, 5): -272, (4, 6): -544, (4, 7): -136, (4, 8): -408}

LAMBDA = (280, 272, 265, 70, 323)                 # weights of G1..G5
ALPHA = 1450                                      # weight of type A
MU = {(2, 6): 408, (3, 2): 160, (3, 9): 86, (7, 5): 33, (8, 3): 370}


def w(r, k):
    return W.get((r, k), 0) if r < k else -W.get((k, r), 0)


def cap(r, q):
    if not 4 <= r <= 6:
        return 0
    m = 9 - r if q == 0 else max(0, 8 - r - q)
    return {3: 1, 4: 2, 5: 5}.get(m, 0)


def port_bounds(r, k, h):
    """Bounds for the number of all-exterior squares on an edge (r,k)."""
    return max(0, r + k - 10), (min(h - 1, k - 1) if k > 1 else 0)


def lower(r, k, n, h, t):
    if n[k] == 0:
        return 0
    o = h - n[k]
    return max(0, t - comb(o, 2), 2*t - o*(h - 1), n[k]*max(0, r + k - 10))


def upper(r, k, n, h, t):
    if n[k] == 0:
        return 0
    return min(2*t, n[k]*(h - 1), n[k]*(k - 1), t + comb(n[k], 2))


def admissible_profiles(r):
    """All (K,e,q,t) satisfying conditions (P1)-(P5) of the paper."""
    for K in combinations_with_replacement(range(1, 10), r):
        if r == 1 and K == (1,):
            continue                                                  # (P1)
        n = Counter(K)
        h = r - n[1]
        bounds = [port_bounds(r, k, h) for k in K]
        if any(lo > hi for lo, hi in bounds):
            continue                                                  # (P4)
        lo, hi = sum(b[0] for b in bounds), sum(b[1] for b in bounds)
        for e in (0, 1):
            for t in range(comb(h, 2) + 1):
                two_q = 2*(9 - r) - e - r*(10 - r) + sum(K) - 2*t     # (P2)
                if two_q % 2 or not 0 <= two_q <= 2*max(0, 8 - r):    # (P3)
                    continue
                if not lo <= 2*t <= hi:
                    continue                                          # (P4)
                q = two_q // 2
                if r == 2:                                            # (P5)
                    if (e, q) == (0, 0) or (e, q, t) == (1, 0, 0):
                        continue
                    if (e, q, t) == (0, 1, 1) and K not in ((2, 4), (3, 3)):
                        continue
                    if (e, q, t) == (1, 0, 1) and K != (2, 3):
                        continue
                yield K, e, q, t, n, h


def gap(r, K, e, q, t, n, h):
    """220(P - cap) minus the left-hand side of the certificate."""
    A = (r, e, q, t) == (2, 0, 1, 0)
    u = (r, e, q, t) == (2, 0, 1, 1)
    z = (r, e, q, t) == (2, 1, 0, 1)
    u33 = u and K == (3, 3)
    P = (r, e, q, t) == (3, 0, 0, 0)
    hi7, hi8 = r >= 7, r >= 8
    companion = r == 2 and t == 1 and n[2] > 0 and max(K) >= 7
    G = (u33 - hi7*min(t, n[3]//2),
         z - hi8*min(t, n[2], 2*n[3]),
         2*u + z - hi7*min(2*t, n[2] + n[3] + n[4]),
         4*u33 + z - hi7*2*n[3],
         ((u or z) and n[2] > 0) - companion)
    score = sum(a*b for a, b in zip(Y, (1, r, e, q, (r - 2)*(r - 3) - t)))
    score += sum(w(r, k) for k in K)
    score -= sum(a*b for a, b in zip(LAMBDA, G)) + ALPHA*A
    for (a, b), mu in MU.items():
        if r == a:
            score -= mu*lower(a, b, n, h, t)
        if r == b:
            score += mu*upper(b, a, n, h, t)
    return 220*(P - cap(r, q)) - score


def main():
    total = 0
    print(" r  profiles  minimum gap")
    for r in range(1, 10):
        gaps = [gap(r, *p) for p in admissible_profiles(r)]
        assert min(gaps) >= 0, f"certificate fails at r={r}"
        total += len(gaps)
        print(f"{r:2d}  {len(gaps):8d}  {min(gaps):11d}")
    low = sum(a*b for a, b in zip(Y, MOMENTS)) - 2*ALPHA
    assert total == 31454 and low == 5940 and low > 2*220
    print(f"{total} profiles checked; {low} > {2*220}: contradiction verified")


if __name__ == "__main__":
    main()
