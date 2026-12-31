#!/bin/bash
# control of branch.py with a larger domain (35 % outside C)
export OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
for s in s1B s2B; do PAD=1.35 ../.venv/bin/python branch.py $s .1,.01 ; done
