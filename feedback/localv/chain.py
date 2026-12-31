"""First cone, weaker inequality (V1): S w''+w S''-S'w' >= 0. With Y=e^L-1, B(Y1,Y2)=Y1Y2''+Y2Y1''-Y1'Y2'. Sufficient: for states s<=t<=v
 C3 = (B(v,t)+B(v,s))/2 - B(s,t) >= 0; two-state cases C2a=B(v,t)-B(t,t), C2b=B(v,v)-B(v,t). Normalized by B(v,v). States: L=|x|^2, L'=2<x,y>, L''=2|y|^2, x,y in R^3 with increments in orthogonal blocks."""
import numpy as np;from scipy.optimize import minimize
def st(z,k):   # k blocks of (x: radius, y: 2 components along/perp x)
    o=[];L=b=c=0.
    for i in range(k): x,y1,y2=z[3*i:3*i+3];L+=x*x;b+=2*x*y1;c+=2*(y1*y1+y2*y2);o.append((L,b,c))
    return o
def B(p,q):   # divided by e^{L_p+L_q}
    (L,b,c),(M,d,e)=p,q;return (e+d*d)*(-np.expm1(-L))+(c+b*b)*(-np.expm1(-M))-b*d
def C(z,mode):
    s=st(z,3);N=B(s[2],s[2])+1e-300;E=lambda p,q:np.exp(p[0]+q[0]-2*s[2][0]);v=s[2];t=s[1];u=s[0]
    if mode==0: return (.5*(E(v,t)*B(v,t)+E(v,u)*B(v,u))-E(u,t)*B(u,t))/N
    if mode==1: return (E(v,t)*B(v,t)-E(t,t)*B(t,t))/N
    return (N-E(v,t)*B(v,t))/N
g=np.random.default_rng(0)
for mode in (0,1,2):
    best=(9,)
    for sc in (.3,1,3,8):
        for k in range(60):
            r=minimize(C,g.normal(size=9)*np.tile([sc,1,1],3)*np.exp(g.normal(size=9)*.7),args=(mode,),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-9,fatol=1e-14))
            if r.fun<best[0]: best=(r.fun,sc,[np.round(q,4) for q in st(r.x,3)])
    print(mode,best,flush=True)
