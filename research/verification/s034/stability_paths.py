"""S034 checks for Section 4 in the maximum-degree-2 case (Theorem 4.6, including snakes).

"Good" exterior vertex: r(x) = 2 and e(x) = 0 (no S-neighbour of degree <= 1).  For every component Z of S that is
a path p_0..p_(s-1) (or a cycle of length >= 6) and every eligible position t (paths: 3 <= t <= s-9), checks
  L4.3a/b/c (as in stability.py, with the new notion of good)  and
  C2: the block {z_t..z_(t+5)} has a bad vertex in U_t = U_{j=t}^{t+5} (N_T(z_j) u {y_j} u N_T(y_j))
      (for path components every eligible block is checked; a path is never a standard octagon);
  L4.5: the block meets M_b = N_S(b) u P_b for every b in U_t (P_b = S n {b + e_i + e_k : b + e_i, b + e_k in T});
      charging each block of the canonical disjoint family (cycles t = 0, 6, ...; paths t = 3, 9, ..., t <= s-9) to the
      first bad vertex of U_t gives charge(b) <= (n - r(b)) + C(r(b), 2), and the number of blocks is at most
      n sum_{r>=3}(r-2) + (n-1) sum_{r<=1}(2-r) + (n-1) #{r = 2, e > 0}, with #{r = 2, e > 0} <= 2(n-1)p;
and the weight inequalities delta(x) = r^2 - 4r + gamma_T(x) <= n(n-4) w(x), w(x) <= (delta(x) + 4)/(n-2)^2,
sum w = 2D (n >= 5), and for n >= 7
  sum_{r>=3}(r-2) <= 2n(n-4)D/(n-6),  sum_{r<=1}(2-r) <= 8(n-3)D/(n-6) + 2p,
  Lambda' <= 11[(2n^3 - 32n + 24)D/(n-6) + p(2n^2 - 2n + 1)]   (Theorem 4.6),
where p = number of path components (isolated vertices included) and Lambda' = vertices on path components plus
vertices on cycles of length >= 6 that are not standard octagons.
Data (bounded): the 15,360 labelled 14-vertex snakes of Q5 (S029 enumerator) and the 1,476 exact halves of Q5 with
max degree <= 2 (S033 enumerator); rule-defined lifts to Q7 and Q8 of pairs (snake A, largest 2-regular B of Q5
disjoint from A) for every 16th snake in list order.
"""
import sys
import numpy as np
from s034lib import components, cycle_order, is_standard_octagon, local_stats, signed_sub, parity_product, popc

LISTS = sys.argv[1]
TOL = 1e-7
fails = 0
stats = {"L4.3a": [0, 0], "L4.3b": [0, 0], "L4.3c": [0, 0], "C2": [0, 0], "L4.5": [0, 0]}
need_P = [0, 0]   # (block, b) pairs of Lemma 4.5 where B misses N_S(b), so the P_b part is needed; and all pairs
max_charge = [0, None]


def bad(msg):
    global fails
    fails += 1
    if fails <= 20:
        print("FAIL:", msg)


def path_order(comp, c, n):
    side = c[comp[0]]

    def onbrs(v):
        return [v ^ (1 << i) for i in range(n) if c[v ^ (1 << i)] == side]
    if len(comp) == 1:
        return [comp[0]], [None]
    start = next(v for v in comp if len(onbrs(v)) == 1)
    z = [start]
    prev = None
    while True:
        nx = [u for u in onbrs(z[-1]) if u != prev]
        if not nx:
            break
        prev = z[-1]
        z.append(nx[0])
    d = [None] + [(z[t] ^ z[t - 1]).bit_length() - 1 for t in range(1, len(z))]
    return z, d


