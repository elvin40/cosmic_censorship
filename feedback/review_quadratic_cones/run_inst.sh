#!/bin/bash
p=../.venv/bin/python
( $p instant.py 1 140 120 1.6 1.4 1.1 2.3 0 .2 .3 .5; $p instant.py 1 200 240 1.6 1.4 1.1 2.3 .2 ) > logs/inst_1.log 2>&1 &
( $p instant.py 2 160 160 1.97 -1.15 .71 1.84 0 .1 .2; $p instant.py 2 220 320 1.97 -1.15 .71 1.84 0 .1;$p instant.py 1 140 120 1.97 -1.15 .71 1.84 0 ) > logs/inst_2.log 2>&1 &
( $p instant.py 3 200 240 2.006 -1.513 .765 3.217 0 .03 .1; $p instant.py 3 260 480 2.006 -1.513 .765 3.217 0 .03 ) > logs/inst_3.log 2>&1 &
wait
