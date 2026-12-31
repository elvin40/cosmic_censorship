. ./env.sh
for seed in 0 1 2; do for tg in J q; do for kind in center ray unif; do for F in 1 2; do
 $PY adv.py $kind $F $tg $seed 3000
done; done; done; done
