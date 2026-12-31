cd <repo>/feedback/second
for a in "sol/thr_two.npz 10 .45 .8 14" "sol/thr_two.npz 10 .8 5 40" "sol/second_K48.npz 12 .72 5 40" "sol/second_K48.npz 16 .72 5 40"; do ../.venv/bin/python count.py $a; done
echo DONE
