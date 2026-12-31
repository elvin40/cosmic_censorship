#!/bin/bash
# drift solutions, two grids each (first pass p on a uniform time mesh, then A and B with adapted meshes)
P=../.venv/bin/python
for v in "(2,1) d21 .05" "(3,1) d31 .05" "(4,1) d41 .05" "(5,1) d51 .05" "(6,1) d61 .05" "(3,2) d32 .03"; do set -- $v
$P drift.py "$1" $2p 10 12 $3 50 6; $P drift.py $2p $2A 12 12 $3 50 6; $P drift.py $2A $2B 13 14 $3 70 6; done
