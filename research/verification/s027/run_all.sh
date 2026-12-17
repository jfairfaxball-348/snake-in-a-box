#!/usr/bin/env bash
# Reproduce every S027 computation. Requires cargo, python3, gh. Logs go to logs/.
set -euo pipefail
cd "$(dirname "$0")"
[ -d inputs ] || python fetch_inputs.py
cargo build --release -q
B=./target/release/sib
I=inputs
L=logs
$B verify $I/s9-lower-191.txt              >  $L/verify.log
$B verify $I/coil192.txt                   >> $L/verify.log
python projection_check.py $I/s9-lower-191.txt > $L/projection_191.log
for s in 7 11 12 13; do python validate_brute.py $s $B; done > $L/validate_brute.log
python symmetric_brute.py 5                > $L/symmetric_brute.log
python c1_pairs_brute.py 5                 > $L/c1_pairs_brute.log
for k in 3 4 5 6; do $B doubling $I/s9-lower-191.txt $k 4000000000; done > $L/doubling.log
for k in 3 4 5 6; do $B coild $I/s9-lower-191.txt $k 4000000000; done    > $L/coil_doubling.log
for k in 4 5 6 7; do $B revsym $I/s9-lower-191.txt $k 4000000000; done   > $L/revsym_even.log
for k in 4 5 6 7; do $B revodd $I/s9-lower-191.txt $k 4000000000; done   > $L/revsym_odd.log
$B bridge $I/s9-lower-191.txt 50 2000000000 > $L/record191_bridge50.log
$B ends   $I/s9-lower-191.txt 40 2000000000 > $L/record191_ends40.log
$B plateau $I/coil192.txt 32 400000000      > $L/coil192_plateau32.log
$B close $I/s7.txt 20 100000000             > $L/close_s7.log
$B close $I/s8.txt 24 100000000             > $L/close_s8.log
$B close $I/s9-lower-191.txt 24 100000000   > $L/close_s191.log
ls $I/b190/*.txt | xargs -P 14 -I{} sh -c "$B bridge {} 44 400000000 | tail -1 | sed 's|^|{} |'" > $L/beam190_bridge44.log
ls $I/b190/*.txt | xargs -P 14 -I{} sh -c "$B ends {} 24 200000000 | tail -1 | sed 's|^|{} |'"   > $L/beam190_ends24.log
python half_relation.py 100                 > $L/beam190_half_relation.log
$B coilcut $I/coil192.txt 48 3000000000     > $L/coil192_coilcut48.log
echo done
