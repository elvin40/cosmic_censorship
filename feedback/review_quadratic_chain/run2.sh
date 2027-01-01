P=../.venv/bin/python
printf '%s\n' "5C 400" "6A 440" "6B 440" "6A 620" "7b 480" | xargs -P 2 -L1 sh -c '(QUOT=1 '$P' j3.py $0 $1; QUOT=0 '$P' j3.py $0 $1) > logs/j3_$0_$1.log 2>&1; '$P' passage.py $0 $1 > logs/passage_$0_$1.log 2>&1'
