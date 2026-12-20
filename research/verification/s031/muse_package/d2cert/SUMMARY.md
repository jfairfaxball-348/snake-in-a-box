# D=2 exact integer-infeasibility certificate — CLOSED

**Result: exact, independently verifiable proof that the S012 profile system
with double=2 has no integer solution. No solver verdict is trusted in the
proof; CP-SAT/HiGHS were used only to find certificates.**

Verify (rebuilds profiles/coeff/eqcoef from `../verify_s012.py`, integer
arithmetic only, ~31s):
```
cd d2cert && python3 verify_package_d2.py cert_package_d2.json
# ... 61 certs OK ...
# after batch1: alive=309
# farkas: alive=309 min_lhs_alive=0 obj_num=-199610661 Q=1000000
# EXACT CERTIFICATE VALID: no integer solution with double=2 (D=2).
```
Negative control: tampering one Y entry by 1e7 makes the verifier fail
(assertion on that cert).

## Proof structure
System: x>=0 integer, 57,638 profile cols, 91 eq rows (target double=2),
220 ub rows. A dual certificate for a class C is integers Y (eq), Z>=0 (ub),
Q>0 with `Em^T Y + Um^T Z >= Q*1_C` on currently-alive cols and
`be^T Y + bu^T Z = obj < Q`; then class mass <= obj/Q < 1, so integer mass
is 0 and those cols vanish. Certificates obtained by rounding floating LP
duals (Q=1e8) with repair on the ('v',0,0)/('v',1,0) rows
(delta <= 51, as in primal/rational_cert.py).

- **Batch 0 (unconditional, LP max mass by r):**
  r6 <= 0.538027 (LPmax 0.537888, 8,403 cols),
  r8 <= 0.659301 (LPmax 0.659236, 12,698 cols),
  r9 <= 0.856220 (LPmax 0.856101, 15,572 cols).
  Alive: r in {1,2,3,4,5,7}, 20,965 cols.
  (`mass_by_class.py/log`, `cert_r{6,8,9}_d2.json`, `verify_certs_d2.py/log`)
- **Corroboration:** CP-SAT on the 20,965-col alive set: INFEASIBLE in 4.1s
  (2 workers). Not part of the exact proof. (`cpsat_alive_d2.py/log`)
- **Batch 1 (conditional on batch 0):** 1,527 candidate classes
  (feature subsets of p,r,e,q,t size<=3, plus n1,n2,n3,kmax,kmin,sumk,nhigh)
  tested by conditional LP max mass; 73 classes with mass<0.99, pruned to
  **58 certs** (max bound 0.974654) covering 20,656 cols.
  Alive: **309 cols**. (`elim_loop.py/log`, `elim_state.json`)
- **Farkas finish:** LP on the 309 alive cols is infeasible; dual ray
  rationalised (Q=1e6, delta=17): lhs_j>=0 on all 309 alive cols,
  obj_num=-199,610,661 < 0. Contradiction for any x>=0 supported on alive
  cols. (`make_package.py`)
- Package: `cert_package_d2.json` (125KB: 3+58 certs + Farkas, ek/uk keys).
  Note: elim_loop round 2 produced bogus classes from the infeasible LP
  (negative "lpmax"); they are excluded from the package.

## Earlier approaches (barriers, for the record)
- Witness support not forced: support-forcing dual LP objective >=38.13
  (LP polytope large). (`dual_cp.py/log`)
- Tableau Gomory: det B ~10^30.5, dense cuts; obj 1366.050->1373.573 in
  13 rounds/104 cuts, increments ~0.1/round — too slow. CG derivation
  validated exactly on synthetic MILPs. (`gomory_float.py/log`,
  `synthetic_test.py` PASS)
- Single-row CG cuts never separate (max viol ~1e-13). D=2 parity CG
  separation (exact MILP/CP-SAT) closes in 3 cuts to obj 1373.301, then
  no D=2 cut separates. (`singlerow_cg.py`, `cg_loop.py`, `cg_loop_D2.log`)
- HiGHS MIP root: presolve 257x46,809 (300 binary), conflicts grow,
  cuts few and in presolved space; 600s limit under load, no verdict.
  (`mip_cuts.py/log`)
- Special-var LP ranges: A vars fixed integer (0 and 2), u27=z25=v31=0 etc.
  (`ranges2.log`)

## Key files (all in d2cert/)
- `cert_package_d2.json`, `verify_package_d2.py`, `verify_package_d2.log`
- `make_certs.py`, `cert_r6_d2.json`, `cert_r8_d2.json`, `cert_r9_d2.json`,
  `verify_certs_d2.py/log`
- `mass_by_class.py/log`, `elim_loop.py/log`, `elim_state.json`,
  `make_package.py`, `alive309_ray.npz`
- `export_alive.py`, `alive_d2.json`, `cpsat_alive_d2.py/log`
- `common.py`, `lpmodel.py`, `model_cache.pkl` (builders; verifier does
  not use the cache)
