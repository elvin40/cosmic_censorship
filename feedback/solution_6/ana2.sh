#!/bin/bash
# after ana.sh: outer product on the new grids of solutions 3 and 4, and doubled time resolution for solution 6
P=../.venv/bin/python; export LAB=6 TH=0 SM=1 OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
for a in s3D:.5 s4D:.5 s6A:1; do f=logs/two_${a/:/_}.log; [ -f $f ] || { $P two.py $a 1 1e-06,.1 .5 > $f.part && mv $f.part $f; }; done
for s in s3D s4D; do for t in quotker attack2 hilbert; do f=logs/${t}_$s.log; [ -f $f ] && continue; case $t in quotker) $P quotker.py $s:.5;; attack2) $P attack2.py $s:.5 .5 .1;; hilbert) $P hilbert.py $s 1.0 1.7 1;; esac > $f.part && mv $f.part $f; done; done
