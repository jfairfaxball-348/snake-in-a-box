"""S034 evidence for the sharing barrier and Conjecture 5.2 (Section 5).  Evidence only, not a proof of anything.

For the rule-defined parity-product lifts to Q7 and Q8 used in stability.py (S = A x even u B x odd, A a 2-regular set of
Q5 with a long non-standard component, B a largest 2-regular set of Q5 disjoint from A; one pair per size type), and
for every block B_t = {z_t..z_(t+5)} (every t) of every long non-standard component, it reports
  * W(B_t) = sum of the spectral weights w(b) over b in U_t  (Lemma 4.1 alone guarantees only (n-6)/(n(n-4)));
  * V(B_t) = sum over b in U_t of w(b)/f(r(b)), f(r) = (n - r) + C(r, 2)  (the quantity of Conjecture 5.2; Lemma 4.1
    alone guarantees only (n-6)/(n^2(n-4)));
  * E(B_t) = sum over b in U_t of |r(b) - 2|  (local excess);
  * mult(b) = number of t with b in U_t;  sum_b w(b) mult(b)  against  2D.
Bounded: 9 explicit sets in each of Q7 and Q8.
Part (a) first computes, by complete enumeration of stated finite lists in Q5, the constants of Conjecture 5.1 there:
  max Lambda/D over all 26,237 2-regular sets of Q5 (D > 0), max Lambda'/(D + p) over the 15,360 labelled 14-vertex snakes
  and the 1,476 exact halves with max degree <= 2, and the number of disjoint pairs of 14-coils (Section 5.2).
Input: the directory with q5_2reg_all.txt, lf5_V14_k1.txt and half5_deg2.txt.
"""
from fractions import Fraction
import sys
import numpy as np
from s034lib import components, cycle_order, is_standard_octagon, signed_sub, parity_product, popc

LISTS = sys.argv[1]
masks = [int(l) for l in open(f"{LISTS}/q5_2reg_all.txt")]
arr = np.array(masks, dtype=np.uint64)
pc = np.array([popc(m) for m in masks])


def study(S, n):
    M = 1 << n
    c = [0] * M
    for v in S:
        c[v] = 1
    D = M // 2 - len(S)
    T = [v for v in range(M) if not c[v]]
    r = {x: sum(1 for i in range(n) if not c[x ^ (1 << i)]) for x in T}

    def NT(v):
        return [v ^ (1 << i) for i in range(n) if not c[v ^ (1 << i)]]
    AT, order = signed_sub(T, n)
    lam, vec = np.linalg.eigh(AT)
    wv = (vec[:, np.abs(lam) > 2 + 1e-6] ** 2).sum(axis=1)
    w = {x: wv[k] for k, x in enumerate(order)}
    WB, EB, VB, mult = [], [], [], {}
    f = lambda rr: (n - rr) + rr * (rr - 1) // 2
    for comp in components(c, n, 1):
        if len(comp) < 6:
            continue
        z, d = cycle_order(comp, c, n)
        L = len(z)
        if is_standard_octagon(d):
            continue
        y = [z[t] ^ (1 << d[t]) ^ (1 << d[(t + 1) % L]) for t in range(L)]
        for t in range(L):
            U = set()
            for j in range(t, t + 6):
                U |= set(NT(z[j % L])) | {y[j % L]} | set(NT(y[j % L]))
            WB.append(sum(w[b] for b in U))
            VB.append(sum(w[b] / f(r[b]) for b in U))
            EB.append(sum(abs(r[b] - 2) for b in U))
            for b in U:
                mult[b] = mult.get(b, 0) + 1
    return D, len(WB), min(WB), min(EB), max(mult.values()), sum(w[b] * mult[b] for b in mult), min(VB)




def lam_prime(m, n=5):
    c = [(m >> v) & 1 for v in range(1 << n)]
    lam, p = 0, 0
    for comp in components(c, n, 1):
        deg = [sum(1 for i in range(n) if c[v ^ (1 << i)]) for v in comp]
        if all(x == 2 for x in deg):
            if len(comp) >= 6 and not is_standard_octagon(cycle_order(comp, c, n)[1]):
                lam += len(comp)
        else:
            p += 1
            lam += len(comp)
    return lam, p


best, arg = Fraction(0), {}
for m in masks:
    D = 16 - popc(m)
    if D <= 0:
        continue
    lam, p = lam_prime(m)
    rat = Fraction(lam, D)
    if rat > best:
        best, arg = rat, {}
    if rat == best:
        arg[popc(m)] = arg.get(popc(m), 0) + 1
print(f"(a) Q5, all 2-regular sets with D > 0: max Lambda/D = {best}, attained by {arg} sets (size: count)")
coils = [m for m in masks if popc(m) == 14 and len(components([(m >> v) & 1 for v in range(32)], 5, 1)) == 1]
pairs = sum(1 for i, a in enumerate(coils) for b in coils[i + 1:] if a & b == 0)
print(f"    14-vertex 2-regular sets of Q5: {sum(1 for m in masks if popc(m) == 14)}, of which 14-coils: {len(coils)}; "
      f"unordered disjoint pairs of 14-coils: {pairs}")
best2, who = Fraction(0), None
for name in ("lf5_V14_k1.txt", "half5_deg2.txt"):
    for m in (int(l) for l in open(f"{LISTS}/{name}")):
        lam, p = lam_prime(m)
        D = 16 - popc(m)
        if D + p == 0:
            continue
        rat = Fraction(lam, D + p)
        if rat > best2:
            best2, who = rat, (name, popc(m), D, p, lam)
print(f"    Q5, all 14-vertex snakes and all Delta <= 2 exact halves: max Lambda'/(D + p) = {best2} at "
      f"(list, |S|, D, p, Lambda') = {who}")
print()
print("(b) parity-product lifts: spectral weight near non-standard blocks")
seen = set()
print(" n | |A| |B| |  D | blocks | blocks/D | min W(B) | min E(B) | max mult | sum w*mult / 2D | pointwise floor | min V(B)")
for idx, m in enumerate(masks):
    c5 = [(m >> v) & 1 for v in range(32)]
    if not any(len(cp) >= 6 and not is_standard_octagon(cycle_order(cp, c5, 5)[1]) for cp in components(c5, 5, 1)):
        continue
    cand = np.where((arr & np.uint64(m)) == 0)[0]
    best = masks[cand[np.argmax(pc[cand])]]
    key = (popc(m), popc(best))
    if key in seen:
        continue
    seen.add(key)
    A = [v for v in range(32) if (m >> v) & 1]
    B = [v for v in range(32) if (best >> v) & 1]
    for n in (7, 8):
        D, nb, mW, mE, mm, tot, mV = study(parity_product(A, B, 5, n), n)
        print(f"{n:2d} | {key[0]:3d} {key[1]:3d} | {D:2d} | {nb:6d} | {nb / D:8.2f} | {mW:8.3f} | {mE:8d} | {mm:8d} | "
              f"{tot / (2 * D):15.2f} | {(n - 6) / (n * (n - 4)):15.4f} | {mV:8.4f}")
print("done (evidence only; no assertion)")
