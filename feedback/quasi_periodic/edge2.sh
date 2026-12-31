#!/bin/bash
# after edge.sh: repeat with a larger domain every run whose stages stopped advancing (outer ray inside the past cone of the threshold solution)
export OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
while pgrep -f "xargs -P 6 -L 1 ../.venv/bin/python edge.py" >/dev/null; do sleep 10; done
../.venv/bin/python - > edge_list2.txt <<'P'
import re
L={l.split()[1]:l.split() for l in open('edge_list.txt')}; T=open('logs/edge.log').read()
for k,l in L.items():
    m=re.search(r'EDGE %s swings \[([^\]]*)\]'%re.escape(k),T); s=[float(v) for v in m.group(1).split()] if m else []
    if sum(abs(v-4.374)<.01 for v in s)<4: print(l[0],l[1]+'_w',l[2])
P
for pad in 1.35; do PAD=$pad xargs -P 6 -L 1 ../.venv/bin/python edge.py < edge_list2.txt > logs/edge2.log 2>&1; done
echo done >> logs/edge2.log
