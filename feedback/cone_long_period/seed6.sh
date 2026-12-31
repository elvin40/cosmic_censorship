#!/bin/bash
# start for solution 6: first on a uniform mesh, then on the mesh adapted to it
export HX=${1:-11.176} NDN=1024 NT=4000 THIN=2 OMP_NUM_THREADS=8; P=../.venv/bin/python; S="s2B s3B s4C s5B"
$P seed.py y6u 128 30 16 .0005 300 6 $S && MESH=y6u $P seed.py y6 128 20 18 .0005 105 6 $S && $P tails.py y6 && rm st/y6u.npz
