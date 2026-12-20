#!/usr/bin/env bash
# S034 verification: rebuilds every log in logs/.  Deterministic; about 5 minutes in total (the Q6 2-regular
# exact-half enumeration of S033 takes about 3.5 minutes; everything else under a minute).
# Computation is restricted per AGENTS.md (S028/S032/S033 rules): exact local identities on all subsets of Q4 and on
# fixed pseudo-random subsets of Q5/Q6; complete enumerations in Q3-Q6 of stated lemmas (2-regular exact halves of
# Q5/Q6 [S033 enumerator, unchanged], all 2-regular induced subgraphs of Q5 [two_reg.c], the 15,360 labelled 14-vertex
# snakes of Q5 [S029 enumerator, unchanged], the 1,476 exact halves of Q5 with max degree <= 2); explicit rule-defined
# objects in Q_n for n <= 9 (square and octagon halves, parity products of small-cube splits, parity-product lifts of
# Q5 pairs); exact rational arithmetic.  No snake or coil search in any cube, no SAT/ILP, no stochastic search.
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s034build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_count" ../s029/lf_count.c          # S029 independent enumerator (unchanged)
gcc -O2 -o "$BUILD/exact_half" ../s033/exact_half.c      # S033 exact-half enumerator (unchanged)
gcc -O2 -o "$BUILD/two_reg" two_reg.c
"$BUILD/lf_count" 5 14 1 > "$LISTS/lf5_V14_k1.txt" 2>/dev/null
"$BUILD/exact_half" 5 0 "$LISTS/half5_deg2.txt" > logs/exact_half_q5_deg2.log
"$BUILD/exact_half" 5 1 "$LISTS/half5_2reg.txt" > logs/exact_half_q5_2reg.log
"$BUILD/exact_half" 6 1 "$LISTS/half6_2reg.txt" > logs/exact_half_q6_2reg.log
"$BUILD/two_reg" 4 0 > logs/two_reg_q4.log
"$BUILD/two_reg" 5 0 "$LISTS/q5_2reg_all.txt" > logs/two_reg_q5.log
python3 identities.py               > logs/identities.log        # Lemma 1.1 (local identity, every k)
python3 duality.py "$LISTS"         > logs/duality.log           # Theorem 1.3 (degree duality) and ingredients
python3 rigidity.py "$LISTS"        > logs/rigidity.log          # Section 2 (classification of 2-regular halves)
python3 stability.py "$LISTS"       > logs/stability.log         # Section 4 (2-regular sets)
python3 stability_paths.py "$LISTS" > logs/stability_paths.log   # Section 4 (max degree <= 2, snakes)
python3 barrier_data.py "$LISTS"     > logs/barrier_data.log      # Section 5 (evidence for Conjecture 5.2 only)
python3 calibration.py              > logs/calibration.log       # Section 6 (exact arithmetic)
for f in logs/identities.log logs/duality.log logs/rigidity.log logs/stability.log logs/stability_paths.log logs/calibration.log; do
  grep -q "ALL CHECKS PASS" "$f" || { echo "FAIL: $f"; exit 1; }
done
grep -q "195 sets" logs/exact_half_q6_2reg.log || { echo "FAIL: exact_half_q6_2reg"; exit 1; }
grep -q "26237" logs/two_reg_q5.log || { echo "FAIL: two_reg_q5"; exit 1; }
grep -q "^done" logs/barrier_data.log || { echo "FAIL: barrier_data"; exit 1; }
sha256sum logs/*.log > logs/SHA256SUMS
rm -rf __pycache__
echo done
