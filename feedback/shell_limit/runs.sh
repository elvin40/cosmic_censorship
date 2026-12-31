source ../refcode/env.sh
for tg in mT mP mC; do for f in 0.4 0.9 0.99; do for A in "A 6" "A 16" "B 4" "B 10"; do echo "$tg $A $f 1 3"; done; done; done | xargs -P 8 -L 1 $PY search.py >> search.log 2>&1
