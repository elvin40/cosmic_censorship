"""Claim (2): first number a of (1.7) and the number realized by the exact frozen operator, at the coefficients of the solutions."""
from chainlib import *
for nm in ('3','4','5C','6A','7b'):
    s=Sol(nm).prep(); o=[]
    for q in (.2,.35,.5,.65,.8):
        x=np.interp(q*s.S[-1],s.S,s.t); g,c=np.interp(x,s.t,s.g),np.interp(x,s.t,-s.gp); k=np.cbrt(-2*c*dze(g)/l2(g)); d=scat(g); a=robin(k*d); e=FZ.modes(g,-c)[0]; D=l2(g)/2*k*k; o.append('g %.2f k|d| %.1f a %.2f operator %.2f (error of (1.7) %.3f)'%(g,k*abs(d),a,(le(g)-e)/D,le(g)-a*D-e))
    print(nm,' | '.join(o),flush=True)
