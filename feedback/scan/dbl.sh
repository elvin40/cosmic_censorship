N=$1
while read v; do ../.venv/bin/python dbl.py $v $N > "dbl_${v// /_}_$N.log" 2>&1; done <<X
7 1 1
7 1 -1
4.5 0.6 1
4.5 0.6 -1
3.4 0.3 1
3.4 0.3 -1
X
