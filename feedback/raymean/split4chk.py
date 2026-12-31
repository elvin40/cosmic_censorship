"""Convergence of the discrete quartic forms to the exact values of split_exact.py for h=v: K4=13/4320, Ra4=1/3456, X4=1/640, Rb4=1/864, Mc=1/1152."""
from split4 import *
for n in (10,20,40):
    e=np.geomspace(1,60,n+1);I,k,X,R,Q,S,Mc=all4(e);g=1/(2*e[:-1]*e[1:]);print(n,[round(val(m,g)*c,4) for m,c in ((I,4320/13),(Q,3456),(X,640),(R,864),(Mc,1152),(S,1440))],flush=True)
