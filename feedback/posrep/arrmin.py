"""Infimum of R3=c1c3/c2^2 at arrival over polynomials of degree d (Chebyshev basis), exact arithmetic for each evaluation; Nelder-Mead/ES in the coefficients."""
from exactser import *;import numpy as np,time,sys
u=2*(Y+X)-1
def basis(d):
    P=[ONE,u]
    for _ in range(d-1): P.append(2*u*P[-1]-P[-2])
    return P[1:d+1]
f=lambda q:float(q)if False else (int(q.p)/int(q.q))
def val(B,x,n=3):
    h=sum((fmpq(int(round(a*2**20)),2**20)*p for a,p in zip(x,B)),Z);c=ev(coeffs(h,n),1,1);return f(c[0]*c[2]/c[1]**2),f(c[1]/c[0]**2),f(c[2]/c[0]**3)
if __name__=='__main__':
    sd=int(sys.argv[1]);g=np.random.default_rng(sd);T=float(sys.argv[2])
    for d in map(int,sys.argv[3:]):
        B=basis(d);t=time.time();x=g.normal(size=d)/np.arange(1,d+1);y=val(B,x);st=.3;n=0
        while time.time()-t<T:
            z=x+st*np.abs(x).max()*g.normal(size=d)*(g.random(d)<.6);w=val(B,z);n+=1
            if w[0]<y[0]: x,y=z/np.abs(z).max(),w;st*=1.4
            else: st*=.94
            if st<1e-5: st=.2
        print('deg',d,'evals',n,'R3 %.5f c2/c1^2 %.4f c3/c1^3 %.4f'%y,np.round(x/np.abs(x).max(),4).tolist(),flush=True)
