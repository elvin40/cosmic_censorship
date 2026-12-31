#!/bin/sh
for g in 3 3f 3A 1f 2f 21; do ../.venv/bin/python ident.py $g 1.95 -1.4 .7408 3.15 0 > logs/idw_$g.log 2>&1 & done
../.venv/bin/python fine.py 1.95 -1.4 -.3 3.15 4 & ../.venv/bin/python fine.py 2.5 -1 -.6 2 4 &
../.venv/bin/python fine.py 1.95 -1.4 -.3 2 5 & ../.venv/bin/python fine.py 1.4 -1.1 0 .7 5 & ../.venv/bin/python fine.py 3 -2 -.8 2 5 &
wait
