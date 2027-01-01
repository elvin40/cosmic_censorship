#!/bin/bash
# quantities of CENTER_TOOLS and CONE_LONG_PERIOD for the states given; finished parts are not repeated. usage: ana.sh ref state...
P=../.venv/bin/python; export LAB=6 TH=0 SM=1 OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; ref=$1; shift
r() { f=logs/$1.log; shift; [ -f $f ] || { "$@" > $f.part 2>&1 && mv $f.part $f; }; }
for s in "$@"; do
 r two_${s}_$ref $P two.py $s:$ref 1 1e-06,.1,.3,.4 0,.5
 [ $ref = .5 ] || continue
 r quotker_$s $P quotker.py $s:.5
 r attack2_$s $P attack2.py $s:.5 .5 .1
 r hilb_$s $P hilbert.py $s 1.0 1.7 1
 r core_$s $P core.py $s 0,.5,1
 r img_$s $P cone.py image $s .9 1.7 0:2.2:-3.5:5
 r qimg_$s $P quot.py image $s 1.0 1.7 0:2.2:-1:4
 r phases_$s $P phases.py $s:.5
done
