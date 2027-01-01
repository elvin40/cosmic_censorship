#!/bin/bash
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../.venv/bin/python instant3.py 3 260 240 -.02 .02 "1.97 -1.5 .79 4.2" "2.0 -1.4 .785 4.5" > logs/inst3_c1.log 2>&1 &
../.venv/bin/python instant3.py 3 360 240 -.02 .02 "1.97 -1.5 .79 4.2" > logs/inst3_c2.log 2>&1 &
wait
