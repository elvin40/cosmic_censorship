PY=../pairing/.venv/bin/python
sed "s/d=3e-4)/d=1e-4)/" shape.py > shape_dt.py
$PY shape_dt.py 103 220 1400 2 0 | sed 's/^/DT=1e-4: /'; $PY shape_dt.py 103 280 1800 2 0| sed 's/^/DT=1e-4: /'; rm shape_dt.py
