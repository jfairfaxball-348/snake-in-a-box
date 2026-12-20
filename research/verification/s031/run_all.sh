#!/usr/bin/env bash
# S031 verification of the Muse s(9) <= 239 certificate package. Rebuilds every log in logs/.
# Needs Python 3; numpy + scipy only for the LP consistency checks (lp_mass, exact_step1, drop_test).
# Real-snake tests need ./inputs (run fetch_inputs.sh first). About 20 minutes on one core.
# No snake or coil search; the LPs are over the S012 profile aggregate only (as in S010-S012).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
(cd muse_package && sha256sum -c MANIFEST.sha256)          > logs/manifest.log
sha256sum muse_package/verify_s012.py ../verify_s012.py     > logs/system_identity.log
python3 -I indep_verify.py                                   > logs/indep_verify.log      # all 283 certificates, pure integers
python3 captable_indep.py                                    > logs/captable_indep.log    # closure capacity table re-enumerated
python3 lp_mass.py                                           > logs/lp_mass.log           # step-1 LP maxima (float, consistency)
python3 exact_step1.py                                       > logs/exact_step1.log       # own exact step-1 certificates
python3 realsnake.py inputs 161                              > logs/realsnake.log         # 28,944 genuine snakes
python3 drop_test.py lateral,lateral_all                     > logs/drop_lateral.log      # are these families needed?
python3 drop_test.py g3,g3all                                > logs/drop_g3.log
python3 drop_test.py lateral,lateral_all,g3,g3all            > logs/drop_four.log
sha256sum logs/*.log logs/*.json > logs/SHA256SUMS
echo done
