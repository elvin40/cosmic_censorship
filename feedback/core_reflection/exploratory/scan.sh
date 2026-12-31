cd "$(dirname "$0")"
for K in 2 3 4 5; do for L in "-.7,.3,4" "-.7,.3,12" "-.7,1.5,6" "-.7,1.5,20"; do for M in 1.9 2.0,2.2; do echo "$K $L $M"; done; done; done | xargs -P 10 -L1 sh -c 'OMP_NUM_THREADS=1 timeout 1500 ../.venv/bin/python halfmap.py $0 .7,.8,.9,1.0 $2 1.7 " $1" 2>&1 | grep "^sol" | sed "s/^/lam $1 /" >> scan_$0.log'
