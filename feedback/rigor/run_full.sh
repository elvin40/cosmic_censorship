#!/bin/sh
# Full column test, both systems, 4 processes, resumable (finished lines are skipped). About 1 to 2.5 hours. Then coverage check and final constants.
set -e; cd "$(dirname "$0")"; mkdir -p res; P=.venv/bin/python
[ -f data/core2.npy ] || $P cols.py core cfg2.json
[ -f data/core2s.npy ] || SHARP=1 $P cols.py core cfg2s.json
for k in 0 1 2 3; do $P cols.py run cfg2.json list_far2.json res/main_$k.jsonl $k/4 & done; wait
for k in 0 1 2 3; do SHARP=1 $P cols.py run cfg2s.json list_far2s.json res/sharp_$k.jsonl $k/4 & done; wait
$P finish.py list_far2.json .95 res/main_?.jsonl; $P finish.py list_far2s.json .95 res/sharp_?.jsonl
echo "then: $P nk.py data/sol2_190x380.pkl 1.005 1.15 1,3,.3,1.1 Z B   with Z and B of the first line"
