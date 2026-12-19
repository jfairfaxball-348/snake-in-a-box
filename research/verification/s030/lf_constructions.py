"""S030 Lemma 2.9 (parity product) and Theorem 2.10 (unconditional recursion barrier): exact, deterministic.

Lemma 2.9.  If A, B are disjoint induced linear forests of Q_m and j >= 1, then
    T = { (v,u) in Q_m x Q_j : v in A if |u| is even, v in B if |u| is odd }
is an induced linear forest of Q_{m+j} with 2^(j-1)(|A|+|B|) vertices and 2^(j-1)(k_A+k_B) components.
(Edges inside a layer u are edges of A or of B; an edge between layers u ~ u' joins (v,u),(v,u') with v in A & B.)

This script (a) verifies the explicit base pairs below (by direct check, and the Q4 maxima by exhaustive Q4 scan),
(b) builds every product object used and verifies it directly as an induced linear forest of Q_6..Q_9,
(c) forms constructive floors f_m(k) <= Lambda_m(k) and evaluates the recursion R_n(1) of Theorem 2.6 at them.
Since R is monotone in its inputs and every valid input satisfies U_m(k) >= Lambda_m(k) >= f_m(k),
R_n(1) computed from f is a lower bound for anything the recursion can prove (Theorem 2.10).
Only candidate objects are verified; there is no search in any target cube."""
from s030lib import is_lf, bits, vtx, nbrs, components
from recursion import make_recursion

# --- base pairs -------------------------------------------------------------------------------------------------
C = ['11010', '11011', '11001', '11101', '01101', '01100', '01000', '00000', '10000', '10100', '10110', '00110', '00111', '00011']
D = ['11000', '11100', '11110', '11111', '01111', '01011', '01010', '00010', '10010', '10011', '10001', '00001', '00101', '00100']
Q4PAIRS = {  # k_A + k_B : (A, B), found by the exhaustive Q4 scan below
    2: (['1000', '0100', '1100', '0010', '0110', '0001', '1001'], ['1010', '1110', '0101', '1101', '0011', '1011', '0111']),
    3: (['1000', '0100', '1100', '0010', '0110', '0001', '1001'], ['0000', '1010', '1110', '0101', '1101', '0011', '1011', '0111']),
    4: (['0000', '1000', '1010', '0110', '1110', '0001', '1101', '0011'], ['0100', '1100', '0010', '1001', '0101', '1011', '0111', '1111'])}

def check_path_sequence(seq, m):
    vs = [vtx(s) for s in seq]
    assert len(set(vs)) == len(vs)
    for a, b in zip(vs, vs[1:]): assert bin(a ^ b).count('1') == 1
    assert is_lf(vs, m) == 1
    return vs

Cv, Dv = check_path_sequence(C, 5), check_path_sequence(D, 5)
assert not set(Cv) & set(Dv)
wC = ''.join(str((a ^ b).bit_length()) for a, b in zip(Cv, Cv[1:])); wD = ''.join(str((a ^ b).bit_length()) for a, b in zip(Dv, Dv[1:]))
print('Q5 base: C, D disjoint induced 14-vertex paths (13-edge snakes); words %s and %s' % (wC, wD))
print('         D is the image of C under (swap coordinates 3,5) followed by translation by e_4:',
      all(vtx(D[i]) == ((lambda v: (v & ~0b10100) | ((v >> 2 & 1) << 4) | ((v >> 4 & 1) << 2))(Cv[i]) ^ 0b01000) for i in range(14)))

# exhaustive Q4 scan: max |A|+|B| over disjoint induced LFs with k_A + k_B = s
lf4 = {}
for mask in range(1, 1 << 16):
    S = [v for v in range(16) if mask >> v & 1]; k = is_lf(S, 4)
    if k is not None: lf4[mask] = (len(S), k)
best = {}
items = sorted(lf4.items())
for a, (va, ka) in items:
    for b, (vb, kb) in items:
        if not a & b: best[ka + kb] = max(best.get(ka + kb, 0), va + vb)
print('Q4 scan (%d induced LFs): max |A|+|B| for disjoint A,B with k_A+k_B = 1..6: %s' % (len(lf4), [best.get(s) for s in range(1, 7)]))
for s, (A, B) in Q4PAIRS.items():
    Av, Bv = [vtx(x) for x in A], [vtx(x) for x in B]
    assert not set(Av) & set(Bv) and is_lf(Av, 4) is not None and is_lf(Bv, 4) is not None
    assert is_lf(Av, 4) + is_lf(Bv, 4) == s and len(Av) + len(Bv) == best[s]
