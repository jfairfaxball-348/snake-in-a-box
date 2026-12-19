"""S034 checks for Section 4 (stability of rigidity): Lemma 4.1 (spectral weight inequality), the conditional
local lemmas 4.3 (window lemma ingredients), Theorem 4.4 (window lemma) and Theorem 4.5 (counting).

Data, all bounded (AGENTS.md S028/S032 rules):
  * every 2-regular induced subgraph of Q5 (26,237 sets, from two_reg.c);
  * rule-defined lifts to Q7 and Q8: parity products S = A x even  u  B x odd of disjoint 2-regular sets A, B of Q5,
    for every A of the Q5 list that has a long component other than a standard octagon, with B a largest 2-regular
    set disjoint from A (first in list order).  These are explicit objects built by rule from Q5 data, not a search
    in Q7 or Q8.

Checks:
  (W)  pointwise  delta(x) := r^2 - 4r + gamma_T(x) <= n(n-4) w(x),  w(x) = ||P_K e_x||^2 for the eigenspace K of A_T
       with |lambda| > 2, and sum_T w = 2D (numerical, tolerance 1e-7); delta(x) = (r-2)(n-2) - 4 + 2q(x).
  (L)  conditional lemmas, at every position t of every component of length >= 6:
       L4.3a  if N_T(z_t) is good then E(z_t) contains d_(t-1) and d_(t+2)        (P3, S side);
       L4.3b  if y_t and N_T(y_t) are good then d_(t-1) != d_(t+2)               (Lemma 2.6);
       L4.3c  if R_t is good then d_(t+4) = d_t                                   (Lemma 2.8);
       "good" = exterior degree r = 2; y_t = z_t ^ e_(d_t) ^ e_(d_(t+1)); R_t = N_T(z_t) u N_T(z_(t+2)) u
       U_{j=t}^{t+2} ({y_j} u N_T(y_j)).
  (C2) every block {z_t..z_(t+5)} of a long component that is not a standard octagon has a bad vertex in
       U_t = U_{j=t}^{t+5} (N_T(z_j) u {y_j} u N_T(y_j)).
  (C1) for n >= 7: sum_{r>=3} (r-2) <= 2n(n-4)D/(n-6) and sum_{r<=1} (2-r) <= 8(n-3)D/(n-6);
       Lambda (vertices on long non-standard components) <= 11 (8n^3 - 34n^2 + 72) D / (n-6).
Input: the directory with q5_2reg_all.txt.
"""
import sys
import numpy as np
from s034lib import components, cycle_order, is_standard_octagon, local_stats, signed_sub, parity_product, popc

LISTS = sys.argv[1]
TOL = 1e-7
fails = 0
stats = {"L4.3a": [0, 0], "L4.3b": [0, 0], "L4.3c": [0, 0], "C2": [0, 0]}


def bad(msg):
    global fails
    fails += 1
    if fails <= 20:
        print("FAIL:", msg)


