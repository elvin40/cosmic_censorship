. ./env.sh
for seed in 0 1 2 3; do for k in unif center ray; do $PY adv2.py $k $seed 1500; done; done
