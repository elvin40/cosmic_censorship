#!/bin/bash
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
p=../.venv/bin/python
$p instant3.py 3 140 240 -.06 .06 "2.006 -1.513 .765 4.5" "2.006 -1.513 .765 6" "2.0 -1.7 .8 5" > logs/inst3_b1.log 2>&1 &
$p instant3.py 3 140 240 -.06 .06 "2.006 -1.4 .765 4.5" "1.95 -1.6 .8 4.5" "2.03 -1.6 .78 4" > logs/inst3_b2.log 2>&1 &
$p instant3.py 3 140 240 -.06 .06 "2.006 -1.6 .79 4.2" "1.97 -1.5 .79 4.2" "1.98 -1.3 .78 5" > logs/inst3_b3.log 2>&1 &
$p instant3.py 3 140 240 -.06 .06 "2.006 -1.513 .79 5" "1.96 -1.6 .79 3.8" "1.98 -1.55 .78 4.2" > logs/inst3_b4.log 2>&1 &
wait
