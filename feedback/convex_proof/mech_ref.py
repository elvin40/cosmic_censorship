"""Refinement of the failing step of the comparison argument: weakly nonlinear and strong pulse at T=30, q = 14, 28 cells per tent."""
from mech import *
f=lambda w:np.sin(np.pi*w)**2*np.cos(7*w)
for x in (.1,.5):
    for q in (14,28,56): print('q',q,go(30,f,x,0,8,q),flush=True)