def analyse(S, n, weights=True, c1=False):
    M = 1 << n
    c = [0] * M
    for v in S:
        c[v] = 1
    N = M // 2
    D = N - len(S)
    T = [v for v in range(M) if not c[v]]
    degS = {v: sum(1 for i in range(n) if c[v ^ (1 << i)]) for v in S}
    r = {x: sum(1 for i in range(n) if not c[x ^ (1 << i)]) for x in T}
    ex = {x: sum(2 - degS[x ^ (1 << i)] for i in range(n) if c[x ^ (1 << i)]) for x in T}
    good = {x: r[x] == 2 and ex[x] == 0 for x in T}

    def NT(v):
        return [v ^ (1 << i) for i in range(n) if not c[v ^ (1 << i)]]

    Mmask = {}
    NSmask = {}
    for b in T:
        m = 0
        R = [i for i in range(n) if not c[b ^ (1 << i)]]
        for i in range(n):
            if c[b ^ (1 << i)]:
                m |= 1 << (b ^ (1 << i))
        for ai, i in enumerate(R):
            for k in R[ai + 1:]:
                u = b ^ (1 << i) ^ (1 << k)
                if c[u]:
                    m |= 1 << u
        Mmask[b] = m
        NSmask[b] = sum(1 << (b ^ (1 << i)) for i in range(n) if c[b ^ (1 << i)])
    charge = {}
    nblocks = 0

    if weights:
        AT, order = signed_sub(T, n)
        lam, vec = np.linalg.eigh(AT)
        w = (vec[:, np.abs(lam) > 2 + 1e-6] ** 2).sum(axis=1)
        if abs(w.sum() - 2 * D) > 1e-6:
            bad("sum w")
        for k, x in enumerate(order):
            o, cr, e2, q, gam = local_stats(c, x, n, 2)
            delta = o * o - 4 * o + gam
            if delta != (o - 2) * (n - 2) - 4 + e2 + 2 * q or delta > n * (n - 4) * w[k] + TOL:
                bad("weight inequality / delta identity")
            if w[k] > (delta + 4) / (n - 2) ** 2 + TOL:
                bad("upper weight inequality (Lemma 4.1(b))")
    p = 0
    Lam = 0
    for comp in components(c, n, 1):
        is_cycle = all(degS[v] == 2 for v in comp)
        if is_cycle:
            if len(comp) < 6:
                continue
            z, d = cycle_order(comp, c, n)
            L = len(z)
            std = is_standard_octagon(d)
            if not std:
                Lam += L
            positions = range(L)
            get = lambda seq, i: seq[i % L]
        else:
            p += 1
            Lam += len(comp)
            z, d = path_order(comp, c, n)
            L = len(z)
            std = False
            positions = range(3, L - 8)
            get = lambda seq, i: seq[i]
        if not positions:
            continue
        ys = {}

        def y(j):
            if j not in ys:
                ys[j] = get(z, j) ^ (1 << get(d, j)) ^ (1 << get(d, j + 1))
            return ys[j]

        def Yset(j):
            return {y(j)} | set(NT(y(j)))

        def allgood(X):
            return all(good.get(x, False) for x in X)

        for t in positions:
            dm1, d0, d1, d2 = get(d, t - 1), get(d, t), get(d, t + 1), get(d, t + 2)
            zt = get(z, t)
            if allgood(NT(zt)):
                stats["L4.3a"][0] += 1
                K = [i for i in range(n) if not c[zt ^ (1 << i)]]
                E = [(a, b) for ai, a in enumerate(K) for b in K[ai + 1:] if not c[zt ^ (1 << a) ^ (1 << b)]]
                if len(E) != 1 or dm1 not in E[0] or d2 not in E[0]:
                    bad("L4.3a")
            else:
                stats["L4.3a"][1] += 1
            if allgood(Yset(t)):
                stats["L4.3b"][0] += 1
                if dm1 == d2:
                    bad("L4.3b")
            else:
                stats["L4.3b"][1] += 1
            Rt = set(NT(zt)) | set(NT(get(z, t + 2))) | Yset(t) | Yset(t + 1) | Yset(t + 2)
            if allgood(Rt):
                stats["L4.3c"][0] += 1
                if get(d, t + 4) != d0:
                    bad("L4.3c")
            else:
                stats["L4.3c"][1] += 1
            if not std:
                Ut = set()
                bmask = 0
                for j in range(t, t + 6):
                    Ut |= set(NT(get(z, j))) | Yset(j)
                    bmask |= 1 << get(z, j)
                stats["C2"][0] += 1
                if allgood(Ut):
                    bad("C2")
                    continue
                stats["L4.5"][0] += 1
                for b in Ut:
                    need_P[1] += 1
                    if not (NSmask[b] & bmask):
                        need_P[0] += 1
                    if not (Mmask[b] & bmask):
                        bad("L4.5: block misses M_b")
                canon = (t % 6 == 0 and t + 6 <= L) if is_cycle else ((t - 3) % 6 == 0)
                if canon:
                    nblocks += 1
                    b0 = min(x for x in Ut if not good[x])
                    charge[b0] = charge.get(b0, 0) + 1
    # isolated vertices are path components too
    for b, ch in charge.items():
        if ch > (n - r[b]) + r[b] * (r[b] - 1) // 2:
            bad("L4.5 charge bound")
        if ch > max_charge[0]:
            max_charge[0], max_charge[1] = ch, (n, r[b], (n - r[b]) + r[b] * (r[b] - 1) // 2)
    s3 = sum(r[x] - 2 for x in T if r[x] >= 3)
    s1 = sum(2 - r[x] for x in T if r[x] <= 1)
    cC = sum(1 for x in T if r[x] == 2 and ex[x] > 0)
    if cC > 2 * (n - 1) * p:
        bad("count of r = 2, e > 0 vertices")
    if nblocks > n * s3 + (n - 1) * s1 + (n - 1) * cC:
        bad("L4.5 block total")
    if c1:
        if s3 * (n - 6) > 2 * n * (n - 4) * D or s1 * (n - 6) > 8 * (n - 3) * D + 2 * p * (n - 6):
            bad("C1 bounds")
        rhs = 11 * ((2 * n ** 3 - 32 * n + 24) * D / (n - 6) + p * (2 * n ** 2 - 2 * n + 1))
        if Lam > rhs:
            bad("Lambda' bound")
        return D, p, Lam, s3, s1, rhs
    return None


snakes = [int(l) for l in open(f"{LISTS}/lf5_V14_k1.txt")]
for m in snakes:
    analyse([v for v in range(32) if (m >> v) & 1], 5)
print(f"Q5: all {len(snakes)} labelled 14-vertex snakes checked")
halves = [int(l) for l in open(f"{LISTS}/half5_deg2.txt")]
for m in halves:
    analyse([v for v in range(32) if (m >> v) & 1], 5)
print(f"Q5: all {len(halves)} exact halves with max degree <= 2 checked")
for key, (a, b) in stats.items():
    print(f"   {key}: hypothesis met {a} times, not met {b} times")

reg = [int(l) for l in open(f"{LISTS}/q5_2reg_all.txt")]
arr = np.array(reg, dtype=np.uint64)
pc = np.array([popc(m) for m in reg])
for k0 in stats:
    stats[k0] = [0, 0]
mx = 0
for A in snakes[::16]:
    cand = np.where((arr & np.uint64(A)) == 0)[0]
    B = reg[cand[np.argmax(pc[cand])]]
    Al = [v for v in range(32) if (A >> v) & 1]
    Bl = [v for v in range(32) if (B >> v) & 1]
    for n in (7, 8):
        S = parity_product(Al, Bl, 5, n)
        D, p, Lam, s3, s1, rhs = analyse(S, n, weights=(n == 7), c1=True)
        mx = max(mx, Lam / max(D, 1))
print(f"lifts of {len(snakes[::16])} (snake, 2-regular) pairs to Q7 and Q8 checked; largest Lambda'/D = {mx:.3f}")
for key, (a, b) in stats.items():
    print(f"   lifts {key}: hypothesis met {a} times, not met {b} times")
print(f"Lemma 4.5: {need_P[1]} (block, b) pairs checked; in {need_P[0]} of them the block misses N_S(b), so the "
      f"P_b part of M_b is needed")
print(f"largest charge of a single bad vertex: {max_charge[0]} (n, r(b), bound (n - r) + C(r,2)) = {max_charge[1]}")
print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
