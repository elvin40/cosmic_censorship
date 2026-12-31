"""Even (quadratic) part of the nonlinear response against bump width. Usage: quad.py tag 96 N"""
from center import *
T=T0+.375*HE; o,R2,T2,q,_=functional(T+HE)
for l in (.05,.025,.0125,.00625):
    a=2e-4*l;X=[]
    for s in (a,-a,0.):
        C,h,R,u,Tb=state(B,S,T,N,1.03); rc=R/1.03; out=march(C,h+s*bump(C.o.x*R,.3*rc,l*rc),R,u,Tb+HE+2e-3,store=1,trim=False)[1]; out=[z for z in out if -np.log(B.us-z[0])<T2+1e-3]; X.append(q@last(out,T2,o.x*R2,C.o)[:,0]*np.exp(-LAM*(T2-Tb)))
    print(N,'l %.5f odd/a %.4e even/a^2 %.4e'%(l,(X[0]-X[1])/2/a,(X[0]+X[1]-2*X[2])/2/a**2),flush=True)
