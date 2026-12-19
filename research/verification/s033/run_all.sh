#!/usr/bin/env bash
# S033 verification: rebuilds every log in logs/.  Deterministic; about 6 minutes in total (the Q6 2-regular
# exact-half enumeration takes about 3 minutes, layering.py about 2 minutes).
# Computation is restricted per AGENTS.md (S028/S032): exact identities and spectra on all subsets of Q3/Q4, the
# 15,360 labelled 14-vertex Q5 snakes (S029 enumerator), complete enumeration of exact-half sets of Q4-Q6 (a stated
# lemma about small cubes, n <= 6), explicit rule-defined objects in Q_n for n <= 10 (eight-cycle halves, Q5 snakes
# placed in Q_n, Taylor-type layer schemes), and exact rational arithmetic on closed-form bounds.  No snake or coil
# search in any cube, no SAT/ILP, no stochastic or open-ended search.  Every hand-proved statement of the S033 report
# is checked by an independent brute force; computer-assisted statements are labelled as such in the report.
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s033build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_count" ../s029/lf_count.c                        # S029 independent enumerator (unchanged)
gcc -O2 -o "$BUILD/exact_half" exact_half.c
"$BUILD/lf_count" 5 14 1 > "$LISTS/lf5_V14_k1.txt" 2>/dev/null          # all 15,360 labelled 14-vertex snakes of Q5
"$BUILD/exact_half" 4 0                            > logs/exact_half_q4_deg2.log
"$BUILD/exact_half" 5 0 "$LISTS/half5_deg2.txt"    > logs/exact_half_q5_deg2.log
"$BUILD/exact_half" 5 1                            > logs/exact_half_q5_2reg.log
"$BUILD/exact_half" 6 1 "$LISTS/half6_2reg.txt"    > logs/exact_half_q6_2reg.log
python3 moments.py "$LISTS"       > logs/moments.log        # Theorem 1 (general moment identities) and closed forms
python3 spectral.py "$LISTS"      > logs/spectral.log       # Theorem 3 (spectral complement theorem, CDI)
python3 barrier.py                > logs/barrier.log        # Theorem 2 (eight-cycle half) and BHS constraint values
python3 huang_general.py "$LISTS" > logs/huang_general.log  # Theorem 4 (weighted isolated augmentation, all n)
python3 layering.py               > logs/layering.log       # Theorem 5 (layered joining), Taylor scheme, calibration
for f in logs/moments.log logs/spectral.log logs/barrier.log logs/huang_general.log logs/layering.log; do
  grep -q "ALL CHECKS PASS" "$f" || { echo "FAIL: $f"; exit 1; }
done
grep -q "195 sets" logs/exact_half_q6_2reg.log || { echo "FAIL: exact_half_q6_2reg"; exit 1; }
sha256sum logs/*.log > logs/SHA256SUMS
rm -rf __pycache__
echo done
