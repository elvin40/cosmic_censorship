"""Task 3: conversion of the exit cone (axis h_x, weight X^2(1+X^2)^-2(1-x), constant 0.4 at tau=.75-H) into the formula cone at intrinsic time S0. Also the true adjoint as axis, and cos^2 between h_x and the axes."""
from chainlib import *; from lib import W
for a in sys.argv[1:]:
    nm,N=(a.split(':')+[None])[:2]; N=int(N or NG[nm]); s=Sol(nm,N).prep(); S=segs(s.b,nm,N); f0=s.b.bg((s.b.tf+.75)/s.H-1); F0=Fr(s.b,f0,W(f0,2)); u0=F0.ax(f0['hx']); o=[]
    R,L,_=true(s,S); uL=fn(F0,L[0]); uR=F0.ax(R[0]); co='cos2 at the exit: (h_x,leading direct) %.3f (h_x,leading adjoint) %.3f'%((u0@uR)**2,(u0@uL)**2)
    for lab,S0 in (('0.4',.4),('0.8',.8),('1.6',1.6),('2.4',2.4),('0.1H',.1*s.H),('0.2H',.2*s.H),('0.3H',.3*s.H)):
        prepare(s,S0=S0,te=-2.); k=s.ks[0]; M=red(product(S,range(k)),F0,s.fr[k]); o.append('S0=%s: L0 %.3f R0 %.3f true adjoint %.3f'%((lab,)+tuple(maxexit(M,u0,U,.4,F0) for U in (s.aL[k],s.aR[k],fn(s.fr[k],L[k])))))
    print(nm,N,'H %.2f'%s.H,co,'| '+' | '.join(o),flush=True)
