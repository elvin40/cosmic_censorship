"""D=8 control (S^2xS^4, Einstein root b0=0.259625): rates. Second order: chi=chi0+A e^{ls}v1+A^2 e^{2ls}v2, (2l B - J)v2=(1/2)F''(v1,v1).
Observable X=delta chi(x0): dX/ds = l X + c X^2, c=l v2(x0)/v1(x0)^2.  Focusing part: k2*int x v1_x^2 dx (from ln g)."""
from smooth import *; import modes
from scipy.optimize import brentq
def start(cT,q,N,Xf=1.05):
    p0,k,o0,d,r=modes.solve(cT,N,Xf,n=q); return p0/k-np.log(k),mk(N,o0[0][-1],min(1.,.5/np.sqrt(1+abs(cT))))
def second(p,k2,o,lab):
    xc=cone(p,k2,o); w,v=rates(p,k2,o); x,D,I=o.x,o.D,o.I; B=2*(np.eye(len(x))+x[:,None]*D); J=jac(p,k2,o)
    for j in range(3):
        l=w[j].real
        if l<=0: continue
        v1=v[:,j].real; v1=v1/interp(o,v1,0.)
        h=1e-3/abs(v1).max(); f2=lambda h:(F(p+h*v1,k2,o)+F(p-h*v1,k2,o)-2*F(p,k2,o))/h**2
        Q=.5*(4*f2(h/2)-f2(h))/3; v2=np.linalg.solve(2*l*B-J,Q); q1=D@v1; foc=k2*interp(o,I@(x*q1*q1),xc)
        c=[l*interp(o,v2,t*xc)/interp(o,v1,t*xc)**2 for t in (0,.25,.5,.75,1)]
        print(lab,'rate %.5f'%l,' c at x/xc=0,1/4,1/2,3/4,1:',np.round(c,4),' focusing part (v1(0)=1): %.5f'%foc,flush=True)
if __name__=='__main__':
    for N in (48,64):
        for b0 in (0.259625,0.04073):
            q=4.; cT=(2/3)*(1-2/((q+2)*b0*b0))/3; p,o=start(cT,q,N); p=newton(p,q/(q+2),o); w,_=rates(p,q/(q+2),o)
            print('D=8 N',N,'b0',b0,'y* %.5f'%yS(p,2/3,o,cone(p,2/3,o)),'rates',np.round(w[:5],5),' expected',5/3,flush=True)
    for N in (48,64):
        p,o=start(-0.217635,2.,N); p=newton(p,.5,o); second(p,.5,o,f'N{N} D=6 member 0')
        for q in (2.,1.,.1,.01,0.):
            p,o,_=track(q if q==2. else qo,q,.1,N,p,o,log=False); qo=q
            if q<2: second(p,q/(q+2),o,f'N{N} D={4+q} smooth branch')
        o=mk(N,.525); p=-np.log(1-o.x)-.5*np.log(2)
        for q in (0.,.01,.1): 
            p,o,_=track(0.,q,.1,N,p,o,log=False) if q==0 else (newton(p,q/(q+2),o),o,0); second(p,q/(q+2),o,f'N{N} D={4+q} homogeneous')
