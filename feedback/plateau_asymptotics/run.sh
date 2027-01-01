# all tables. Run inside this folder. CACHE = directory outside the repository for propagators (about 1 GB). Finished logs are skipped.
P=../.venv/bin/python; export FL=1e-3 SG=.15 AMX=8 OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; : ${CACHE:=/tmp/pa_cache}; export CACHE; mkdir -p $CACHE
one(){ f=$1; shift; [ -s logs/$f.log ] || { "$@" > logs/$f.tmp 2>&1; mv logs/$f.tmp logs/$f.log; }; }
one scatter $P scatter.py
for n in 3 4 5C; do one cmp_$n $P compare.py $n & done; wait; for n in 6 6A 7b; do one cmp_$n $P compare.py $n & done; wait
for n in 3 4 5C 6 6A 7b; do AXW=L:F,R:F,L:E ST=2,4,8,16 one chain_$n $P chain.py -2 50 $n & [ $n = 5C ] && wait; done; wait
for n in 5D 6D 7; do AXW=L:F,R:F ST=2,16 one chain_$n $P chain.py -2 70 $n & done; wait
for n in 3 5C 6 7b; do LF=L1 AXW=L1:F,R:F ST=2 one chainL1_$n $P chain.py -2 50 $n & done; wait
for n in 3 5C 6 7b; do OL=2 AXW=L:F,R:F ST=2 one chainOL2_$n $P chain.py -2 50 $n & done; wait
for n in 3 5C 6 7b; do MEM=0 AXW=L:F,R:F ST=2 one chainM0_$n $P chain.py -2 50 $n & done; wait
for n in 3 4 5C 6 7b; do MEM=0 one cmpM0_$n $P compare.py $n & done; wait
for a in 0.02 0.3; do mkdir -p $CACHE/p$a; CACHE=$CACHE/p$a PERT=$a,1,3 AXW=L:F,R:F ST=2 one chainpert_$a $P chain.py -2 50 5C & done; wait
for n in 3 4 5C 6 6A 7b; do one rates_$n $P rates.py $n & [ $n = 5C ] && wait; done; wait
one ratefix $P ratefix.py 3 4 5C 6 6A 7b
one asym $P asym.py
