"""S034 checks for Theorem B (classification of 2-regular exact halves) and Lemmas 2.1-2.8 of the S034 report.

(a) Q4: count the ordered splits (Z, Z') of Q4 into two induced 8-cycles (claim: 24), and check that every induced
    8-cycle occurring in such a split has direction word abcdabcd.
(b) Rule-defined halves: for n = 5..8 build all square halves (2 C(n,2)) and octagon halves (24 C(n,4)); check that
    they are pairwise distinct, of size 2^(n-1), 2-regular, with 2-regular complement.
(c) Complete lists (S033 enumerator, n = 5, 6, through vertex 0; complements added): the enumerated family equals
    the rule-defined family (so the classification is verified exhaustively for n = 5, 6).
(d) Every lemma of the proof, checked on every half of the families for n = 5..8 (n = 5, 6: the complete lists):
    L2.1 (q = 0 on 4-cycles, q = 1 on long cycles, both classes), L2.2 (lateral transport), L2.3 (word rules),
    L2.4 (corner phi(z_t) has the other class, is long, E(phi(z_t)) = D(z_t)), L2.5/L2.7 (D(phi(z_t)) =
    {d_(t-1), d_(t+2)}), L2.6 (d_(t-1) != d_(t+2)), L2.7 (E(z_t) = {d_(t-1), d_(t+2)}), L2.8 (d_(t+4) = d_t).
Input: directory with half5_2reg.txt and half6_2reg.txt (written by ../s033/exact_half).
"""
import sys
from itertools import combinations
from math import comb
from s034lib import components, cycle_order, is_standard_octagon, local_stats, parity_product, embed_dirs

LISTS = sys.argv[1]
fails = 0


def bad(msg):
    global fails
    fails += 1
    if fails <= 20:
        print("FAIL:", msg)


# (a) splits of Q4 into two induced 8-cycles
def induced_2reg_cycle(Sset, n):
    for v in Sset:
        if sum(1 for i in range(n) if (v ^ (1 << i)) in Sset) != 2:
            return False
    c = [1 if v in Sset else 0 for v in range(1 << n)]
    return len(components(c, n, 1)) == 1


splits = []
for sub in combinations(range(16), 8):
    Z = set(sub)
    Zp = set(range(16)) - Z
    if induced_2reg_cycle(Z, 4) and induced_2reg_cycle(Zp, 4):
        splits.append((tuple(sorted(Z)), tuple(sorted(Zp))))
print(f"(a) ordered splits of Q4 into two induced 8-cycles: {len(splits)}")
if len(splits) != 24:
    bad("Q4 split count")
for Z, Zp in splits:
    c = [1 if v in Z else 0 for v in range(16)]
    comp = components(c, 4, 1)[0]
    _, d = cycle_order(comp, c, 4)
    if not is_standard_octagon(d):
        bad("non-standard octagon in a Q4 split")
print("    every such 8-cycle has word abcdabcd:", fails == 0)


# (b) rule-defined family
def family(n):
    fam = set()
    for a, b in combinations(range(n), 2):
        lat = [i for i in range(n) if i not in (a, b)]
        for par in (0, 1):
            S = [v for v in range(1 << n) if (sum((v >> i) & 1 for i in lat) % 2) == par]
            fam.add(sum(1 << v for v in S))
    for dirs in combinations(range(n), 4):
        lat = [i for i in range(n) if i not in dirs]
        for Z, Zp in splits:
            Zs = set(Z)
            S = []
            for v in range(1 << n):
                w = sum(((v >> dj) & 1) << j for j, dj in enumerate(dirs))
                par = sum((v >> i) & 1 for i in lat) % 2
                if (par == 0 and w in Zs) or (par == 1 and w not in Zs):
                    S.append(v)
            fam.add(sum(1 << v for v in S))
    return fam


def check_half(mask, n):
    """all lemmas of Section 2 on one exact half; returns True if 2-regular with 2-regular complement"""
    M = 1 << n
    c = [(mask >> v) & 1 for v in range(M)]
    if sum(c) != M // 2:
        bad("size")
        return
    for v in range(M):
        if sum(1 for i in range(n) if c[v ^ (1 << i)] == c[v]) != 2:
            bad("not 2-regular on both sides")
            return

    def D(z):
        return frozenset(i for i in range(n) if c[z ^ (1 << i)] == c[z])

    def E(z):
        K = [i for i in range(n) if i not in D(z)]
        return [frozenset((k, l)) for k, l in combinations(K, 2) if c[z ^ (1 << k) ^ (1 << l)] != c[z]]

    long_v = {}
    for side in (0, 1):
        for comp in components(c, n, side):
            for z in comp:
                long_v[z] = len(comp) > 4
    for z in range(M):                                  # L2.1 and L2.2
        o, cr, ek, q, gam = local_stats(c, z, n, 2)
        if q != (1 if long_v[z] else 0) or len(E(z)) != q:
            bad("L2.1")
        Ez = set().union(*E(z)) if E(z) else set()
        for k in range(n):
            if k in D(z) or k in Ez:
                continue
            if D(z ^ (1 << k)) != D(z):
                bad("L2.2")
    for side in (0, 1):
        for comp in components(c, n, side):
            if len(comp) == 4:
                continue
            z, d = cycle_order(comp, c, n)
            L = len(z)
            for t in range(L):
                dm1, d0, d1, d2 = d[(t - 1) % L], d[t], d[(t + 1) % L], d[(t + 2) % L]
                if d0 == d1 or d0 == d2:
                    bad("L2.3")
                y = z[t] ^ (1 << d0) ^ (1 << d1)       # phi(z_t), with d0 = d_t, d1 = d_(t+1)
                if c[y] == c[z[t]] or not long_v[y] or E(y) != [frozenset((d0, d1))]:
                    bad("L2.4")
                if dm1 == d2:
                    bad("L2.6")
                if D(y) != frozenset((dm1, d2)):
                    bad("L2.5/L2.7 D(phi)")
                if E(z[t]) != [frozenset((dm1, d2))]:
                    bad("L2.7 E(z_t)")
                if d[(t + 4) % L] != d0:
                    bad("L2.8")
            if not is_standard_octagon(d):
                bad("long component not a standard octagon")


