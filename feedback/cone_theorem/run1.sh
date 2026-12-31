#!/bin/zsh
# one log per case; finished cases are skipped. args: name:ref:N0
cd ${0:a:h}; export LAB=6 OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
for c in "$@"; do f=logs/m_${c//:/_}.log; grep -q surplus $f 2>/dev/null || N0=${c##*:} ../.venv/bin/python marg1.py ${c%:*} > $f 2>&1; done
