"""Exact quartic form of <A4> = W4 + K2^2/2 - 1/2 int_1^inf E^2 da, and its minimum over piecewise constant g (Gauss rules exact per cell pair up to quadrature)."""
import sys;sys.path[:0]=['../w4_proof','../order2']
import numpy as np;from gform import tensor;from parts import minim,val
def E2(e):
    """matrix of int_{e0}^inf E(a)^2 da, E(a)=int_a^inf g^2 (acts on g^2)"""
    n=len(e)-1;L=np.diff(e);M=np.zeros((n,n));q,w=np.polynomial.legendre.leggauss(3);q=(q+1)/2;w=w/2
    for i in range(n):
        for t,c in zip(q,w):
            u=np.where(np.arange(n)>i,L,0.);u[i]=L[i]*(1-t);M+=c*L[i]*np.outer(u,u)
    I=np.zeros((n*n,n*n));d=np.arange(n)*(n+1);I[np.ix_(d,d)]=M;return I
if __name__=='__main__':
    import a4
    x,d=a4.setup(800)
    for nm,h,g in (('v',lambda v:v,lambda x:1/(2*x*x)),('v^2',lambda v:v*v,None)):
        a=a4.val(h(x),x,d);print(nm,'a4.py <A4>/K2^2',a[0]/a[1]**2)
    for n in (24,48):
        e=np.geomspace(1,300,n+1);I,k=tensor(e);g=1/(2*e[:-1]*e[1:]);K=k@g**2;print('h=v formula',n,(val(I,g)-.5*val(E2(e),g))/K**2,'exact 4/3')
    for r,n,hi in ((2,16,5),(1.5,24,8),(1.3,36,12)):
        e=np.concatenate([[0],r**np.arange(n)])/r**(n-hi);I,k=tensor(e);c,g=minim(I,k,6);print('limit problem (int E^2 dropped: lower order in the scale) ratio',r,'min <A4>/K2^2 = %.5f'%c,flush=True)
    for n,X in ((24,100),(36,300),(44,3000)):
        e=np.geomspace(1,X,n+1);I,k=tensor(e);c,g=minim(I-.5*E2(e),k,6);print('[1,%d) cells %d min %.5f'%(X,n,c),flush=True)
