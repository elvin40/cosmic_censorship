#!/bin/zsh
# all eleven boxes with rigor.py; one json per box, finished boxes are skipped
cd ${0:a:h}
sed -n '/^cat/,/^L$/p' ../pathcert/cover.sh | grep '^[45]' | sort -k2 -r | xargs -P 5 -L 1 zsh -c 'NH=$0 VECLIB_MAXIMUM_THREADS=1 ../pathcert/.venv/bin/python rigor.py $1 $2 $3 4 > out/rig_$1.log 2>&1'
