# U002 sub-task C — exactify D≥4 (double=0) alive-set infeasibility

## Verdict: fully proof-carrying closure achieved

No integer profile-count aggregate exists for double=0, and this is now
certified by exact rational certificates only — no solver trust anywhere in
the chain. Independent verifier `verify_all.py` rebuilds profiles/coeff/eqcoef
from `../verify_s012.py` (no cache, no solver), checks every certificate in
integer arithmetic, and passes in ~11s (`verify_all.log`):

```
r6:   |S|=8403  bound=0.673360 <1  OK
rge8: |S|=28270 bound=0.774140 <1  OK
initial alive (r in 1,2,3,4,5,7): 20965
sequential certs: 218 certs, eliminated 16852 cols, worst bound 0.999716 <1, alive now 4113  OK
farkas: alive=4113 obj/Q=-14.311300 <0, min_lhs_alive=0 >=0  OK
ALL CHECKS PASS: no integer aggregate for double=0 (D>=4).
```

## Proof chain

Certificate form throughout: integers Y (91 eq rows), Z≥0 (220 ub rows), Q>0,
lhs = EmᵀY + UmᵀZ, obj = beᵀY + buᵀZ. For x≥0, Em x=be, Um x≤bu:
lhsᵀx = obj' ≤ obj (Z≥0). Hence lhs ≥ Q·1_S on the support of x and obj<Q
implies mass_S(x) < 1; lhs ≥ 0 on the support and obj<0 is impossible.

1. **r-class elimination** (from primal/, re-verified here): r=6 mass ≤0.673360,
   r≥8 mass ≤0.774140, so integer x is supported on r∈{1,2,3,4,5,7}:
   **20,965 alive cols** (r1:14, r2:137, r3:659, r4:1914, r5:4306, r7:13935).
2. **218 sequential subset-mass certificates** (`certs.jsonl` + `cert_cols.npz`),
   each eliminating one whole (p,r,e,q,t) class: cert checked against the
   alive set at its point in the sequence (lhs≥Q on the class, lhs≥0 on the
   rest of alive, obj<Q), then the class is removed.
   20,965 → **4,113 alive** (r1:14, r2:137, r3:659, r4:1229, r5:1301, r7:773;
   eliminated by r: r7 13,162, r5 3,005, r4 685). Worst bound 0.999716;
   193 certs bound <0.9, 23 in [0.9,0.99), 2 ≥0.99. Q=10⁵ for 214 certs,
   10⁶ for 2, 10⁸ for 2. Alive hash `cfcb5af114c1a5dc` (`alive_final.npy`).
3. **Rational Farkas certificate** (`cert_farkas.json`, Q=10⁴, obj_num=−143113,
   delta=8): lhs≥0 on all 4,113 remaining cols, obj/Q=−14.3113<0.
   So the LP relaxation restricted to the remaining alive set is already
   empty — no x≥0 at all, a fortiori no integer aggregate. ∎

Remaining gap: **none** for double=0 aggregate infeasibility, modulo
`verify_s012.py`'s profile/coeff definitions being the intended model
(the same basis as the S012 witness check) and the verifier's asserted
int64 overflow bound (col_abs_max=457, checked per cert; objectives in
Python big ints).

## How the elimination round went (exact counts)

One round, scheme (p,r,e,q,t) — 651 classes on the alive set, processed
largest-first, warm-started HiGHS (1 thread, alive-only columns), each
elimination rationalised from the LP dual (round at Q, repair via the two
parity-count eq rows, as in primal/rational_cert.py) and exact-checked
before acceptance. Dual-pool screening: duals with obj<2.5 were pooled;
183 of 218 eliminations were certified from a pooled dual without a new LP
solve (exact cert still checked per elimination).