def analyse(S, n, do_weights=True, do_c1=False):
    M = 1 << n
    c = [0] * M
    for v in S:
        c[v] = 1
    N = M // 2
    D = N - len(S)
    T = [v for v in range(M) if not c[v]]
    r = {x: sum(1 for i in range(n) if not c[x ^ (1 << i)]) for x in T}
    good = {x: r[x] == 2 for x in T}

    def NT(v):
        return [v ^ (1 << i) for i in range(n) if not c[v ^ (1 << i)]]

    if do_weights:
        AT, order = signed_sub(T, n)
        lam, vec = np.linalg.eigh(AT)
        big = np.abs(lam) > 2 + 1e-6
        w = (vec[:, big] ** 2).sum(axis=1)
        if abs(w.sum() - 2 * D) > 1e-6:
            bad(f"sum w != 2D (n={n})")
        for k, x in enumerate(order):
            o, cr, ek, q, gam = local_stats(c, x, n, 2)
            delta = o * o - 4 * o + gam
            if delta != (o - 2) * (n - 2) - 4 + 2 * q:
                bad("delta identity")
            if delta > n * (n - 4) * w[k] + TOL:
                bad("weight inequality")
    Lam = 0
    for comp in components(c, n, 1):
        if len(comp) < 6:
            continue
        z, d = cycle_order(comp, c, n)
        L = len(z)
        std = is_standard_octagon(d)
        if not std:
            Lam += L
        y = [z[t] ^ (1 << d[t]) ^ (1 << d[(t + 1) % L]) for t in range(L)]
        Y = [{y[t]} | set(NT(y[t])) for t in range(L)]

        def allgood(X):
            return all(good[x] for x in X)

        def Ez(v):
            K = [i for i in range(n) if not c[v ^ (1 << i)]]
            return {frozenset((a, b)) for ai, a in enumerate(K) for b in K[ai + 1:] if not c[v ^ (1 << a) ^ (1 << b)]}

        for t in range(L):
            dm1, d0, d1, d2 = d[(t - 1) % L], d[t], d[(t + 1) % L], d[(t + 2) % L]
            if allgood(NT(z[t])):
                stats["L4.3a"][0] += 1
                E = Ez(z[t])
                inE = set().union(*E) if E else set()
                if len(E) != 1 or dm1 not in inE or d2 not in inE:
                    bad("L4.3a")
            else:
                stats["L4.3a"][1] += 1
            if allgood(Y[t]):
                stats["L4.3b"][0] += 1
                if dm1 == d2:
                    bad("L4.3b")
            else:
                stats["L4.3b"][1] += 1
            Rt = set(NT(z[t])) | set(NT(z[(t + 2) % L])) | Y[t] | Y[(t + 1) % L] | Y[(t + 2) % L]
            if allgood(Rt):
                stats["L4.3c"][0] += 1
                if d[(t + 4) % L] != d0:
                    bad("L4.3c")
            else:
                stats["L4.3c"][1] += 1
            if not std:
                Ut = set()
                for j in range(t, t + 6):
                    Ut |= set(NT(z[j % L])) | Y[j % L]
                stats["C2"][0] += 1
                if allgood(Ut):
                    bad("C2: block without a bad vertex")
    if do_c1:
        s3 = sum(r[x] - 2 for x in T if r[x] >= 3)
        s1 = sum(2 - r[x] for x in T if r[x] <= 1)
        if s3 * (n - 6) > 2 * n * (n - 4) * D or s1 * (n - 6) > 8 * (n - 3) * D:
            bad("C1 bad-vertex bounds")
        if Lam * (n - 6) > 11 * (8 * n ** 3 - 34 * n ** 2 + 72) * D:
            bad("C1 Lambda bound")
        return D, Lam, s3, s1
    return None


masks = [int(l) for l in open(f"{LISTS}/q5_2reg_all.txt")]
for m in masks:
    S = [v for v in range(32) if (m >> v) & 1]
    analyse(S, 5)
print(f"Q5: all {len(masks)} 2-regular induced subgraphs: weight inequality (W) and lemmas checked")
for key, (a, b) in stats.items():
    print(f"   {key}: hypothesis met {a} times (conclusion checked), not met {b} times")

# lifts to Q7, Q8
arr = np.array(masks, dtype=np.uint64)
pc = np.array([popc(m) for m in masks])
nonstd_A = []
for idx, m in enumerate(masks):
    S = [v for v in range(32) if (m >> v) & 1]
    c = [(m >> v) & 1 for v in range(32)]
    for comp in components(c, 5, 1):
        if len(comp) >= 6:
            _, d = cycle_order(comp, c, 5)
            if not is_standard_octagon(d):
                nonstd_A.append(idx)
                break
print(f"Q5 sets with a long non-standard component: {len(nonstd_A)}")
pairs = {}
for idx in nonstd_A:
    A = masks[idx]
    ok = (arr & np.uint64(A)) == 0
    cand = np.where(ok)[0]
    best = cand[np.argmax(pc[cand])]
    key = (pc[idx], pc[best])
    pairs.setdefault(key, (A, masks[best]))
for k0 in stats:
    stats[k0] = [0, 0]
worst = None
for (sa, sb), (A, B) in sorted(pairs.items()):
    Al = [v for v in range(32) if (A >> v) & 1]
    Bl = [v for v in range(32) if (B >> v) & 1]
    for n in (7, 8):
        S = parity_product(Al, Bl, 5, n)
        D, Lam, s3, s1 = analyse(S, n, do_weights=True, do_c1=True)
        ratio = Lam / D if D else float('inf')
        if worst is None or ratio > worst[0]:
            worst = (ratio, n, sa, sb, D, Lam)
        print(f"   lift |A| = {sa}, |B| = {sb}, n = {n}: |S| = {len(S)}, D = {D}, Lambda = {Lam}, "
              f"sum_(r>=3)(r-2) = {s3}, sum_(r<=1)(2-r) = {s1}")
print(f"largest Lambda/D among the lifts: {worst[0]:.3f} (n = {worst[1]}, |A| = {worst[2]}, |B| = {worst[3]})")
for key, (a, b) in stats.items():
    print(f"   lifts {key}: hypothesis met {a} times, not met {b} times")
print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
