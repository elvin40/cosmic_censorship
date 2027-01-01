#!/bin/bash
p=../.venv/bin/python
$p instant.py 3 160 960 1.95 -1.4 .7408 3.15 0 > logs/inst_3e.log 2>&1 &
$p instant.py 3 160 960 2.006 -1.513 .765 3.217 -.02 > logs/inst_3f.log 2>&1 &
$p instant.py 3 160 480 1.95 -1.4 .7408 3.15 0 .02 > logs/inst_3g.log 2>&1 &
wait
