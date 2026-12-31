#!/bin/bash
# start for solution 7 from solutions 4, 5, 6 and 3; uniform mesh, then adapted mesh
export HX=${1:-13.003} NDN=1024 NT=4000 THIN=2 OMP_NUM_THREADS=4; P=../.venv/bin/python; S="s3B s4C s5B t6b"
$P seed.py y7u 128 36 16 .00016 300 6 $S && MESH=y7u $P seed.py y7 128 22 18 .00016 115 6 $S && $P tails.py y7
