#!/bin/bash
# usage: runall.sh script.py log cases...   runs the script on each case "NAME M NE K EPS"
s=$1; l=$2; shift 2; : > $l
for a in "$@"; do ../.venv/bin/python $s $a >> $l 2>&1; done
