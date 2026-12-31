#!/bin/sh
# Reruns every certificate (skip-if-done; delete certs/ for a clean rerun). Two batches of ten; about 4 minutes each on 10 cores.
cd "$(dirname "$0")"; mkdir -p logs
P=.venv/bin/python
$P cert.py 1/10 -17/20 -17/20 -73/100 > logs/k10_m.log 2>&1 &
$P cert.py 1/10 -73/100 > logs/k10_p.log 2>&1 &
$P cert.py 1/10 -79/100 > logs/k10_m2.log 2>&1 &
$P cert.py 1/10 -789/1000 > logs/k10_p2.log 2>&1 &
$P cert.py 1/10 -1/1 exact > logs/k10_exact.log 2>&1 &
$P cert.py 1/100 -197/200 -197/200 -97/100 > logs/k100_m.log 2>&1 &
$P cert.py 1/100 -97/100 > logs/k100_p.log 2>&1 &
$P cert.py 1/100 -98/100 > logs/k100_m2.log 2>&1 &
$P cert.py 1/100 -979/1000 > logs/k100_p2.log 2>&1 &
$P cert.py 1/100 -1/1 exact > logs/k100_exact.log 2>&1 &
wait
O="L_END=-45"   # small k: deeper cone point; all other parameters are the defaults
$P cert.py 1/1000 -1997/2000 -1997/2000 -399/400 $O > logs/k1000_m.log 2>&1 &
$P cert.py 1/1000 -399/400 $O > logs/k1000_p.log 2>&1 &
$P cert.py 1/1000 -9981/10000 $O > logs/k1000_m2.log 2>&1 &
$P cert.py 1/1000 -9979/10000 $O > logs/k1000_p2.log 2>&1 &
$P cert.py 1/1000 -1/1 exact $O > logs/k1000_exact.log 2>&1 &
$P cert.py 1/10000 -19997/20000 -19997/20000 -3999/4000 $O > logs/k10000_m.log 2>&1 &
$P cert.py 1/10000 -3999/4000 $O > logs/k10000_p.log 2>&1 &
$P cert.py 1/10000 -99981/100000 $O > logs/k10000_m2.log 2>&1 &
$P cert.py 1/10000 -99979/100000 $O > logs/k10000_p2.log 2>&1 &
$P cert.py 1/10000 -1/1 exact $O > logs/k10000_exact.log 2>&1 &
wait; tail -qn 1 logs/*.log | cut -c1-200
