#!/bin/bash
# third pass: the five starts from solution 3 that failed twice, domain factor 2 and 3, finer grid
export OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 EPS=.02 DT=.0006 M=200
for k in 1 3 6 7 9; do l=$(grep " s3_$k " edge_list.txt); set -- $l; for p in 2 3; do echo "$p $1 $2_p$p 6"; done; done > edge_list3.txt
xargs -P 10 -L 1 sh -c 'PAD=$0 ../.venv/bin/python edge.py "$1" "$2" "$3"' < edge_list3.txt > logs/edge3.log 2>&1
