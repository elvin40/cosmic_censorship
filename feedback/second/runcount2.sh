cd <repo>/feedback/second
for a in "sol/thr_two.npz 10 .1 .45 14" "sol/second_K48.npz 12 .08 .72 24" "sol/second_K48.npz 16 .08 .72 24"; do ../.venv/bin/python count2.py $a; done
echo DONE
