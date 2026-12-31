. ../refcode/env.sh
for w in 31 21 32 2111 2211 3121 2221 3111 3221; do $PY words.py $w 0 6; done > words.log 2>&1
