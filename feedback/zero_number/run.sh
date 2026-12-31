# all cases, 4 at a time; finished cases are skipped
for l in O C; do for n in s1A s1B s2A s2B s3A s3B d21A d21B d31A d31B d41A d41B d51A d51B d61A d61B d32A d32B k13 half half_f loop3 loop3_f loopb loopb_f s4A s4C s5A s5B; do echo $n $l; done; done | xargs -P 4 -L 1 sh -c '[ -f res/$0_$1.npz ] || ../.venv/bin/python count.py $0 $1 > logs/$0_$1.log 2>&1'
