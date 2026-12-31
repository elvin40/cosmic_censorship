#!/bin/zsh
# usage: batch.sh "k0 c mu" ... ; runs rat.py in parallel, one log each
for a in "$@"; do z=(${=a}); .venv/bin/python -W ignore rat.py $z > "rat_${z[1]}_${z[2]}_${z[3]}.log" 2>&1 & done; wait; echo done
