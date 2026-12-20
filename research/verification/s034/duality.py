"""S034 checks for Theorem 1.3 (degree duality) and its ingredients.

(a) All exact halves with max degree <= 2 of Q5 (the 1,476 sets through vertex 0, from the S033 enumerator) and all
    2-regular exact halves of Q6 (195 through vertex 0): spec(A_T) = -spec(A_S) (numerical, tolerance 1e-7);
    pointwise  r^2 + gamma_T(x) <= c * r(x)  with c = ||A_S||^2 (the diagonal of A_T^4 <= c A_T^2); and the
    derived local inequality (r-2)(n-r) + e(x) + 2q(x) <= r(c - r).  Max complement degree per component type.
(b) Rule-defined k-regular exact halves (parity products of exact splits of a small cube) for n up to 9:
    k = 1 (Q1 split), 2 (square and octagon halves), 3 (Q3 split of Q4; C x Q1 split of Q5), 4 (Q4 split of Q5):
    T is k-regular, the spectrum relation holds, and the hypothesis n > (k+1)(c-k) of Theorem 1.3 is reported.
Inputs: list files written by ../s033/exact_half (argument: directory holding half5_deg2.txt, half6_2reg.txt).
"""
import sys
import numpy as np
from collections import defaultdict
from s034lib import signed_sub, local_stats, components, parity_product, popc

LISTS = sys.argv[1]
TOL = 1e-7
fails = 0


def analyse(mask_list, n, label, k=2):
    global fails
    M = 1 << n
    hist = defaultdict(lambda: [0, 0])
    worst_slack = None
    for c in mask_list:
        S = [v for v in range(M) if c[v]]
        T = [v for v in range(M) if not c[v]]
        AS, _ = signed_sub(S, n)
        AT, _ = signed_sub(T, n)
        eS = np.sort(np.linalg.eigvalsh(AS))
        eT = np.sort(np.linalg.eigvalsh(AT))
        if np.max(np.abs(eT + eS[::-1])) > TOL:
            fails += 1
        cnorm = max(abs(eS[0]), abs(eS[-1])) ** 2
        for x in T:
            o, cr, ek, q, gam = local_stats(c, x, n, k)
            if o * o + gam > cnorm * o + TOL:
                fails += 1
            lhs = (o - k) * (n - o) + ek + 2 * q
            if lhs > o * (cnorm - o) + TOL:
                fails += 1
            sl = o * (cnorm - o) - lhs
            worst_slack = sl if worst_slack is None else min(worst_slack, sl)
        comps = components(c, n, 1)
        key = []
        for comp in comps:
            cyc = all(sum(1 for i in range(n) if c[v ^ (1 << i)]) == 2 for v in comp)
            key.append((len(comp), 'c' if cyc else 'p'))
        key = ' '.join(f"{a}{b}" for a, b in sorted(key, reverse=True))
        dT = max(sum(1 for i in range(n) if not c[x ^ (1 << i)]) for x in T)
        hist[key][0] += 1
        hist[key][1] = max(hist[key][1], dT)
    print(f"{label}: {len(mask_list)} sets; minimum slack of the local inequality = {worst_slack:.6f}")
    for key, (cnt, dT) in sorted(hist.items(), key=lambda kv: -kv[1][0]):
        print(f"   [{key}] : {cnt} sets, max complement degree {dT}")


def read(fn, n):
    out = []
    with open(fn) as f:
        for line in f:
            m = int(line)
            out.append([(m >> v) & 1 for v in range(1 << n)])
    return out


q5 = read(f"{LISTS}/half5_deg2.txt", 5)
analyse(q5, 5, "Q5 exact halves with max degree <= 2 (through vertex 0)")
q6 = read(f"{LISTS}/half6_2reg.txt", 6)
analyse(q6, 6, "Q6 2-regular exact halves (through vertex 0)")

# (b) rule-defined k-regular exact halves
Q4C = [0b0000, 0b0001, 0b0011, 0b0111, 0b1111, 0b1110, 0b1100, 0b1000]
Q4Cp = [w for w in range(16) if w not in Q4C]
splits = {
    "k=1 edge split of Q2 (Q1 x 0 | Q1 x 1)": (2, [0, 1], [2, 3], 1),
    "k=2 square split of Q2 x Q1 (Q2 x 0 | Q2 x 1)": (3, [0, 1, 2, 3], [4, 5, 6, 7], 2),
    "k=2 octagon split (C | C') of Q4": (4, Q4C, Q4Cp, 2),
    "k=3 Q3 split of Q4": (4, list(range(8)), list(range(8, 16)), 3),
    "k=3 C x Q1 split of Q5": (5, Q4C + [w | 16 for w in Q4C], Q4Cp + [w | 16 for w in Q4Cp], 3),
    "k=4 Q4 split of Q5": (5, list(range(16)), list(range(16, 32)), 4),
}
print("rule-defined k-regular exact halves (parity products), n up to 9:")
for name, (m, A, B, k) in splits.items():
    for n in range(m, 10):
        if n == m:
            S = A
        else:
            S = parity_product(A, B, m, n)
        M = 1 << n
        c = [0] * M
        for v in S:
            c[v] = 1
        T = [v for v in range(M) if not c[v]]
        dS = {sum(1 for i in range(n) if c[v ^ (1 << i)]) for v in S}
        dT = {sum(1 for i in range(n) if not c[x ^ (1 << i)]) for x in T}
        AS, _ = signed_sub(S, n)
        AT, _ = signed_sub(T, n)
        eS = np.sort(np.linalg.eigvalsh(AS))
        eT = np.sort(np.linalg.eigvalsh(AT))
        cn = max(abs(eS[0]), abs(eS[-1])) ** 2
        ok = len(S) == M // 2 and dS == {k} and dT == {k}
        spec_ok = (np.max(np.abs(eT + eS[::-1])) < TOL) if cn < n - TOL else True
        if not ok or not spec_ok:
            fails += 1
        if n in (m, 9) or n == m + 1:
            hyp = n > (k + 1) * (cn - k) and cn < n
            print(f"   {name}, n = {n}: |S| = {len(S)}, deg S = {dS}, deg T = {dT}, ||A_S||^2 = {cn:.4f}, "
                  f"Theorem 1.3 hypothesis n > (k+1)(c-k): {hyp}")

print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
