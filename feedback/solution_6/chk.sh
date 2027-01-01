#!/bin/bash
# second meshes with a resolved neighborhood of C for solutions 5, 4, 3
export TH=6 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; P=../.venv/bin/python; O=.05,.065,.085,.112,.15,.205,.29,.42,.62,1; Q=.057,.075,.1,.137,.19,.285,.425,.65,1
r() { ../.venv/bin/python -c "import numpy as np,sys,os; f='st/$2.npz'; sys.exit(0 if os.path.exists(f) and bool(np.load(f)['ok']) else 1)" || $P newton6.py "$@" >> logs/$2.log 2>&1; }
r s5C s5D 13 20 .0012 110 8 12 $O
r s4C s4D 9 22 .004 80 9 12 $Q
r s4D s4E 10 20 .003 95 8 12 $O
r s3B s3D 7 20 .01 70 8 12 $Q
