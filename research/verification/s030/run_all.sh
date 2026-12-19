#!/usr/bin/env bash
# S030 verification: rebuilds every log in logs/.  Deterministic; about 20 minutes on one core.
# Computation is restricted to Q3-Q5 objects and Q4/Q5 half-cubes (bounded local saturation trees), per AGENTS.md (S028):
# no snake or coil search in Q6 or above, no SAT/ILP, no stochastic or open-ended search.
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s030build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_proj_check" lf_proj_check.c
gcc -O2 -o "$BUILD/lf_count" ../s029/lf_count.c                       # S029 independent enumerator (unchanged)
for vk in "14 1" "13 1" "14 2" "15 3"; do set -- $vk
  "$BUILD/lf_count" 5 $1 $2 > "$LISTS/lf5_V$1_k$2.txt" 2>/dev/null; done
{ "$BUILD/lf_proj_check" 3 1; "$BUILD/lf_proj_check" 4 1; "$BUILD/lf_proj_check" 5 11; } > logs/lf_proj_check.log   # Lemmas 2.1, 2.3
python3 q5_residual.py            > logs/q5_residual.log           # Lemmas 3.3, 3.4 (Theorem 3.1 cross-check)
python3 recursion.py              > logs/recursion.log             # Theorem 2.6 table
python3 recursion_barrier.py      > logs/recursion_barrier.log     # Theorem 2.8, per-c tables (sections 5-6)
python3 lf_constructions.py      > logs/lf_constructions.log      # Lemma 2.9 (objects verified), Theorem 2.10 (barrier)
python3 engine_control.py "$LISTS" > logs/engine_control.log       # saturation engine soundness/completeness in Q5
python3 q6_c2.py  -v              > logs/q6_c2_tree.txt            # Theorem 4.2, c = 2 (full case tree)
python3 q6_c34.py -v              > logs/q6_c34_tree.txt           # Theorem 4.2, c = 3, 4 (full case trees)
grep -E "configurations" logs/q6_c2_tree.txt logs/q6_c34_tree.txt | sed 's/^logs\///' > logs/q6_certificate_summary.log
python3 huang_slack.py "$LISTS"   > logs/huang_slack.log           # Lemma 6.3 calibration (evidence only)
sha256sum logs/*.log logs/*.txt > logs/SHA256SUMS
echo done
