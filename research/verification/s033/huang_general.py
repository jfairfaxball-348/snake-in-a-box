"""S033 Theorem 4 (weighted isolated augmentation for general n): checks.

Claim (proved by hand in the S033 report, section 4): let S be a snake of Q_n, n >= 6, and A a set of exterior
vertices with (i') sigma(a) <= n-5, (ii) d(a,a') >= 3, (iii) S-neighbours of distinct elements of A at path
distance >= 3.  With weights 1 on S and n-5 on A, every row ratio (M w)_v / w_v of M = D_H + A(Gamma_H), H = S u A,
is <= n-1 < n.  Hence rho(M) < n and |S| + |A| <= 2^(n-1) (S031 Theorem 4.2).
Check: every 8th 14-vertex snake of Q5, placed in the face x_6 = ... = x_n = 0 of Q_n (n = 7..10):
  - every single exterior vertex a of the face with sigma(a) <= n-5;
  - a greedy family A (exterior face vertices in index order, kept when (i'), (ii), (iii) hold).
Exact integer comparison (M w)_v < n w_v.  Also reports the largest ratio seen and, as a sharpness probe, the
largest ratio for single additions with sigma = n-4 (not covered by the claim).
usage: python3 huang_general.py LISTDIR"""
import sys
from fractions import Fraction
from s033lib import load_masks, mask_to_list, degs

def rows(H, n, w):
    Hs = set(H); out = {}
    for v in H:
        deg = sum(1 for i in range(n) if v ^ (1 << i) in Hs)
        tot = deg * w[v]
        for i in range(n):
            for j in range(i + 1, n):
                x = v ^ (1 << i) ^ (1 << j)
                if x in Hs and ((v ^ (1 << i) in Hs) != (v ^ (1 << j) in Hs)):
                    tot += w[x]
        out[v] = tot
    return out

def path_order(S, n):
    Ss = set(S); adj = {v: [u for u in (v ^ (1 << i) for i in range(n)) if u in Ss] for v in S}
    ends = sorted(v for v in S if len(adj[v]) == 1); out = [ends[0]]; prev = None
    while len(out) < len(S):
        nx = [u for u in adj[out[-1]] if u != prev][0]; prev = out[-1]; out.append(nx)
    return out

def main():
    masks = load_masks(sys.argv[1] + '/lf5_V14_k1.txt')[::8]
    allok = True
    for n in (7, 8, 9, 10):
        worst = Fraction(0); worst_probe = Fraction(0); singles = fams = famsize = 0; bad = 0
        for mk in masks:
            S = mask_to_list(mk, 32)           # face x_6..x_n = 0 of Q_n
            Ss = set(S); order = path_order(S, 5); pos = {v: k for k, v in enumerate(order)}
            ext = [x for x in range(32) if x not in Ss]
            sig = {x: sum(1 for i in range(5) if x ^ (1 << i) in Ss) for x in ext}
            def ratio_max(A):
                H = S + A; w = {v: 1 for v in S}; w.update({a: n - 5 for a in A})
                R = rows(H, n, w)
                return max(Fraction(R[v], w[v]) for v in H), all(R[v] < n * w[v] for v in H)
            for a in ext:
                if sig[a] <= n - 5:
                    m, ok = ratio_max([a]); singles += 1; worst = max(worst, m); bad += not ok
                elif sig[a] == n - 4:
                    m, ok = ratio_max([a]); worst_probe = max(worst_probe, m)
            A = []
            for a in ext:
                if sig[a] > n - 5: continue
                if any(bin(a ^ b).count('1') < 3 for b in A): continue
                Na = [pos[u] for u in (a ^ (1 << i) for i in range(5)) if u in Ss]
                if any(abs(p - q) < 3 for b in A for p in Na for q in [pos[u] for u in (b ^ (1 << i) for i in range(5)) if u in Ss]):
                    continue
                A.append(a)
            if A:
                m, ok = ratio_max(A); fams += 1; famsize += len(A); worst = max(worst, m); bad += not ok
        print('n=%2d: %d single additions and %d greedy families (total %d additions) with sigma <= n-5: %d failures; max ratio %s (claim <= n-1 = %d); probe sigma = n-4 singles: max ratio %s'
              % (n, singles, fams, famsize, bad, worst, n - 1, worst_probe))
        allok &= bad == 0 and worst <= n - 1
    print('ALL CHECKS PASS' if allok else 'FAILURE')

if __name__ == '__main__':
    main()
