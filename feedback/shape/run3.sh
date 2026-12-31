PY=../pairing/.venv/bin/python
UF=1.01 $PY shape.py 101 200 800 2 0 | sed 's/^/CONTROL shift field times 1.01: /'
$PY shape.py 101 200 800 2 0
$PY shape.py 101 200 800 3 0
for l in 2 3 4; do for i in 0 1; do $PY shape.py 102 200 800 $l $i; $PY shape.py 102 260 1000 $l $i; done; done
for l in 2 3; do $PY shape.py 103 220 1400 $l 0; $PY shape.py 103 280 1800 $l 0; done
