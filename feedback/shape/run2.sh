PY=../pairing/.venv/bin/python
for k in axial:2 axial:3 axial:4 axial:5 axial:6 axial:7 axial:8 test:1 test:2 test:3 test:4 test:5 test:6 test:7 test:8 test:9 polar:1 polar:2 polar:3 polar:4 polar:5 polar:6 polar:7 polar:8; do $PY rates.py 102:200:800,102:260:1000 $k 2,3 .006 -v; done > sol2.log 2>&1
