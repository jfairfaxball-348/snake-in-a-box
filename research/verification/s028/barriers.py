"""S028 barrier checks (deterministic, exact, seconds). No search for snakes in Q6..Q9.

B1 capacity barrier: (s(m)+1)/2^m > 193/512 for every m <= 8.
B2 cycle-union barrier: Q4 splits into two disjoint induced 8-cycles C, C'; the parity
   lift H = {(h,c): h in C if |c| even, h in C' if |c| odd} is an induced 2-regular
   subgraph of Q_n with 2^(n-1) vertices (32 disjoint, pairwise non-adjacent 8-coils in Q9),
   and every complement vertex of H in Q9 has the S009 profile (r,e,q,t)=(2,0,1,0), the
   'A' type, which passes S009's admissibility filter.
B3 coil barrier: s(n) >= c(n)-2 and coil lengths are even, so s(9)=191 forces c(9)=192.
Also: brute-force confirmation of s(n), c(n) for n <= 5 (inputs to the tables).
"""
from itertools import combinations
from collections import Counter
from math import comb
from fractions import Fraction

S = {1: 1, 2: 2, 3: 4, 4: 7, 5: 13, 6: 26, 7: 50, 8: 98}   # exact s(n), edges (literature)
Cc = {2: 4, 3: 6, 4: 8, 5: 14, 6: 26, 7: 48, 8: 96}          # exact c(n) (literature)

def pc(x): return bin(x).count('1')

# ---------- brute force s(n), c(n) for n <= 5 ----------
def brute(n):
    """Exhaustive over all induced paths from vertex 0 (Q_n is vertex-transitive).
    s(n): longest such path. c(n): every coil through 0 is an induced path from 0 plus one
    closing vertex w adjacent to both ends and to no other path vertex."""
    N = 1 << n
    best_s, best_c = 0, 0
    nbr = [[v ^ (1 << i) for i in range(n)] for v in range(N)]
    nmask = [sum(1 << u for u in nbr[v]) for v in range(N)]
    # blocked = neighbours of every path vertex except the current end
    def dfs(path, onpath, blocked):
        nonlocal best_s, best_c
        best_s = max(best_s, len(path) - 1)
        end = path[-1]
        if len(path) >= 3:
            for w in nbr[end]:
                if not onpath >> w & 1 and nmask[w] >> path[0] & 1 and pc(nmask[w] & onpath) == 2:
                    best_c = max(best_c, len(path) + 1)
        for w in nbr[end]:
            if onpath >> w & 1 or blocked >> w & 1:
                continue
            dfs(path + [w], onpath | (1 << w), blocked | nmask[end])
    dfs([0], 1, 0)
    return best_s, best_c

