"""Quasi-convexity of sup of mu: level curve of Phi(x,y)=sup mu0 on the first cone, and sup over the whole past triangle, for h = x*(log profile) + y*(outer pulse) (logdata.py). Quasi-convexity in 2 dimensions needs c = f_xx f_y^2 - 2 f_xy f_x f_y + f_yy f_x^2 >= 0."""
from logdata import *
def F(v,h):
    A=evo(v,h);om=np.exp(A[0][3]-A[0][2]);return np.array([np.nanmax(1-om[0]),np.nanmax(1-om)]),A[1]
for d,rho,X,mu in ((1e-8,.01,.3,.3),(1e-8,.03,.3,.3),(1e-8,.03,.35,.2),(1e-4,.03,.2,.3)):
    for q in (20,40):
        v=grid(d,q);h1,h2=data(v,d,rho);Y=.05
        while F(v,X*h1+Y*h2)[0][0]<mu: Y*=1.05
        e=(.05*X,.02*Y);f={(a,b):F(v,(X+a*e[0])*h1+(Y+b*e[1])*h2)[0] for a in(-1,0,1) for b in(-1,0,1)};fx=(f[1,0]-f[-1,0])/2;fy=(f[0,1]-f[0,-1])/2;xx=f[1,0]+f[-1,0]-2*f[0,0];yy=f[0,1]+f[0,-1]-2*f[0,0];xy=(f[1,1]-f[1,-1]-f[-1,1]+f[-1,-1])/4;c=xx*fy**2-2*xy*fx*fy+yy*fx**2
        s=fx/fy;P,M=[F(v,(X+t*e[0])*h1+(Y-t*s[0]*e[1])*h2)[0] for t in (1,-1)]
        print('d %g rho %g X %g N %d disperses %s sup mu first cone %.3f, triangle %.3f | normalized curvature: first cone %.3e, triangle %.3e | direct: midpoint minus max of ends, first cone %.2e'%(d,rho,X,len(v),dn.run(v,X*h1+Y*h2)[0]==0,*f[0,0],*(c/(abs(xx*fy**2)+abs(2*xy*fx*fy)+abs(yy*fx**2))),f[0,0][0]-max(P[0],M[0])),flush=True)
