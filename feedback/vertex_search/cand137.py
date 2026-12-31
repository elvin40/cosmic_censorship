"""Follow-up of the prescribed-rate run KN/137 (kappa=(1.457,1.819), nonflat, residual 1.8e-2 at n=8): keep the rates fixed, raise n; then release the rates."""
from ident import *
sd=137; r=np.random.default_rng(10**6+sd); a=r.uniform(.35,1.9); k=(a,r.uniform(.35,1.9)); S={n:Solver(n,True) for n in (6,8,10,12,14)}
c,_=seedB(S[6],np.random.default_rng(sd),True); c,h=S[6].newton(c,it=60,stall=12,extra=KPin(S[6],k)); prev=6; P={}
for n in (8,10,12,14):
    c=lift(S[prev],S[n],c); prev=n; c,h=S[n].newton(c,it=60 if n>8 else 40,stall=15 if n>8 else 10,extra=KPin(S[n],k)); s=summary(S[n],c); q=axis_kappa(S[n],c); P[n]=c
    print('fixed rates n',n,'residual %.2e |Ric| %.2e fine %.2e'%(h[-1],S[n].merit(c),S[n].fine(c)),'kappa',np.round([float(q[0][0]),float(q[1][0])],4),{a:round(float(v),4) for a,v in s.items()},flush=True)
c=P[8]; prev=8
for n in (8,10,12):
    c=lift(S[prev],S[n],c); prev=n; c,h=S[n].newton(c,it=100,stall=20); print('released n',n,'residual %.2e fine %.2e'%(h[-1],S[n].fine(c)),{a:v for a,v in identify(S[n],c).items()},flush=True)
