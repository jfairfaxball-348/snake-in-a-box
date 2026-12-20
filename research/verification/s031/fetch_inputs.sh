#!/usr/bin/env bash
# Fetch the public Q9 witnesses used by realsnake.py into ./inputs, pinned by git blob SHA.
# Same pinned blobs as research/verification/s027/fetch_inputs.py (not vendored: the Caltech
# repository has no licence file). Uses anonymous shallow git clones of the two public repositories.
set -euo pipefail
cd "$(dirname "$0")"
W="${TMPDIR:-/tmp}/s031fetch"; rm -rf "$W"; mkdir -p "$W" inputs
git clone -q --depth 1 https://github.com/daniel-munro/leaps-in-bounds "$W/lib"
GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 https://github.com/Math-AI-Caltech/Snake-in-the-Box "$W/caltech"
pin() { # repo file blob-sha destination
  local got; got=$(git -C "$1" hash-object "$2")
  [ "$got" = "$3" ] || { echo "blob mismatch for $2: $got"; exit 1; }
  cp "$1/$2" "inputs/$4"; }
pin "$W/lib" certificates/snake-in-the-box/snake-in-the-box-9-lower-191.txt 3da7200fece0780a94fe16fc64ed65cf218c2930 s9-lower-191.txt
pin "$W/caltech" record_coils.csv 524b75cf899b1b120291997809d18409694fdbdd record_coils.csv
pin "$W/caltech" beam_anchor_dim9_190.csv ae26bcfe5aa5bc63862336ca16d227fd380e0269 beam_anchor_dim9_190.csv
echo "fetched 3 pinned inputs into $(pwd)/inputs"
