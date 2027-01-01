# final tables (moving.py: exit constant GX=.8); bash run.sh   (CACHE = directory for propagators outside the repository, default: system temp)
P=../.venv/bin/python; export OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
mkdir -p ${CACHE:=/tmp/qj_cache}; export CACHE
par(){ out=$1; shift; : > $out; i=0; for n in $NAMES; do ( "$@" $n > $CACHE/p_$n.txt 2>/dev/null ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait; for n in $NAMES; do cat $CACHE/p_$n.txt >> $out; done; }
NAMES="2 3 4 5 6 7" par logs/join_early.log $P join.py -1 50 p4,p6,p8,p10 h,R,b
NAMES="2 3 4 5 6 7" par logs/join_15.log $P join.py -1.5 50 p4,p6,p8,p10 h,R,b
NAMES="2 3 4 5 6 7" par logs/join_2.log $P join.py -2 50 p4,p6,p8,p10,p12 h,R,b
NAMES="2 3 4 5 6 7" par logs/join_25.log $P join.py -2.5 50 p6,p8,p10,p12 h,R,b
NAMES="3f 4f 5A 5f 6C 6f 7A 7f" par logs/join_2_grids.log $P join.py -2 70 p10 h,R,b
NAMES="21f 31f 41f 51f 61f 32f" par logs/join_2_drift.log $P join.py -2 50 p4,p8,p10 h,R,b
export AXES=b,h FL=1e-3 SG=.15 AMX=8 KINDS=E,id,LR GX=.8
NAMES="3 4 5 6 7" par logs/moving.log $P moving.py 96 2 -2 50
AXES=b KINDS=E,id NAMES="5f 6f 7A" par logs/moving_grids.log $P moving.py 96 2 -2 70
AXES=b KINDS=E,id NAMES="5" par logs/moving_step.log $P moving.py 96 1 -2 50
AXES=b KINDS=E,id NAMES="2g 21f 31f 41f 51f 61f 32f" par logs/moving_heldout.log $P moving.py 96 2 -2 50
GX=.4 AXES=L,T,v,R KINDS=E,id NAMES="3 4 5 6 7" par logs/moving_axes.log $P moving.py 96 2 -2 50
NAMES="3 5 7" par logs/check.log $P check.py
