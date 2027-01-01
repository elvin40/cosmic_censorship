#!/bin/bash
p=../.venv/bin/python
$p instant2.py 3 140 240 2.006 -1.513 .765 3.217 -.16 .06 > logs/inst2_3a.log 2>&1 &
$p instant2.py 3 140 480 2.006 -1.513 .765 3.217 -.08 .04 > logs/inst2_3b.log 2>&1 &
$p instant2.py 2 140 200 1.97 -1.15 .71 1.84 0 .2 > logs/inst2_2.log 2>&1 &
$p instant2.py 1 110 120 1.6 1.4 1.1 2.3 0 .4 > logs/inst2_1.log 2>&1 &
wait
