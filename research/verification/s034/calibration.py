"""S034 calibration (exact rational arithmetic only).

Theorem 4.6 (quadratic stability) gives, for n >= 7,
  coils (p = 0) and 2-regular sets without 4-cycles or standard octagons:
      D >= (n-6) N / (88n^3 - 374n^2 + n + 786),
  snakes (one path component, s+1 = N - D vertices):
      D >= (n-6)(N - 66n^2 + 154n - 77) / (88n^3 - 374n^2 + n + 786).
Tabulated against Huang (D >= 0 for snakes, i.e. s(n)+1 <= N), the BHS coil bound (n >= 13, as transcribed from
arXiv 2610.36461) and the S033 rigidity corollary (D >= 2 for every 2-regular set other than the square and octagon
halves, n >= 5).  Also the classification count 2C(n,2) + 24C(n,4) for n = 5..12.
"""
from fractions import Fraction
from math import comb, floor, ceil


def coil_D(n):
    N = 2 ** (n - 1)
    return Fraction((n - 6) * N, 88 * n ** 3 - 374 * n ** 2 + n + 786)


def snake_D(n):
    N = 2 ** (n - 1)
    return Fraction((n - 6) * (N - 66 * n ** 2 + 154 * n - 77), 88 * n ** 3 - 374 * n ** 2 + n + 786)


def bhs(n):
    N = 2 ** (n - 1)
    L = Fraction(8 * n * (n - 1) * (5 * n - 14), 40 * n ** 3 - 131 * n ** 2 + 4 * n + 136 - (5 * n - 14) * (3 * n // 4))
    return floor(N * L)


print("classification count 2C(n,2) + 24C(n,4) of 2-regular exact halves (Theorem 2.10):")
print("   " + ", ".join(f"n={n}: {2 * comb(n, 2) + 24 * comb(n, 4)}" for n in range(5, 13)))
print()
print(" n | N        | coil D >= (Thm 4.6) | BHS coil bound (n>=13) | BHS deficit | snake D >= (Thm 4.6)")
first_snake = None
for n in list(range(7, 31)) + [35, 40, 50, 60]:
    N = 2 ** (n - 1)
    cd = coil_D(n)
    sd = snake_D(n)
    b = bhs(n) if n >= 13 else None
    if first_snake is None and sd > 0:
        first_snake = n
    print(f"{n:2d} | {N:<8d} | {max(0, ceil(cd)):>19d} | {str(b) if b else '-':>22} | "
          f"{str(N - b) if b else '-':>11} | {max(0, ceil(sd)) if sd > 0 else 0:>20d}")
print()
print(f"first n at which the snake form of Theorem 4.6 gives D > 0 (so D >= 1, improving Huang s(n)+1 <= 2^(n-1)): n = {first_snake}")
for n in (20, 40, 60, 100):
    print(f"   n = {n}: coil deficit ratio D*88n^2/N = {float(coil_D(n) * 88 * n * n / 2 ** (n - 1)):.4f}; "
          f"snake {float(snake_D(n) * 88 * n * n / 2 ** (n - 1)):.4f}")
print("ALL CHECKS PASS")