def both_2reg(mask, n):
    M = 1 << n
    c = [(mask >> v) & 1 for v in range(M)]
    return all(sum(1 for i in range(n) if c[v ^ (1 << i)] == c[v]) == 2 for v in range(M))


# (e) Theorem 2.9 (purely combinatorial): partitions of Q_n into two classes that are both 2-regular, n = 3, 4
#     (all 2^(2^n) subsets) and n = 5 (from the complete list of 2-regular sets of Q5, two_reg.c)
for n in (3, 4):
    parts = {m for m in range(1 << (1 << n)) if both_2reg(m, n)}
    fam = family(n) if n >= 4 else family(n)
    print(f"(e) n = {n}: partitions into two 2-regular classes: {len(parts)}; equal to the square/octagon family "
          f"({len(fam)} sets): {parts == fam}")
    if parts != fam:
        bad("combinatorial partition theorem")
    if n == 4:
        eight = [m for m in range(1 << 16) if bin(m).count('1') == 8 and all(
            sum(1 for i in range(4) if (m >> (v ^ (1 << i))) & 1) == 2 for v in range(16) if (m >> v) & 1)]
        print(f"    n = 4: 2-regular sets of size 8: {len(eight)}, of which {sum(1 for m in eight if both_2reg(m, 4))}"
              f" have a 2-regular complement (S033 Conjecture 2.6 needs n >= 5)")
q5all = [int(l) for l in open(f"{LISTS}/q5_2reg_all.txt")]
parts5 = {m for m in q5all if both_2reg(m, 5)}
print(f"(e) n = 5: 2-regular sets of Q5 with 2-regular complement: {len(parts5)}; equal to the family: "
      f"{parts5 == family(5)}")
if parts5 != family(5):
    bad("combinatorial partition theorem n = 5")

for n in range(5, 9):
    fam = family(n)
    expect = 2 * comb(n, 2) + 24 * comb(n, 4)
    print(f"(b) n = {n}: rule-defined family has {len(fam)} distinct sets (2C(n,2) + 24C(n,4) = {expect})")
    if len(fam) != expect:
        bad("family size")
    full = (1 << (1 << n)) - 1
    if any((full ^ m) not in fam for m in fam):
        bad("family not closed under complement")
    if n in (5, 6):
        fn = f"{LISTS}/half{n}_2reg.txt"
        enum = set()
        with open(fn) as f:
            for line in f:
                m = int(line)
                enum.add(m)
                enum.add(full ^ m)
        print(f"(c) n = {n}: complete enumeration gives {len(enum)} sets (with complements); "
              f"equal to the rule-defined family: {enum == fam}")
        if enum != fam:
            bad("classification mismatch")
        todo = sorted(enum)
    else:
        todo = sorted(fam)
    before = fails
    for m in todo:
        check_half(m, n)
    print(f"(d) n = {n}: lemmas 2.1-2.8 checked on all {len(todo)} halves: {'ok' if fails == before else 'FAIL'}")


# (f) orbits under Aut(Q4) (coordinate permutations and translations) of the 24 ordered splits
from itertools import permutations
def act(perm, tr, w):
    v = 0
    for j in range(4):
        if (w >> j) & 1:
            v |= 1 << perm[j]
    return v ^ tr
orbit = set()
Z0 = splits[0]
for perm in permutations(range(4)):
    for tr in range(16):
        Z = tuple(sorted(act(perm, tr, w) for w in Z0[0]))
        Zp = tuple(sorted(act(perm, tr, w) for w in Z0[1]))
        orbit.add((Z, Zp))
print(f"(f) the orbit of one ordered split under Aut(Q4) (order 384) has {len(orbit)} elements; "
      f"all 24 ordered splits form one orbit: {orbit == set(splits)}")
if orbit != set(splits):
    bad("split orbit")
print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
