# J3 on solutions (two grids) and on changed backgrounds that do not solve the field equation
P=../.venv/bin/python
sol(){ printf '%s\n' "3 440" "4 360" "5 400" "5 560" "6 440" "6 620" "7 480" "7A 480" "32 360" "51 300" | xargs -P 3 -L1 sh -c '(QUOT=1 '$P' j3.py $0 $1; QUOT=0 '$P' j3.py $0 $1) > logs/j3_$0_$1.log 2>&1'; }
mod(){ for n in "3 300" "5 400"; do for m in "AMP=.8" "AMP=.9" "AMP=1.1" "AMP=1.25" "KER=.5,1" "KER=.5,2" "KER=1,3" "KER=1,4" "KER=2,5" "WARP=.3" "WARP=.6"; do echo "$m $n"; done; done | xargs -P 3 -L1 sh -c 'f=logs/mod_$1_$0.log; (env $0 QUOT=1 '$P' j3.py $1 $2; env $0 QUOT=0 '$P' j3.py $1 $2; env $0 '$P' modpass.py $1 $2) > $f 2>&1'; }
$1
