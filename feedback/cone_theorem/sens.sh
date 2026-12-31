#!/bin/zsh
# margins on perturbed backgrounds h+delta*p, sup|p_x|=1 (see state.py, PERT). args: solution names
cd ${0:a:h}; export LAB=6 N0=200 OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
for s in "$@"; do for w in 3 30; do for j in 0 2; do for d in 0.001 0.01 -0.01 0.1; do f=logs/p_${s}_${d}_${j}_${w}.log; grep -q surplus $f 2>/dev/null || PERT=$d,$j,$w ../.venv/bin/python marg1.py $s:.5 > $f 2>&1; done; done; done; done
