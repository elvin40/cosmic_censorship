import numpy as np
from kernel import *
from resonant import C
def hel(p1,p2,phi,D=1.):
    c=lambda a,b:C(p1,p2,phi,D,a*np.pi/4,b*np.pi/4).sum()
    pp,pc,cp,cc=c(0,0),c(0,1),c(1,0),c(1,1)
    # A^{s}=A+ + i s Ax ; second wave conjugated helicity
    return {(s,t):pp+1j*t*pc+1j*s*cp-s*t*cc for s in(1,-1) for t in(1,-1)}
for k,f in [(4,.7),(4,2.),(2,1.1),(30,.4),(.25,.7)]:
    z=k**-.5*np.exp(1j*f); h=hel(1,k,f)
    print(k,f,"z=",np.round(z,4),{a:np.round(v,6) for a,v in h.items()})
    for a in h:
        for nm,g in {"1/(1-z)":1/(1-z),"1/(1-zb)":1/(1-z.conjugate()),"z/(1-zb)":z/(1-z.conjugate())}.items():
            print("   ",a,nm,np.round(h[a]/g,5),end=";")
    print()
