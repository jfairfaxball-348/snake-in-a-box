# Row weights across the 283 certificates

Question (Claude, via John, 2026-12-20): which rows carry weight anywhere in the 283 certificates, above all among the rows real snakes never exercise? Those derivations are the real proof obligation.

## Method

Parsed all 283 certificates (D≥4: 2 initial + 218 sequential + 1 Farkas = 221; D=2: 3 + 58 + 1 = 62). A row is **load-bearing** if its dual weight is nonzero in at least one certificate: `Y` for the 91 equality rows, `Z` for the 220 inequality rows, in the recorded `ek`/`uk` order. Magnitudes below are normalised weights `|Y|/Q` or `Z/Q` (exact rationals in the certificates; decimals here are rounded for display, full data in `row-weights.json`/`.csv`).

## Headline

- Load-bearing: **238 of 311 rows** — equality 88/91, inequality 150/220.
- Inequality rows load-bearing in both cases: 105; only D≥4: 25; only D=2: 20; never: 70.
- Equality rows load-bearing in both cases: 84; only D≥4: 1; only D=2: 3; never: 3.
- Entire inequality families carrying **no weight in any certificate**: Btot, U, c4, cheap_t0, extra2, g2all, g4, g4all, hi, jointclosure, k3, pureleaf (12 of 38 families). Their derivations are not load-bearing for 239, whatever their other merits. Note jointclosure and pureleaf are among the six nonzero-bound rows; the other four nonzero-bound rows (A, leafmarks, (0,closure), (1,zcomp3)) are load-bearing.

## Never-exercised rows: definition and the 72

The figure 72 is Claude's and its definition is not in our audit, so it cannot be reproduced exactly from our records. Definitions tried here, on complement profiles of real induced paths (131 bank 191-edge snakes; the audit's 197 random greedy paths; all odd-length prefixes of the bank snakes):

| Test set | ub rows with no occurring profile having positive coeff (demand never present) | ub rows with no occurring profile having nonzero coeff | ub rows never tight in aggregate |
|---|---:|---:|---:|
| 131 bank snakes | 84 | 41 | 108 |
| bank prefixes (9,956) | 74 | 30 | 26 |
| 197 random paths | 122 | 77 | 34 |
| bank + random | 74 | 28 | 26 |

None gives 72; the closest is 74 (demand never present, bank+random or bank prefixes). Adding more real snakes can only shrink these sets, so 72 is consistent with a slightly larger test set under the demand definition, but that is inference, not reproduction. **Definition used for the intersection below:** an inequality row is never-exercised if no complement profile occurring in the 131 bank snakes or the 197 audit random paths has a positive coefficient in that row (74 rows). Caveat: 160 distinct complement profiles of the full 192-vertex bank snakes fall outside the S012 profile list (the system is built for a 241-vertex snake), so those profiles contribute no coefficients; prefixes and random paths had no such profiles.

## Intersection: load-bearing and never-exercised (51 rows)

These are the rows whose derivations most need independent checking: the proof uses them, and real-snake testing gives no corroboration under the definition above.

