#!/bin/zsh
# final margins: g=3, gamma=6, beta=.5, w0=.05; one log per case, finished cases are skipped
cd ${0:a:h}; export LAB=6 OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
for c in "$@"; do f=logs/fin_${c/:/_}.log; grep -q "closes up" $f 2>/dev/null || ../.venv/bin/python margins.py 3 .5 .05 $c > $f 2>&1; done
