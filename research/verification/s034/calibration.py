"""S034 calibration (exact rational arithmetic only).

Corollary 4.7 of Theorem 4.6 (quadratic stability) gives, for n >= 7,
  coils (p = 0) and 2-regular sets without 4-cycles or standard octagons:
      D >= (n-6) N / (22n^3 - 351n + 258),
  snakes (one path component, s+1 = N - D vertices):
      D >= (n-6)(N - 22n^2 + 22n - 11) / (22n^3 - 351n + 258).
Tabulated against Huang (D >= 0 for snakes, i.e. s(n)+1 <= N), the coil bounds of Solov'eva (n >= 7) and
Byrnes-Harley-Spinu (n >= 13), both as transcribed in PRIOR_ART_ASYMPTOTICS.md, and the rigidity corollary 2.12(b)
(D >= 2 for every 2-regular set other than the square and octagon halves, n >= 5).  Also the classification count
2C(n,2) + 24C(n,4) of Theorem 2.10 for n = 5..12.
"""
from fractions import Fraction
from math import comb, floor, ceil


DEN = lambda n: 22 * n ** 3 - 351 * n + 258


def coil_D(n):
    N = 2 ** (n - 1)
    return Fraction((n - 6) * N, DEN(n))


def snake_D(n):
    N = 2 ** (n - 1)
    return Fraction((n - 6) * (N - 22 * n ** 2 + 22 * n - 11), DEN(n))


def check_derivation():
    """Recompute the constants of Corollary 4.7 from Theorem 4.6 symbolically at many n (exact arithmetic):
    Lambda' <= 11[(2n^3 - 32n + 24)D/(n-6) + p(2n^2 - 2n + 1)] with Lambda' = N - D (coil, p = 0) or N - D (snake, p = 1)
    and the per-vertex charge bound f(r) = (n - r) + C(r, 2) <= n(r - 2) for 3 <= r <= n."""
    ok = True
    for n in range(7, 200):
        N = 2 ** (n - 1)
        A = Fraction(11 * (2 * n ** 3 - 32 * n + 24), n - 6)
        Dc = Fraction(N, 1 + A)
        Ds = Fraction(N - 11 * (2 * n ** 2 - 2 * n + 1), 1 + A)
        ok &= (Dc == coil_D(n)) and (Ds == snake_D(n))
        ok &= all((n - r) + r * (r - 1) // 2 <= n * (r - 2) for r in range(3, n + 1))
        ok &= (n - 1) * 8 * (n - 3) + n * 2 * n * (n - 4) == 2 * n ** 3 - 32 * n + 24
    return ok


def solov(n):
    N = 2 ** (n - 1)
    return floor(N * (1 - Fraction(2, n * n - n + 2)))


def bhs(n):
    N = 2 ** (n - 1)
    L = Fraction(8 * n * (n - 1) * (5 * n - 14), 40 * n ** 3 - 131 * n ** 2 + 4 * n + 136 - (5 * n - 14) * (3 * n // 4))
    return floor(N * L)


print("classification count 2C(n,2) + 24C(n,4) of 2-regular exact halves (Theorem 2.10):")
print("   " + ", ".join(f"n={n}: {2 * comb(n, 2) + 24 * comb(n, 4)}" for n in range(5, 13)))
print()
print("constants of Corollary 4.7 re-derived from Theorem 4.6 and Lemma 4.5 for 7 <= n < 200:", check_derivation())
print()
print(" n | N        | coil D >= (Cor 4.7) | Solov'eva deficit | BHS coil bound (n>=13) | BHS deficit | snake D >= (Cor 4.7)")
first_snake = None
for n in list(range(7, 31)) + [35, 40, 50, 60]:
    N = 2 ** (n - 1)
    cd = coil_D(n)
    sd = snake_D(n)
    b = bhs(n) if n >= 13 else None
    if first_snake is None and sd > 0:
        first_snake = n
    print(f"{n:2d} | {N:<8d} | {max(0, ceil(cd)):>19d} | {N - solov(n):>17d} | {str(b) if b else '-':>22} | "
          f"{str(N - b) if b else '-':>11} | {max(0, ceil(sd)) if sd > 0 else 0:>20d}")
print()
print(f"first n at which the snake form of Corollary 4.7 gives D > 0 (so D >= 1, i.e. s(n) <= 2^(n-1) - 2): n = {first_snake}")
for n in (20, 40, 60, 100):
    print(f"   n = {n}: coil deficit ratio D*22n^2/N = {float(coil_D(n) * 22 * n * n / 2 ** (n - 1)):.4f}; "
          f"snake {float(snake_D(n) * 22 * n * n / 2 ** (n - 1)):.4f}; Solov'eva deficit/N*n^2/2 = "
          f"{float((2 ** (n - 1) - solov(n)) * n * n / 2 / 2 ** (n - 1)):.4f}")
print("ALL CHECKS PASS" if check_derivation() else "FAILURES: derivation")
