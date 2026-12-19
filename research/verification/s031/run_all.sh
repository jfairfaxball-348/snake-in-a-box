#!/usr/bin/env bash
# S031 verification: rebuilds every log in logs/.  Deterministic.
# Computation is restricted to Q3-Q5 objects, Q4/Q5 half-cube configurations (bounded local checks and saturation
# trees), and the verification of explicit objects in Q6/Q7 built from Q5 lists, per AGENTS.md (S028):
# no snake or coil search in Q6 or above, no SAT/ILP, no stochastic or open-ended search.
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s031build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_count" ../s029/lf_count.c                       # S029 independent enumerator (unchanged)
for vk in "14 1" "13 1" "14 2" "15 3"; do set -- $vk
  "$BUILD/lf_count" 5 $1 $2 > "$LISTS/lf5_V$1_k$2.txt" 2>/dev/null; done
python3 q5_structure.py "$LISTS"   > logs/q5_structure.log      # Prop 1.1, Lemma 1.2, Theorem 1.3 check, c=2 letter classes
python3 balance_check.py "$LISTS"  > logs/balance_check.log     # Lemma 2.2 (typed balance identity) red-team, Q3-Q5
python3 lemma_w.py                 > logs/lemma_w.log           # Lemma 2.3 (Lemma W) + W-tests (negative) for c=3, c=4
python3 q6_c3_residual.py          > logs/q6_c3_residual.log    # Proposition 2.6 (c=3 residual after the hand lemma)
python3 q6_v2.py -v                > logs/q6_v2_tree.txt        # engine v2 (R1-R5) reruns of the S030 Q6 families
python3 q6_c2_endpoint.py          > logs/q6_c2_endpoint.log    # engine v2, c=2 with an F-pick seeded as endpoint
python3 engine_control2.py "$LISTS" > logs/engine_control2.log  # engine v2 soundness/completeness control in Q5
python3 huang_square.py "$LISTS"   > logs/huang_square.log      # Lemma 4.1 checks, Q5 exact calibration, Q6/Q7 objects
sha256sum logs/*.log logs/*.txt > logs/SHA256SUMS
echo done
