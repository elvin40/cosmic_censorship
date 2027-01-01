#!/bin/bash
p=../.venv/bin/python
( $p instant.py 1 120 120 1.6 1.4 1.1 2.3 .2 .25 .3; $p instant.py 1 120 480 1.6 1.4 1.1 2.3 .2 .25 .3 ) > logs/inst_1b.log 2>&1 &
( $p instant.py 3 160 480 2.006 -1.513 .765 3.217 0 .02 .04 ) > logs/inst_3b.log 2>&1 &
( $p instant.py 3 160 960 2.006 -1.513 .765 3.217 0 .02 ) > logs/inst_3c.log 2>&1 &
( $p instant.py 3 260 480 2.006 -1.513 .765 3.217 0 .02 ) > logs/inst_3d.log 2>&1 &
wait
