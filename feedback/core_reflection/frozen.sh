cd "$(dirname "$0")"
D="D2_34_113 200 12 10 .03;s51_81 300 12 10 .04;s61_97 300 12 10 .04"
{ for w in "WD=.05 NG=130" "WD=.035 NG=180" "WD=.05 NG=130 XC=.15" "WD=.05 NG=130 YC=.03"; do printf '%s\n' "2;3;4;5;2b;3b;4b;$D" | tr ';' '\n' | while read k; do echo "$w|$k"; done; done; echo "WD=.05 NG=130|1"; } | xargs -P 14 -I{} sh -c 'a="{}"; IFS="|"; set -- $a; unset IFS; env $1 OMP_NUM_THREADS=1 timeout 1500 ../.venv/bin/python halfmap.py "$2" .6,.65,.7 1.35 2.1 " -1,1.5,12" 2>&1 | grep -E "true|Error" | sed "s/^/$1 | /"' > frozen.log
