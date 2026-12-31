. ../refcode/env.sh
while pgrep -f census.py >/dev/null; do sleep 5; done
$PY newt.py MHWAV 200 400 > newt2.log 2>&1
