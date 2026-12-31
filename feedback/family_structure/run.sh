#!/bin/sh
# Reads states of other reports, writes only here. survey.py skips a state whose out/<name>.json exists.
# out/p6.json was made from solution_6/st/p_2.npz (iterate of 2027-01-01, removed later by that run); replace it by the final state when it exists.
S=../cone_long_period/st
../.venv/bin/python survey.py s2A=$S/s2A.npz s2B=$S/s2B.npz s3A=$S/s3A.npz s3B=$S/s3B.npz s4B=$S/s4B.npz s4C=$S/s4C.npz s5A=$S/s5A.npz s5B=$S/s5B.npz t6c=$S/t6c.npz y7=$S/y7.npz d21B=$S/d21B.npz d31B=$S/d31B.npz d41B=$S/d41B.npz d51B=$S/d51B.npz d61B=$S/d61B.npz d61A=$S/d61A.npz d32B=$S/d32B.npz
for f in table laws eikonal limitop kmean complexpath; do ../.venv/bin/python $f.py > $f.log; done
