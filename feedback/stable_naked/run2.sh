P=../.venv/bin/python
for b in 0.3 0.6 0.9 0.97; do $P beta.py $b > beta_$b.log 2>&1; done
