# final tables of the piecewise cone; sh run_two.sh
P=../.venv/bin/python
{ echo "Rule: exit weight (2,-2,1), entry weight (2,-2,1)*(1/(1+X^2)+1/100) [printed as entry -90], both times (1-x); tau_e=-1, tau_x=0.75"
for g in .25 .4; do echo "gamma_x $g, 50 data"; G0=$g $P two.py -1 .75 "-2:-90" 50 2 3 4 5 6 7; done
echo "gamma_x 0.4, second grids, 70 data"; G0=.4 $P two.py -1 .75 "-2:-90" 70 3f 4f 5A 5f 6C
echo "drift, held out, gamma_x 0.4, 40 and 50 data"; for m in 40 50; do G0=.4 $P two.py -1 .75 "-2:-90" $m 21 31 41 51 61 32; done
echo "gamma_x 0.4, pure power at entry (a1=-4)"; G0=.4 $P two.py -1 .75 "-2:-4" 50 3 4 5 6 7
echo "other times, gamma_x 0.4"; G0=.4 $P two.py -1.5 .75 "-2:-90" 50 3 5 7; G0=.4 $P two.py -1 .5 "-2:-90" 50 3 5 7; G0=.4 $P two.py -1 1. "-2:-90" 50 3 5 7; G0=.4 $P two.py -.75 .75 "-2:-90" 50 3 5 7; } > logs/two.log 2>/dev/null
{ for g in .25 .4; do echo "gamma_x $g: k13 at -1,0.75; others (half period 1.72) at -0.5,0.5"; G0=$g $P two.py -1 .75 "-2:-90" 30 k13; G0=$g $P two.py -.5 .5 "-2:-90" 20 1f amp0.5 amp0.8 loop3 loopb; done; } > logs/controls.log 2>/dev/null
