cd "$(dirname "$0")"
for k in 2 3 4 5; do for w in "WD=.05 NG=130"; do for kx in 2.1 2.5 3; do for M in 1.4 1.5 1.6 1.7; do echo "$w|$k|$kx|$M"; done; done; done; done | xargs -P 14 -I{} sh -c 'a="{}"; IFS="|"; set -- $a; unset IFS; env $1 OMP_NUM_THREADS=1 timeout 1500 ../.venv/bin/python halfmap.py "$2" .7,.8 $4 $3 " -1,1.5,12" 2>&1 | grep -E "^sol" | sed "s/^/$1 kx $3 | /"' > narrow2.log