out = []
def p(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

p("== Brute-force inputs (n<=5) ==")
for n in range(2, 6):
    bs, bc = brute(n)
    p(f"n={n}: s(n)={bs} (table {S[n]}), c(n)={bc} (table {Cc[n]})", "OK" if (bs, bc) == (S[n], Cc[n]) else "MISMATCH")

p("\n== B1 capacity barrier ==")
target = Fraction(193, 512)
for m in range(1, 9):
    d = Fraction(S[m] + 1, 2 ** m)
    p(f"m={m}: (s(m)+1)/2^m = {float(d):.4f}  > 193/512={float(target):.4f}: {d > target};"
      f"  per-subcube bound 2^(9-m)(s(m)+1) = {2 ** (9 - m) * (S[m] + 1)} vertices")

p("Barrier in the calibration dimensions: excluded object has s(n)+2 vertices (n=9: 193);")
p("best per-subcube capacity bound min_{m<n} 2^(n-m)(s(m)+1):")
for n in range(5, 10):
    excl = S[n] + 2 if n < 9 else 193
    best = min(2 ** (n - m) * (S[m] + 1) for m in range(1, n))
    p(f"n={n}: excluded {excl} vertices, capacity bound {best}: capacity alone excludes it? {best < excl}")

p("\n== B2 cycle-union barrier ==")
adj = lambda u, v: pc(u ^ v) == 1
def is_induced_cycle(Sset):
    Sset = set(Sset)
    if any(sum(adj(u, v) for v in Sset) != 2 for u in Sset): return False
    st = [next(iter(Sset))]; seen = set(st)
    while st:
        u = st.pop()
        for v in Sset:
            if v not in seen and adj(u, v): seen.add(v); st.append(v)
    return len(seen) == len(Sset)
coils = [Cs for Cs in combinations(range(16), 8) if 0 in Cs and is_induced_cycle(Cs)]
splits = [Cs for Cs in coils if is_induced_cycle(set(range(16)) - set(Cs))]
p(f"Q4 8-coils through 0: {len(coils)}; of these, complement is also an induced 8-cycle: {len(splits)}")
C = set(splits[0]); Cp = set(range(16)) - C
p("C  =", sorted(format(x, '04b') for x in C))
p("C' =", sorted(format(x, '04b') for x in Cp))
for n in range(5, 10):
    H = {h | (c << 4) for c in range(1 << (n - 4)) for h in (C if pc(c) % 2 == 0 else Cp)}
    degs = Counter(sum((x ^ (1 << i)) in H for i in range(n)) for x in H)
    # components and the coordinates each spans
    seen, comps = set(), []
    for v in H:
        if v in seen: continue
        st, comp = [v], {v}; seen.add(v)
        while st:
            u = st.pop()
            for i in range(n):
                w = u ^ (1 << i)
                if w in H and w not in seen: seen.add(w); comp.add(w); st.append(w)
        span = 0
        for u in comp: span |= u ^ v
        comps.append((len(comp), pc(span)))
    p(f"n={n}: |H|={len(H)} (=2^(n-1): {len(H) == 1 << (n - 1)}), degree histogram {dict(degs)},"
      f" components (size,coords spanned): {dict(Counter(comps))}")

# S009 exterior profile of H in Q9, with S009's admissibility filter replicated from verify_s009.py
n = 9; N = 1 << n
H = {h | (c << 4) for c in range(1 << (n - 4)) for h in (C if pc(c) % 2 == 0 else Cp)}
T = [x for x in range(N) if x not in H]
nb = lambda x: [x ^ (1 << i) for i in range(n)]
prof = Counter()
for x in T:
    r = sum(y not in H for y in nb(x))
    Sn = [y for y in nb(x) if y in H]
    q = sum(1 for i in range(len(Sn)) for j in range(i + 1, len(Sn)) if (x ^ Sn[i] ^ Sn[j]) in H)
    K = tuple(sorted(sum(v not in H for v in nb(y)) for y in nb(x) if y not in H))
    e = 0  # H has no endpoints, so no marks
    cnt = Counter(K); h = r - cnt[1]
    bounds = [(max(0, r + k - 10), min(h - 1, k - 1) if k > 1 else 0) for k in K]
    twice_t = 2 * (9 - r) - e - r * (10 - r) + sum(K) - 2 * q
    admissible = (all(a <= b for a, b in bounds) and twice_t % 2 == 0 and 0 <= twice_t <= 2 * comb(h, 2)
                  and sum(a for a, b in bounds) <= twice_t <= sum(b for a, b in bounds)
                  and not (r == 2 and e == q == 0) and not (r == 2 and e == 1 and q == twice_t // 2 == 0))
    t = twice_t // 2
    A = (r, e, q, t) == (2, 0, 1, 0)
    prof[(r, e, q, t, K, admissible, A)] += 1
for k, v in prof.items():
    p(f"Q9 complement profile (r,e,q,t)={k[:4]}, K={k[4]}, S009-admissible={k[5]}, A-type={k[6]}: {v} vertices")
p("=> H satisfies every S009 local profile condition; S009 excludes it only through A<=2,")
p("   whose proof (S004 sec.1, q=1 case) uses that the snake contains no 8-cycle.")

p("\n== B3 coil barrier ==")
for m in range(2, 9):
    p(f"n={m}: snake vertices s+1={S[m] + 1}, coil c={Cc[m]}, gap (s+1)-c = {S[m] + 1 - Cc[m]:+d}")
p("s(n) >= c(n)-2 (delete one coil vertex) and c(n) is even; with c(9) >= 192 known,")
p("s(9)=191 forces c(9)=192 and gap 0 in Q9 (as in Q4, Q5), versus +1,+3,+3 in Q6,Q7,Q8.")

open(__file__.replace('barriers.py', 'logs/barriers.log'), 'w').write('\n'.join(out) + '\n')
