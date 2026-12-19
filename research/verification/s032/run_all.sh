#!/usr/bin/env bash
# S032 verification: rebuilds every log in logs/.  Deterministic.
# Computation is restricted to Q3-Q5 objects, Q4 half-cube labellings (bounded local checks of stated lemmas) and a
# placement count of four vertices in Q6, per AGENTS.md (S028): no snake or coil search in Q6 or above, no SAT/ILP,
# no stochastic or open-ended search.  Every check is an independent brute force of a lemma proved by hand in the
# S032 report, except c3_structure.py, which records computer-assisted structure (labelled as such in the report).
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${TMPDIR:-/tmp}/s032build"; LISTS="$BUILD/lists"; mkdir -p "$BUILD" "$LISTS" logs
gcc -O2 -o "$BUILD/lf_count" ../s029/lf_count.c                       # S029 independent enumerator (unchanged)
"$BUILD/lf_count" 5 14 1 > "$LISTS/lf5_V14_k1.txt" 2>/dev/null         # all 15,360 labelled 14-vertex snakes of Q5
python3 letter_once.py "$LISTS"  > logs/letter_once.log    # Theorem 1.1 (letter-once lemma) case A / case B checks
python3 c3_structure.py          > logs/c3_structure.log   # Proposition 2.1 (Q6 c = 3 F-side families, partner rule)
python3 huang_load.py "$LISTS"   > logs/huang_load.log     # Section 4: row-sum identity, singleton loads, weights
python3 q7_free0.py              > logs/q7_free0.log       # Proposition 3.1 (Q7 free-O = 0 classification)
grep -q "ALL CHECKS PASS" logs/letter_once.log logs/c3_structure.log logs/huang_load.log logs/q7_free0.log
for f in logs/*.log; do grep -q "ALL CHECKS PASS" "$f" || { echo "FAIL: $f"; exit 1; }; done
sha256sum logs/*.log > logs/SHA256SUMS
rm -rf __pycache__
echo done
