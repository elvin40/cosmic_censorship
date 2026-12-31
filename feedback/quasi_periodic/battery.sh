#!/bin/bash
# starts of Section 3; four processes; finished cases are skipped because tori.py resumes. (A first version also had all lap starts with s2B; it was stopped after 30 cases to give time to the torus starts.)
export OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
P=../.venv/bin/python; D="d21B d31B d41B d51B d32B"
{ for v in ".618034 .2" ".618034 1" ".381966 1"; do for a in $D; do for c in $D; do [[ $a < $c ]] && echo "torus $a:$c $v"; done; done; echo "torus s1B:d21B $v"; done
for x in d41B:d41B:d51B d41B:s1B d41B:d41B:s1B d51B:d51B:d31B d51B:d51B:d41B d51B:d51B:d21B d51B:s1B d32B:s1B d32B:d32B:d21B d32B:d32B:s1B s1B:s1B:d21B s1B:s1B:d31B s1B:s1B:d41B s1B:s2B s1B:s1B:s2B s1B:s1B:d32B; do echo "laps $x"; done; } | IT=40 xargs -P 6 -L 1 $P tori.py 2>&1 | grep --line-buffered RESULT >> logs/battery.log