| Row | Family | Certs with nonzero weight | D≥4 | D=2 | Max normalised weight |
|---|---|---:|---:|---:|---:|
| `leafmarks` | leafmarks | 280 | 221 | 59 | 1.2729 |
| `(0, 'closure')` | closure | 279 | 221 | 58 | 12.5751 |
| `(1, 'closure')` | closure | 279 | 221 | 58 | 18.9158 |
| `A` | A | 279 | 221 | 58 | 146.6007 |
| `(1, '128')` | 128 | 204 | 161 | 43 | 7.0617 |
| `(0, 'k2')` | k2 | 200 | 175 | 25 | 0.9651 |
| `(0, '128')` | 128 | 178 | 157 | 21 | 10.3730 |
| `(1, 'partner')` | partner | 166 | 163 | 3 | 33.8425 |
| `(1, ('I', 2, 2))` | I | 138 | 131 | 7 | 0.4259 |
| `(0, 'ucomp4')` | ucomp4 | 103 | 73 | 30 | 32.9084 |
| `(0, ('I', 2, 2))` | I | 79 | 47 | 32 | 4.5371 |
| `(0, 'c2')` | c2 | 77 | 51 | 26 | 13.5416 |
| `('zmatch', 2)` | zmatch | 71 | 66 | 5 | 0.4649 |
| `(1, 'g2')` | g2 | 71 | 54 | 17 | 4.0846 |
| `('Aport', 4)` | Aport | 68 | 68 | 0 | 0.9003 |
| `(1, 'ucomp4')` | ucomp4 | 61 | 58 | 3 | 0.1623 |
| `('zmatch', 0)` | zmatch | 53 | 52 | 1 | 0.4512 |
| `('zmatch', 3)` | zmatch | 52 | 50 | 2 | 0.3463 |
| `('zmatch', 1)` | zmatch | 44 | 44 | 0 | 0.3042 |
| `(1, 'k2')` | k2 | 42 | 35 | 7 | 17.5092 |
| `(0, ('I', 7, 2))` | I | 39 | 38 | 1 | 0.6769 |
| `(0, ('I', 2, 8))` | I | 38 | 2 | 36 | 1.1092 |
| `(1, ('I', 5, 2))` | I | 33 | 25 | 8 | 0.9365 |
| `('zmatch', 10)` | zmatch | 23 | 22 | 1 | 0.0856 |
| `('zmatch', 9)` | zmatch | 21 | 21 | 0 | 0.0567 |
| `(1, ('I', 2, 6))` | I | 20 | 16 | 4 | 0.8995 |
| `('Aport', 5)` | Aport | 18 | 12 | 6 | 0.8626 |
| `('Aport', 7)` | Aport | 18 | 17 | 1 | 1.1042 |
| `(1, ('I', 7, 2))` | I | 18 | 15 | 3 | 1.5499 |
| `('Aport', 3)` | Aport | 14 | 11 | 3 | 0.1482 |
| `('zmatch', 13)` | zmatch | 14 | 11 | 3 | 0.2739 |
| `('zmatch', 7)` | zmatch | 14 | 13 | 1 | 0.5952 |
| `(1, 'c2')` | c2 | 13 | 10 | 3 | 1.3502 |
| `(0, 'k4')` | k4 | 11 | 10 | 1 | 0.0207 |
| `(0, 'partner')` | partner | 11 | 6 | 5 | 0.0250 |
| `('zmatch', 5)` | zmatch | 9 | 9 | 0 | 0.4160 |
| `(0, ('I', 2, 7))` | I | 7 | 7 | 0 | 0.0118 |
| `(1, 'zextra')` | zextra | 6 | 6 | 0 | 0.0297 |
| `('zmatch', 14)` | zmatch | 4 | 3 | 1 | 0.0749 |
| `('zmatch', 15)` | zmatch | 4 | 3 | 1 | 0.0687 |
| `(0, ('I', 2, 9))` | I | 4 | 4 | 0 | 0.9691 |
| `(0, ('I', 5, 2))` | I | 4 | 0 | 4 | 0.0511 |
| `('zmatch', 11)` | zmatch | 3 | 0 | 3 | 0.1719 |
| `('zmatch', 12)` | zmatch | 3 | 0 | 3 | 0.1556 |
| `('zmatch', 4)` | zmatch | 3 | 0 | 3 | 0.4988 |
| `('zmatch', 6)` | zmatch | 3 | 0 | 3 | 0.5048 |
| `('zmatch', 8)` | zmatch | 3 | 3 | 0 | 0.0563 |
| `(1, 'zcomp2')` | zcomp2 | 2 | 0 | 2 | 0.1998 |
| `(0, 'zcomp3')` | zcomp3 | 1 | 0 | 1 | 0.1496 |
| `(0, ('I', 9, 2))` | I | 1 | 0 | 1 | 0.0273 |
| `(1, ('I', 6, 2))` | I | 1 | 1 | 0 | 0.0911 |

Under the stricter nonzero-coefficient definition (28 never-exercised rows), the intersection is 19 rows: `('Aport', 5)`, `('Aport', 7)`, `(0, '128')`, `(0, 'c2')`, `(0, ('I', 2, 2))`, `(0, ('I', 2, 7))`, `(0, ('I', 2, 8))`, `(0, ('I', 2, 9))`, `(0, ('I', 9, 2))`, `(1, '128')`, `(1, 'c2')`, `(1, 'g2')`, `(1, 'k2')`, `(1, 'zcomp2')`, `(1, ('I', 2, 2))`, `(1, ('I', 2, 6))`, `(1, ('I', 7, 2))`, `A`, `leafmarks`.

## Families

