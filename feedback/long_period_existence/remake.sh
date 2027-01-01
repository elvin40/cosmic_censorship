#!/bin/bash
# state of solution 4 and 3 on a mesh with short elements near the past cone (start states are linked, not copied), then the inverse
export TH=4 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; Q=.057,.075,.1,.137,.19,.285,.425,.65,1; P=../.venv/bin/python
ln -sf ../../cone_long_period/st/s4C.npz st/s4C.npz; ln -sf ../../cone_long_period/st/s3B.npz st/s3B.npz
$P newton6.py s4C s4D 9 22 .004 80 9 12 $Q > logs/s4D.log 2>&1; $P newton6.py s3B s3D 7 20 .01 70 8 12 $Q > logs/s3D.log 2>&1
$P svdinv.py 2=../cone_long_period/st/s2B 3D=st/s3D 4D=st/s4D 5=../solution_6/st/s5C > logs/svd.log 2>&1
TH=2 $P svdinv.py 6A=../solution_6/st/s6A >> logs/svd.log 2>&1
