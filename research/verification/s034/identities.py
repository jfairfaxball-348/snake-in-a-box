"""S034 check of the local identity (Lemma 1.1 of the S034 report), for every k:

    gamma(x) = (own(x) - k)(n - own(x)) + e_k(x) + 2 q(x)        (x in either class, roles of S and T symmetric)

Exhaustive on all 2^16 subsets of Q4 (every vertex, k = 0..4); deterministic pseudo-random subsets of Q5 and Q6
(linear congruential generator, fixed seed), every vertex, k = 0..n.  Independent brute force: gamma, e_k and q
are counted directly from their definitions in s034lib.local_stats; no algebra is shared with the proof.
"""
from s034lib import local_stats

fails = 0
checked = 0


def check_set(mask, n):
    global fails, checked
    M = 1 << n
    c = [(mask >> v) & 1 for v in range(M)]
    for x in range(M):
        for k in range(n + 1):
            o, cr, ek, q, gam = local_stats(c, x, n, k)
            checked += 1
            if gam != (o - k) * (n - o) + ek + 2 * q:
                fails += 1


for mask in range(1 << 16):
    c = [(mask >> v) & 1 for v in range(16)]
    for x in range(16):
        o, cr, e2, q, gam = local_stats(c, x, 4, 2)
        checked += 1
        if gam != (o - 2) * (4 - o) + e2 + 2 * q:
            fails += 1
        # the k-dependence is e_k - e_2 = (k - 2) * cross; check k = 0, 4 directly as well
        for k in (0, 4):
            o2, cr2, ek, q2, g2 = local_stats(c, x, 4, k)
            checked += 1
            if g2 != (o2 - k) * (4 - o2) + ek + 2 * q2:
                fails += 1
print(f"Q4: all 65536 subsets, every vertex, k in {{0,2,4}}: checked {checked}, failures {fails}")

state = 123456789


def lcg():
    global state
    state = (6364136223846793005 * state + 1442695040888963407) % (1 << 64)
    return state >> 11


for n, trials in ((5, 1500), (6, 400)):
    before = checked
    for _ in range(trials):
        dens = (lcg() % 7 + 1) / 8.0
        mask = 0
        for v in range(1 << n):
            if (lcg() % 1000) < 1000 * dens:
                mask |= 1 << v
        check_set(mask, n)
    print(f"Q{n}: {trials} pseudo-random subsets (densities 1/8..7/8), every vertex, k = 0..{n}: "
          f"checked {checked - before}, failures {fails}")

print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
