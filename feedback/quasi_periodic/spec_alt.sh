#!/bin/bash
# third and fourth grids for the decaying rates
export OMP_NUM_THREADS=2
while read g n; do echo "ALT $g"; rm -f data/specalt_$n.json; ALT=$g ../.venv/bin/python spec.py $n 12; done <<L
8,20,.1 s1B
20,9,.05 s1B
18,20,.04 s2B
18,20,.08 d31B
18,20,.08 d21B
20,22,.02 s3B
L
