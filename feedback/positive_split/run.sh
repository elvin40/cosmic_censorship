for g in "k13 half loop3 loopb s1A s1B s2A s2B" "s3A s3B s4A s4C" "s5B d32B d32A" "d21B d31B d41B d51B d61B d61A"; do (for n in $g; do ../.venv/bin/python -W ignore budget.py $n > logs/b_$n.log 2>&1; done) & done; wait
../.venv/bin/python -W ignore budget.py t6c > logs/b_t6c.log; ../.venv/bin/python -W ignore budget.py y7 > logs/b_y7.log
REP=8 ../.venv/bin/python -W ignore rates1.py s1B > logs/rates.log; REP=4 ../.venv/bin/python -W ignore rates1.py s2B s3B s4C s5B d51B d61B >> logs/rates.log
../.venv/bin/python check.py s1B s2B s3B s5B d32B d61B > logs/check.log
../.venv/bin/python -W ignore label.py k13 s1B s2B s3B s4C s5B d32B d51B d61B > logs/label.log
../.venv/bin/python -W ignore frame.py k13 s1B s2B s3B s4C s5B d32B d51B > logs/frame.log
