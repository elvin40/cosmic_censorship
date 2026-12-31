#!/bin/zsh
# full cover of [0.4375,1]; every box writes its own json and is skipped if it is certified. arg: number of processes
cd ${0:a:h}; mkdir -p out
cat <<L | xargs -P ${1:-6} -L 1 zsh -c 'NH=$0 VECLIB_MAXIMUM_THREADS=1 nice -n 5 .venv/bin/python cert.py $1 $2 $3 4 > out/log_$1.txt 2>&1'
57 0.984375 0.015625 8.5
57 0.953125 0.015625 8.5
57 0.921875 0.015625 8.5
57 0.890625 0.015625 8.5
57 0.84375 0.03125 8
49 0.78125 0.03125 8
49 0.71875 0.03125 7.5
49 0.65625 0.03125 7.5
49 0.59375 0.03125 6.5
49 0.53125 0.03125 6.5
49 0.46875 0.03125 6.5
L