| Kind | Family | Rows | Load-bearing | Certificate incidences |
|---|---|---:|---:|---:|
| eq | M | 1 | 1 | 283 |
| eq | double | 1 | 1 | 279 |
| eq | edge | 80 | 78 | 18079 |
| eq | t | 1 | 1 | 282 |
| eq | v | 8 | 7 | 1979 |
| ub | 128 | 2 | 2 | 382 |
| ub | A | 1 | 1 | 279 |
| ub | Aport | 8 | 4 | 118 |
| ub | Btot | 2 | 0 | 0 |
| ub | I | 128 | 93 | 5189 |
| ub | U | 1 | 0 | 0 |
| ub | c2 | 2 | 2 | 90 |
| ub | c3 | 2 | 1 | 53 |
| ub | c4 | 2 | 0 | 0 |
| ub | cheap_t0 | 2 | 0 | 0 |
| ub | closure | 2 | 2 | 558 |
| ub | extra2 | 2 | 0 | 0 |
| ub | g1 | 2 | 2 | 558 |
| ub | g2 | 2 | 1 | 71 |
| ub | g2all | 2 | 0 | 0 |
| ub | g3 | 2 | 1 | 1 |
| ub | g3all | 2 | 2 | 12 |
| ub | g4 | 2 | 0 | 0 |
| ub | g4all | 2 | 0 | 0 |
| ub | hh | 2 | 2 | 396 |
| ub | hi | 2 | 0 | 0 |
| ub | highshare | 2 | 2 | 368 |
| ub | jointclosure | 2 | 0 | 0 |
| ub | jointport | 2 | 2 | 171 |
| ub | k2 | 2 | 2 | 242 |
| ub | k3 | 2 | 0 | 0 |
| ub | k4 | 2 | 1 | 11 |
| ub | lateral | 2 | 2 | 54 |
| ub | lateral_all | 2 | 2 | 353 |
| ub | leafhigh | 2 | 1 | 180 |
| ub | leafmarks | 1 | 1 | 280 |
| ub | partner | 2 | 2 | 177 |
| ub | pureleaf | 2 | 0 | 0 |
| ub | ucomp3 | 2 | 1 | 106 |
| ub | ucomp4 | 2 | 2 | 164 |
| ub | zcomp2 | 2 | 1 | 2 |
| ub | zcomp3 | 2 | 1 | 1 |
| ub | zextra | 1 | 1 | 6 |
| ub | zmatch | 16 | 16 | 324 |

## Rows carrying no weight anywhere (73)

`('edge', 1, 8)`, `('edge', 6, 8)`, `('v', 0, 2)`, `('Aport', 1)`, `('Aport', 2)`, `('Aport', 6)`, `('Aport', 8)`, `(0, 'Btot')`, `(0, 'c4')`, `(0, 'cheap_t0')`, `(0, 'extra2')`, `(0, 'g2')`, `(0, 'g2all')`, `(0, 'g4')`, `(0, 'g4all')`, `(0, 'hi')`, `(0, 'jointclosure')`, `(0, 'k3')`, `(0, 'leafhigh')`, `(0, 'pureleaf')`, `(0, 'zcomp2')`, `(0, ('I', 2, 3))`, `(0, ('I', 2, 5))`, `(0, ('I', 3, 5))`, `(0, ('I', 3, 7))`, `(0, ('I', 3, 9))`, `(0, ('I', 4, 2))`, `(0, ('I', 4, 7))`, `(0, ('I', 4, 9))`, `(0, ('I', 5, 9))`, `(0, ('I', 6, 2))`, `(0, ('I', 6, 6))`, `(0, ('I', 6, 9))`, `(0, ('I', 7, 3))`, `(0, ('I', 8, 2))`, `(0, ('I', 8, 9))`, `(0, ('I', 9, 3))`, `(0, ('I', 9, 6))`, `(0, ('I', 9, 9))`, `(1, 'Btot')`, `(1, 'c3')`, `(1, 'c4')`, `(1, 'cheap_t0')`, `(1, 'extra2')`, `(1, 'g2all')`, `(1, 'g3')`, `(1, 'g4')`, `(1, 'g4all')`, `(1, 'hi')`, `(1, 'jointclosure')`, `(1, 'k3')`, `(1, 'k4')`, `(1, 'pureleaf')`, `(1, 'ucomp3')`, `(1, 'zcomp3')`, `(1, ('I', 2, 3))`, `(1, ('I', 2, 9))`, `(1, ('I', 3, 5))`, `(1, ('I', 3, 7))`, `(1, ('I', 3, 9))`, `(1, ('I', 4, 9))`, `(1, ('I', 5, 7))`, `(1, ('I', 6, 9))`, `(1, ('I', 7, 3))`, `(1, ('I', 8, 2))`, `(1, ('I', 8, 6))`, `(1, ('I', 8, 8))`, `(1, ('I', 8, 9))`, `(1, ('I', 9, 2))`, `(1, ('I', 9, 3))`, `(1, ('I', 9, 8))`, `(1, ('I', 9, 9))`, `U`

Full per-row data: `row-weights.json`, `row-weights.csv` (counts per case, max and summed normalised magnitudes, never-exercised flags).
