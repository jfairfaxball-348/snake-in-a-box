# Snake-in-a-box Q9 — certificate package for s(9) ≤ 239

Exact-certificate package assembled 2026-12-20 for independent checking.
Local artefacts only; nothing here has been written to the project
repository or submitted anywhere.

## Claim and level

No integer profile-count aggregate exists in either endpoint case
(`double=0`, D≥4; `double=2`, D=2) of the S012 system (57,638 profiles,
91 equality rows, 220 inequality rows), so there is no 241-vertex snake
and s(9) ≤ 239 edges, subject to the S012 geometric necessary conditions.
The aggregate-infeasibility step is machine-checked exact integer
arithmetic (283 certificates: 221 + 62). The geometry is human-derived
and human-audited (`AUDIT.md`), not Lean-formalised, with no external
peer review. See `snake-q9-upper-bound-239.md` for the full statement.

## Contents

- `verify_s012.py` — S012 system definition (profiles, `coeff`,
  `eqcoef`); byte-identical to the repository copy at head `a0f9b142`
  (SHA-256 in `MANIFEST.sha256`; audit records
  `ae8864b7cf2ebcc4ae7a9b8b251716c8eb4c4cdba1638349295d9eab64efd21c`).
- `primal/cert_r6.json`, `primal/cert_rge8.json` — the 2 initial D≥4
  subset-mass certificates (r=6 mass ≤ 0.673360; r≥8 mass ≤ 0.774140).
- `exactify/certs.jsonl` — 218 sequential D≥4 subset-mass certificates.
- `exactify/cert_cols.npz` — eliminated column subsets for those 218
  certificates, as used by the verifier; `exactify/cert_cols.json` is
  the same data exported as plain JSON for inspection.
- `exactify/cert_farkas.json` — D≥4 Farkas certificate
  (obj/Q = −14.3113 on the 4,113 surviving columns).
- `exactify/verify_all.py` — D≥4 verifier (221 certificates total).
- `d2cert/cert_package_d2.json` — all 62 D=2 certificates
  (3 initial + 58 conditional + 1 Farkas) with row keys `ek`/`uk`.
- `d2cert/verify_package_d2.py` — D=2 verifier.
- `ROW-WEIGHTS.md`, `row-weights.json`, `row-weights.csv` — which of
  the 311 rows carry nonzero dual weight in any of the 283
  certificates, per case and family, and the intersection with
  never-exercised rows under the definition stated there.
- `AUDIT.md`, `snake-q9-upper-bound-239.md` — audit and presentation.
- `exactify/SUMMARY.md`, `d2cert/SUMMARY.md` — original session notes.
- `MANIFEST.sha256` — SHA-256 of every other file in the package.

Certificate form: integers `Y` (91 equality rows), `Z ≥ 0`
(220 inequality rows), `Q > 0`; `lhs = EmᵀY + UmᵀZ`,
`obj = beᵀY + buᵀZ`. Row order is the `ek`/`uk` order recorded in the
certificate files. Column indices are the order of
`verify_s012.profiles()`.

## Verify

Requirements: Python 3 with `numpy` and `scipy` (the D=2 verifier uses
`numpy` only; no solver is trusted or needed).

```sh
cd exactify
python3 verify_all.py
# expected final lines:
#   farkas: alive=4113 obj/Q=-14.311300 <0, min_lhs_alive=0 >=0  OK
#   ALL CHECKS PASS (...): no integer aggregate for double=0 (D>=4).

cd ../d2cert
python3 verify_package_d2.py cert_package_d2.json
# expected final lines:
#   after batch1: alive=309
#   farkas: alive=309 min_lhs_alive=0 obj_num=-199610661 Q=1000000
#   EXACT CERTIFICATE VALID: no integer solution with double=2 (D=2).
```

Both were rerun from a clean copy of this package on 2026-12-20 and
passed (D≥4 in about 11 s; D=2 in about 42 s). Each verifier rebuilds
the profile system from `../verify_s012.py` in integers and checks
every certificate from scratch; objectives are Python big integers and
the int64 intermediate bound is asserted per certificate.

Check the manifest with:

```sh
sha256sum -c MANIFEST.sha256
```
