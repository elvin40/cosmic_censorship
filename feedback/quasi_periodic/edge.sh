#!/bin/bash
# all evolutions of Section 4; six processes; edge.py resumes after each stage
export OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
xargs -P 6 -L 1 ../.venv/bin/python edge.py < edge_list.txt > logs/edge.log 2>&1
