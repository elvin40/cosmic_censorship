. ./env.sh
for d in .03 .01 .1; do $PY e1ray.py $d 12 1e-3 161; done
$PY e1ray.py .01 18 1e-4 201; $PY e1ray.py .003 18 1e-4 201; $PY e1ray.py .03 18 1e-4 201; $PY e1ray.py .003 24 1e-5 241
