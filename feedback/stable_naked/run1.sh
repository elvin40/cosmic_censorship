P=../.venv/bin/python
for a in 0.3 0.45; do $P cont.py $a 0 65 > c0_$a.log 2>&1; done
$P cont.py 0.03 1 65 > c1_0.03.log 2>&1
for b in 0.3 0.6 0.9 0.97; do $P beta.py $b > beta_$b.log 2>&1; done
