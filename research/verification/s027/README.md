# S027 verification: exact local search and structured-class tools

Reproduce everything with `python fetch_inputs.py` and then `bash run_all.sh`. This needs Rust/cargo, Python 3 and an authenticated `gh` CLI, and writes to `logs/`. External witnesses are fetched by pinned git blob SHA and are not vendored; see `fetch_inputs.py`.

## `sib` (Rust, `src/`)

Exact searches are depth-first with admissible bounds. The bound counts reachable usable vertices and applies parity alternation, plus at most one vertex per σ-orbit pair in the symmetric modes. A run that reaches its node limit prints `INCOMPLETE` or `aborted true` and proves nothing.

| command | meaning | guarantee |
|---|---|---|
| `verify F` | check a snake or coil transition sequence | exact |
| `bridge F W LIMIT` | for every interior window of 1..W vertices, find the longest induced replacement between its fixed ends | exact; the gain is even (Lemma 3); stops a window early once gain >= 2 is found |
| `ends F W LIMIT` | retract a from the start and b from the end (a+b <= W), then regrow both ends to maximum length | exact two-end nested search; stops early at gain >= 1 |
| `coilcut F W LIMIT` | coil: delete every cyclic window of 1..W vertices, then regrow both new ends to maximum length | exact |
| `plateau F W LIMIT` | coil: list every different equal-length replacement of windows of up to W vertices | exact enumeration |
| `close F W LIMIT` | snake: retract up to W in total, then find the longest bridge closing it into a coil | exact |
| `doubling X n LIMIT` | snake doubling D(n) (Lemma 4) over all cycle types of coordinate permutations | exhaustive |
| `coild X n LIMIT [w]` | coil doubling C(n) (Lemma 5) over all (weight, cycle type) classes | exhaustive |
| `revsym X n LIMIT` / `revodd X n LIMIT` | reversal-symmetric snakes in Q_n (even edges, fixed middle vertex / odd edges, involution) | exhaustive |
| `complete F which LIMIT` | c=1 half completion by DFS (heuristic once aborted) | exact only if not aborted |
| `beamc`, `alt`, `open2` | deterministic beam constructors for c=1 / c=2 half rebuilds | heuristic, no optimality claim |

`X` is any valid input file (it is ignored by the class searches).

## Python

- `validate_brute.py SEED EXE`: compares `bridge`/`ends` against brute force on 40 random Q5/Q6 snakes per seed.
- `symmetric_brute.py N`: independent brute force of D, C and even-R for base dimension <= N.
- `projection_check.py F`: checks Theorem 1 conditions (P1)–(P3) along every coordinate.
- `half_relation.py K`: for the first K Beam-Anchor 190s, the best coordinate-permutation overlap between the two halves.
