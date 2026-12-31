#!/bin/bash
# backgrounds 2 to 5: start out ne k eps N q. Every step is saved; a second call resumes. The start of each state is the state before it.
P=../.venv/bin/python
$P ddsolve.py s2r s2A 12 12 .03 60 6;  $P ddsolve.py s2A s2B 14 14 .02 80 6
$P ddsolve.py s3a s3A 14 12 .010 60 6; $P ddsolve.py s3A s3B 16 14 .007 80 6
$P ddsolve.py s4r s4A 15 12 .004 60 6; $P ddsolve.py s4A s4B 17 14 .0025 85 6; $P ddsolve.py s4B s4C 15 18 .004 70 7
$P ddsolve.py s5t s5p 20 12 .012 120 6 9; $P ddsolve.py s5p s5r 18 14 .007 110 6; $P ddsolve.py s5r s5s 17 14 .003 90 6; $P ddsolve.py s5s s5A 17 18 .0014 75 7; $P ddsolve.py s5A s5B 19 18 .001 95 6