- Classes processed before LP infeasibility: 233 of 651
- Eliminated: 218 classes / 16,852 cols (35 via fresh LP dual, 183 via dual pool)
- Survivor classes with LP max mass ≥1: 15 (largest: (0,7,0,0,4) and
  (1,7,0,0,4), 83 cols each; all 15 are e=q=0 classes)
- Witness-mass skips: 0 (largest-first order reached infeasibility first;
  42/46 witness support cols still alive at the end)
- LP solves: 51 (incl. the final infeasible one); round wall ~30s under load
- Earliest infeasible cert prefix: 215 certs (alive 4,182; floating LP check
  only — the Farkas cert above is for the full 218-cert remainder, 4,113)

K-pattern refinement, (r,e,q,t) coarsening, branch trees and CG cuts were
not needed: (p,r,e,q,t) classes already kill the LP. The mechanism is that
low-mass classes contain enough witness-support-adjacent columns that
removing them (as integrality forces) empties the LP polytope.

## OBBT bounds on initial alive set (floating, `obbt_bounds.json`)

Coarser schemes cannot eliminate: (p,r) LP max masses range 4.23 (p1r4) to
74.18 (p1r3); r masses r1 18.79, r2 124.90, r3 128.29, r4 12.85, r5 16.69,
r7 13.48 (integer bounds = floors). Special types: A≤2.000, u≤35.740,
B=u+z+v≤35.740, pure≤77.753, srcK137≤8.523, e≥1 mass =16.000,
maxK≤4 ≤163.77; already-zero masses: z, v, leaf128, e=2 (the double row),
maxK≥8 (all LP max 0.000 on alive set).

## CP-SAT proof logging (checked; not needed, and not sufficient alone)

OR-Tools 9.15.6755 SatParameters does have `output_lrat_proof` /
`check_lrat_proof` (also DRAT variants), contrary to the earlier "LRAT NA".
But the proof filename prefix is the C++ absl flag
`--cp_model_lrat_output_prefix`, not exposed in Python; `cpsat_lrat.py`
sets it by calling `absl::ParseCommandLine` via ctypes (sret first arg).
Results (1 worker, feasibility):

| model | presolve | status | time | LRAT_status | proof size |
|---|---|---|---|---|---|
| alive 20,965 | on | INFEASIBLE | 4.36s | VALID_WITH_ASSUMED_CLAUSES | 377 B |
| final 4,113 | on | INFEASIBLE | 0.45s | VALID_WITH_ASSUMED_CLAUSES | 263 B |
| final 4,113 | off | INFEASIBLE | 0.22s | VALID_WITH_ASSUMED_CLAUSES | 149 B |

The exported LRAT (protobuf `LratProofStep` stream) is near-vacuous
(26 steps, 1 imported clause for alive0): the linear-constraint encoding
clauses are *assumed*, not derived, so LRAT alone does not make CP-SAT
proof-carrying for this model. The rational chain above supersedes it.
(Cross-check value: CP-SAT independently confirms infeasibility, 1 worker,
4.36s on the full alive set.)

## Files (all in exactify/)

- `verify_all.py` / `verify_all.log` — independent exact verifier (the proof checker)
- `certs.jsonl` (359 KB) + `cert_cols.npz` (188 KB) — 218 sequential subset certs
- `cert_farkas.json` — Farkas cert for the 4,113-col remainder
- `alive_final.npy`, `state.json` — final alive set + round record
- `engine.py` (LP + rational cert + cert store), `eliminate.py` (rounds;
  schemes pr/reqt/preqt/prK/rK/refine:<feat> implemented, only preqt needed),
  `farkas.py` (dual-ray extraction + rationalisation), `round_preqt.log`
- `obbt_bounds.py/.json/.log` — OBBT subset masses
- `cpsat_lrat.py`, `cpsat_lrat_*.log`, `lrat_*.bin` — CP-SAT LRAT investigation

Local only, no repo writes, ≤1 solver thread per run, well under memory cap.
Column indices everywhere = order of `verify_s012.profiles()`.
