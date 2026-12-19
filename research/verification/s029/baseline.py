"""S029 baseline/ledger arithmetic for n = 5..9 (exact integer/rational arithmetic on stated values)."""
from fractions import Fraction as Fr
s = {3: 4, 4: 7, 5: 13, 6: 26, 7: 50, 8: 98}; c = {3: 6, 4: 8, 5: 14, 6: 26, 7: 48, 8: 96}
print('n | target L | V=L+1 | sigma=2^(n-1)-V | n-3 | Huang-LF bound s<=2^(n-1)-1 | c=1 capacity margin 2(s(n-1)+1)-V | c=1 parity: |O^t| (types) vs need n-3')
for n in range(5, 10):
    L = (s[n] + 1) if n in s else 192
    V = L + 1; sig = 2 ** (n - 1) - V
    P = V - 1; O = 2 ** (n - 1) - P
    lo, hi = 2 ** (n - 2) - (P + 1) // 2, 2 ** (n - 2) - P // 2
    print('%d | %d | %d | %d | %d | %d | %d | %d/%d vs %d' % (n, L, V, sig, n - 3, 2 ** (n - 1) - 1, 2 * (s[n - 1] + 1) - V, lo, hi, n - 3))
print('\nsnake-coil vertex gap (s+1)-c and part explained by bipartite parity (coil lengths even):')
for n in range(3, 9):
    g = s[n] + 1 - c[n]; rnd = (s[n] + 1) - 2 * ((s[n] + 1) // 2)
    print('n=%d: s+1=%d c=%d gap=%+d parity rounding=%d genuine=%+d' % (n, s[n] + 1, c[n], g, rnd, g - rnd))
print('\nS004 section 5 inequality (odd n>=7): (4n-11-K/4)s+(n-8)a1/2+sum(r-3)(10-r)a_r/4 <= [2(n-3)-K/8]N+M-5')
for n in (7, 9):
    K = n * n - 9 * n + 12; N = 2 ** n
    co = Fr(4 * n - 11) - Fr(K, 4); a1 = Fr(n - 8, 2)
    for M, lab in ((2 * (n - 1) + 3, 'opposite endpoint parity'), (2 * (n - 1), 'same parity or D>=5')):
        rhs = (Fr(2 * (n - 3)) - Fr(K, 8)) * N + M - 5
        print('n=%d K=%d: coefficient of s=%s, of a1=%s; M=%d (%s): RHS=%s; s <= %s = %.2f only if the a1 term is >= 0' %
              (n, K, co, a1, M, lab, rhs, rhs / co, float(rhs / co)))
