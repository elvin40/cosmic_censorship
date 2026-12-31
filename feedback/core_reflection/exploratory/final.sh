cd "$(dirname "$0")"
L=" -1,1.5,12"
{ for k in "2" "3" "4" "5" "2b" "3b" "4b" "1" "D2_34_113 200 12 10 .03" "s51_81 300 12 10 .04" "s61_97 300 12 10 .04"; do echo "XC=.3|$k"; done; for k in 2 3 4 5; do echo "XC=.3 WD=.07 NG=90|$k"; echo "XC=.15|$k"; done; } | xargs -P 12 -I{} sh -c 'a="{}"; e="${a%%|*}"; k="${a#*|}"; env $e OMP_NUM_THREADS=1 timeout 1500 ../.venv/bin/python halfmap.py "$k" .6,.7,.8,.9 1.9 1.7 "'"$L"'" 2>&1 | grep -E "^sol|Error" | sed "s/^/$e | /"' > final.log
