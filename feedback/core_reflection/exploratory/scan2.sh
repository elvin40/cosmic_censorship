cd "$(dirname "$0")"
L="-.7,1,12 -.7,1.5,12 -.7,1.5,20 -1,1.5,12 -1,2,20"
for K in 2 3 4 5; do for l in $L; do echo "$K $l"; done; done | xargs -P 12 -L1 sh -c 'OMP_NUM_THREADS=1 timeout 1500 ../.venv/bin/python halfmap.py $0 .7,.8 1.9 1.7 " $1" 2>&1 | grep "^sol" | sed "s/^/lam $1 /" | cut -c1-200' > scan2_half.log
echo "2 3 4 5" | tr ' ' '\n' | xargs -P 4 -I{} sh -c "OMP_NUM_THREADS=2 ../.venv/bin/python coop2.py {} \" $L\" > scan2_coop_{}.log"
