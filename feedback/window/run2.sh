#!/bin/sh
# after the coarse fold search: corners with two codes, then K beside corners
P=.venv/bin/python
while [ $(ls out | grep -c '_400.json$') -lt 82 ]; do sleep 20; done
$P -u check.py 5 > check.log 2>&1
$P -u kcorner.py 5 > kcorner.log 2>&1
