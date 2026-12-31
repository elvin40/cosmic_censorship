while read a; do echo "== $a"; ../.venv/bin/python newton2.py $a | grep -Ev "^[0-9]+ [0-9.e+-]+ P" ; done <<X
3000 80 90 11.5
3000 80 110
3000 100 90
1500 80 100 11.0
3000 90 130
3000 110 120
X
echo DONE
