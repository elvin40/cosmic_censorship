"""Tubes q=const in a slice slightly spacelike next to r=u_- : elliptic tubes (trapped both ways) and an oscillating tube (outgoing expansion positive somewhere). General functional of crossing.py with sig=0."""
import os; os.environ.setdefault('HN','512')
from crossing import *; from midell import Qell, Aex; from hom import setup
fine=np.arange(512)*np.pi/512
for e,k in [(2,.8),(1,.5),(.6,.2),(3,.05)]:
    c,Am,_=setup(e,k,-1); c,Ap,_=setup(e,k,1); A=Am+1e-5*(Ap-Am); C=Am+J@np.diag([e+c,e-c]); Q=Qell(C); ee=np.stack([np.cos(ph),np.sin(ph)]) if 0 else np.stack([cs,sn])
    U=series(f2y((ee*(A@ee)).sum(0)),fine); q=(ee*(Q@ee)).sum(0)**2; o=[]
    for amp in (0,.02,.1): 
        H=series(f2y(q*np.exp(amp*np.cos(16*ph))),fine); E,Qn,De,X,L=ErQhom(e,c,U,H,0.,fine); o.append((amp,'X>0',bool(X.min()>0),'min Er',E.min().round(3),'min Q (normalised)',Qn.min().round(3)))
    print(e,k,'tr C_- =',round(np.trace(C),3),o)
