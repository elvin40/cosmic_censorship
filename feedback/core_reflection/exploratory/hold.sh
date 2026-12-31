cd "$(dirname "$0")"
printf '%s\n' "2b" "3b" "4b" "1" "D2_34_113 200 12 10 .03" "s51_81 300 12 10 .04" "s61_97 300 12 10 .04" | xargs -P 7 -I{} sh -c 'OMP_NUM_THREADS=2 timeout 1500 ../.venv/bin/python halfmap.py "{}" .7,.8,.9 1.9 1.7 " -.7,.3,12" 2>&1 | grep -E "^sol|Error"' > hold.log
