# CACHE = directory outside the repository for the propagators. Run inside this folder; finished logs are skipped. Each job < 1.5 GB.
export CACHE=${CACHE:-/tmp/rpa_cache} OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; P=../.venv/bin/python
{ for c in "3 300" "4 360" "5C 400" "6A 440" "6B 440" "7b 480" "3 440" "5C 560" "6A 620"; do set -- $c; echo "main_$1_$2 X=1 main.py $1 $2"; done
for n in 6A 5C 4 3 7b; do echo "choices_$n X=1 choices.py $n"; done
for w in .1 .3 .6; do echo "warp_${w}_5C WARP=$w controls.py 5C"; done; for a in .8 .9 .97 1.03 1.1 1.25; do echo "amp_${a}_5C AMP=$a controls.py 5C"; done; echo "ker_.5_5C KER=.5,1 controls.py 5C"; echo "warp_.3_6A WARP=.3 controls.py 6A"; echo "warp_.3_3 WARP=.3 controls.py 3"
for n in 5C 6A 3; do echo "wrong_$n X=1 controls.py $n wrong"; echo "random_$n X=1 controls.py $n random"; done
echo "convert_a X=1 convert.py 3 4 5C"; echo "convert_b X=1 convert.py 6A 7b"; echo "convert_c X=1 convert.py 5C:560 6A:620"; } | xargs -P 6 -L1 sh -c 'f=logs/$0.log; [ -s $f ] && exit; e=$1; shift; env $e '$P' "$@" > $f 2>&1'
# afterwards, single runs (each log has the name of the script)
# for s in myforms clock scatL discrete gend airyno fast cross muscan overlap; do $P $s.py > logs/$s.log; done; bash j3amp.sh
# $P errors.py 3 4 5C 6A 6B 7b > logs/errors.log; $P theorem2.py 3 4 5C 6A 7b > logs/theorem2.log; $P table.py > logs/choices_table.log
# element code: $P spline.py 5C 5C 400 ; $P spline.py 6A 6A 440 ; $P spline.py 6D 6A 440 ; $P diag6D.py 6A ; $P diag6D.py 6D ; $P nearC.py 5C
