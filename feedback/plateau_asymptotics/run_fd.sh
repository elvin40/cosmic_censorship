# independent flow, all grid functions (fdchain.py). Needs the modules of ../review_quadratic_chain. Run inside this folder.
P=../.venv/bin/python; : ${CACHE:=/tmp/pa_cache}; export CACHE OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
for n in 3 4 5C 6 6A 7b; do [ -s $CACHE/form_$n.npz ] || $P pa_forms.py $n; done
one(){ f=$1; shift; [ -s logs/$f.log ] || { "$@" > logs/$f.tmp 2>&1; mv logs/$f.tmp logs/$f.log; }; }
go(){ for c in "3 300" "4 360" "5C 400" "6A 440" "6B 440" "7b 480"; do set -- $c; for a in L2 R1; do one fd$T$1_$a $P fdchain.py $1 $2 $a & done; [ $1 = 5C ] && wait; done; wait; }
T=_ go
for c in "3 440" "5C 560" "6A 600"; do set -- $c; for a in L2 R1; do one fdfine_$1_$a $P fdchain.py $1 $2 $a; done; done
export TE=-1.3; T=late_ go
