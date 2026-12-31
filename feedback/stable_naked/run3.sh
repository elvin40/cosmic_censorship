. ../refcode/env.sh
while pgrep -f wide.py >/dev/null; do sleep 5; done
$PY newt.py MHWAV 0 400 > newt.log 2>&1