print('Q4 pairs verified; s=4 is a partition of Q4 into two induced 2-component LFs of 8 vertices each')

def product(Av, Bv, m, j):
    return [v | (u << m) for u in range(1 << j) for v in (Av if bin(u).count('1') % 2 == 0 else Bv)]

def max_splits(T, n):
    comps, _ = components(T, n)
    return sum((len(c) - 1) // 2 for c in comps)

# --- product objects in Q6..Q9, verified directly -------------------------------------------------------------------
bases = {m: [] for m in (6, 7, 8, 9)}
for n in (6, 7, 8, 9):
    objs = [('C,D', Cv, Dv, 5)] + [('Q4 s=%d' % s, [vtx(x) for x in A], [vtx(x) for x in B], 4) for s, (A, B) in Q4PAIRS.items()]
    for name, Av, Bv, m in objs:
        j = n - m
        if j < 1: continue
        T = product(Av, Bv, m, j); k = is_lf(T, n)
        assert k is not None
        exp = ((1 << (j - 1)) * (len(Av) + len(Bv)), (1 << (j - 1)) * (is_lf(Av, m) + is_lf(Bv, m)))
        assert (len(T), k) == exp
        bases[n].append((len(T), k, max_splits(T, n), name))
    print('Q%d: verified product LFs (vertices, components, available splits): %s' % (n, [(V, k, s, nm) for V, k, s, nm in bases[n]]))
print('  => Lambda_n(2^(n-3)) = 2^(n-1) for n >= 5 (Huang bound attained); Lambda_9(16) >= 224, Lambda_8(8) >= 112, Lambda_7(4) >= 56, Lambda_6(2) >= 28')

# --- constructive floors and the recursion ---------------------------------------------------------------------------
LIT1 = {6: 27, 7: 51, 8: 99}          # Lambda_m(1) = s(m)+1 from published snakes (lower-bound witnesses)
EXACT5 = {1: 14, 2: 14, 3: 15, 4: 16, 5: 15, 6: 16, 7: 15, 8: 16, 9: 15, 10: 14, 11: 13, 12: 14, 13: 13, 14: 14, 15: 15, 16: 16}

def floor_fn(m, use_lit=True):
    def f(k):
        if k > (1 << (m - 1)): return None
        if m == 5: return EXACT5[k]
        vals = [k]                                                    # independent set (k <= 2^(m-1))
        if use_lit and k <= (LIT1[m] + 1) // 2: vals.append(LIT1[m] - (k - 1))   # delete k-1 interior snake vertices
        for V0, k0, spl, _ in bases[m]:
            if k0 <= k <= k0 + spl: vals.append(V0 - (k - k0))         # split k-k0 times at interior vertices
        return max(vals)
    return f

print()
print('Theorem 2.10: R_n(1) evaluated at the constructive floors (a lower bound for every valid input):')
for n in (6, 7, 8, 9):
    for use_lit in ((True, False) if n > 6 else (True,)):
        f = floor_fn(n - 1, use_lit)
        R1 = make_recursion(n, f)(1)
        print('  n=%d %-28s f_%d(1..12) = %s ; R_%d(1) = %d vertices -> the recursion cannot prove s(%d) <= %d edges'
              % (n, '(exact Q5 table)' if n == 6 else ('(literature k=1 + products)' if use_lit else '(products only)'), n - 1,
                 [f(k) for k in range(1, 13)], n, R1, n, R1 - 2), flush=True)

print()
print('Which snake lengths pass every test (k = 1), at the constructive floors:')
for n in (7, 8, 9):
    R = make_recursion(n, floor_fn(n - 1, True))
    target = {7: 52, 8: 100, 9: 193}[n]
    fails = [V for V in range(target, R(1) + 1) if not R.passes(V, 1)]
    print('  n=%d: every V in [%d, %d] passes (failures in that range: %s); V = %d vertices = %s'
          % (n, target, R(1), fails, target, {7: 's(7)+2 (excluded in the literature by exhaustive search)',
             8: 's(8)+2 (excluded in the literature by exhaustive search)', 9: 'a 192-edge snake (open)'}[n]), flush=True)
