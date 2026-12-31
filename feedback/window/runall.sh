#!/bin/sh
# fold search, coarse then fine; all steps skip finished curves
P=.venv/bin/python
for n in 400 800; do for s in two second osc three; do $P -u fold.py $s $n 7 >> fold_$n.log 2>&1; done; done
