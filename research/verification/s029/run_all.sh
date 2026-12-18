#!/usr/bin/env bash
# S029 verification: rebuilds every log in logs/.  Deterministic; total about 8 minutes on one core.
# Computation is restricted to dimensions <= 5 (and the bounded local geometry lemma in n <= 6), per AGENTS.md (S028).
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s029build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_count" lf_count.c
gcc -O2 -o "$BUILD/lf_layers" lf_layers.c
gcc -O2 -o "$BUILD/burnside" burnside.c
for n in 3 4 5; do "$BUILD/lf_count" $n > logs/lf_count_q$n.log; done            # method 1 (direct DFS)
for n in 4 5; do "$BUILD/lf_layers" $n > logs/lf_layers_q$n.log; done             # method 2 (layer pairs)
for n in 4 5; do diff <(grep -E '^(V=|total|Lambda)' logs/lf_count_q$n.log) \
                      <(grep -E '^(V=|total|Lambda)' logs/lf_layers_q$n.log) > /dev/null && echo "Q$n: methods agree"; done | tee logs/lf_agreement.log
for vk in "14 1" "14 2" "15 3" "14 3" "13 2"; do set -- $vk
  "$BUILD/lf_count" 5 $1 $2 > "$LISTS/lf5_V$1_k$2.txt" 2>/dev/null; done
( for vk in "14 1" "14 2" "15 3"; do set -- $vk
  echo "Q5 V=$1 k=$2: $("$BUILD/burnside" < "$LISTS/lf5_V$1_k$2.txt")"; done ) > logs/burnside_q5.log
python3 q5_checks.py > logs/q5_checks.log
python3 q6_c2_hand.py "$LISTS" > logs/q6_c2_hand.log
python3 q6_certificate.py "$LISTS" > logs/q6_certificate_summary.log
python3 q6_crosscheck.py "$LISTS" > logs/q6_crosscheck.log
python3 baseline.py > logs/baseline.log
sha256sum logs/*.log logs/*.txt > logs/SHA256SUMS
echo done
