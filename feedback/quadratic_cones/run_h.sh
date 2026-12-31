#!/bin/sh
SCAN=1; export SCAN
for a in "1f 26 8" "2 60 8" "3 70 8" "4 80 8" "5 90 8" "32 60 8" "21 50 8" "51 50 8"; do set -- $a; ../.venv/bin/python hmap.py $a > logs/scan_$1.log 2>&1 & done
wait
