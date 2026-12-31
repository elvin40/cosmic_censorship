#!/bin/sh
# 12 parallel searches; the scripts append to logs/search_*.txt
for a in "2 amp 90 0" "3 amp 90 0" "5 amp 60 0" "2 amp 90 1" "3 amp 90 1" "2 b 70 0" "3 b 70 0" "2 m:3 70 0" "3 m:3 70 0" "2 m:1 60 0" "2 dth 60 0" "3 dth 60 0"; do ../.venv/bin/python search.py $a & done
wait
