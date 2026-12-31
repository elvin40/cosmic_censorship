"""Candidate measures on later cones, tested by moments m_k=k!c_{k+1}. A 'path' = (cone u, point t on cone u, level l in (L_u(t),L_u(v))), weight du dt dl/(v-u)^2.
 naive : exponent l (first-cone law on each flat restarted cone).
 path  : exponent l+Xi+beta, Xi=2 mean_{[u,v]}c1(u,.)-c1(u,u)-c1(u,t)-c1(u,v) (geometry of all earlier cones: c1(u,x)=int_0^u q(u',x)du', one factor per earlier cone),
         beta=(L1(v)-L1(t))/(L0(v)-L0(t)) (change of the crossing profile by earlier cones). m0 and m1 are then exact by construction; m2 is a test."""
from exactser import *;import numpy as np
def hier(h0):
    """first orders K1,h1 as polynomials (order sigma)"""
    rho=ONE;ph=M(h0);th=h0-ph;q=divx(M(th*th));K1=inty(q);h1=inty(q*th);return K1,h1
P=lambda p:(lambda D:(np.array([[int(a),int(b)] for a,b in D]),np.array([int(c.p)/int(c.q) for c in D.values()])))(p.to_dict())
def E(p,y,x): e,c=p;return (c[:,None]*y**e[:,0][:,None]*x[None]**e[:,1][:,None]).sum(0)
def test(h0,yy,vv,nu=80,nt=1200):
    K1,h1=hier(h0);pK,ph1,ph0=P(K1),P(h1),P(h0);gx,gw=np.polynomial.legendre.leggauss(nu);us=yy/2*(gx+1);wu=yy/2*gw;o=np.zeros(9);neg=0.;tot=0.
    for u,w in zip(us,wu):
        X=vv-u;x=np.linspace(0,X,nt+1);dx=x[1];cum=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2)*dx];xs=np.where(x>0,x,1.);z=lambda f:np.r_[0,f[1:]/x[1:]]
        h,h_1,k=E(ph0,u,x),E(ph1,u,x),E(pK,u,x);f0=z(cum(h));f0[0]=h[0];th=h-f0;r1=-cum(k);f1=z(cum(h_1-h*k)-f0*r1);f1[0]=h_1[0];t1=h_1-f1
        g=z(th*th);L0=cum(g);L1=cum(z(2*th*t1)-g*k-z(g*r1));Xi=-2*r1[-1]/X-k[0]-k-k[-1];d=L0[-1]-L0;l1=L1[-1]-L1;beta=np.where(d>1e-9*L0[-1],l1/np.where(d>0,d,1),0.);s=Xi+beta
        I=lambda f:np.trapezoid(f,x)/X**2*w;a,b=L0,L0[-1]
        o+=[I(d),I((b*b-a*a)/2),I((b**3-a**3)/3),I(d*Xi),I(l1),I(((b+s)**3-(a+s)**3)/3),0,0,0]
        neg+=I(np.clip(-(a+s),0,d));tot+=I(d)
    return o,neg/tot
if __name__=='__main__':
    v=Y+X;f=lambda q:int(q.p)/int(q.q)
    for nm,h in {'v':v,'v^3':v**3,'v^8':v**8,'1-(1-v)^3':1-(1-v)**3,'v-3v^2':v-3*v**2,'(1-3v+2v^3)':1-3*v+2*v**3}.items():
        c=coeffs(h,3)
        for y,w in ((fmpq(1,20),1),(fmpq(1,2),1),(1,1)):
            m0,m1,m2=(f(q)*k for q,k in zip(ev(c,y,w),(1,1,2)));o,n=test(h,float(f(fmpq(y))),1. )
            print('%-12s y=%.2f m0 %.6f | m1/exact: naive %.3f geometry %+.3f profile %+.3f sum %.4f | m2/exact: naive %.3f path %.3f | mass with exponent<0: %.3f | exact m0m2/m1^2 %.3f path %.3f'%(nm,f(fmpq(y)),o[0]/m0,o[1]/m1,o[3]/m1,o[4]/m1,(o[1]+o[3]+o[4])/m1,o[2]/m2,o[5]/m2,n,m0*m2/m1**2,o[0]*o[5]/m1**2),flush=True)
