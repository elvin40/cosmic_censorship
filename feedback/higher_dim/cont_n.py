"""Continue smooth members in the internal dimension n (kappa^2=n/(n+2)); rates."""
from modes import *
import sys
def newton(p,k,o):
    for i in range(15):
        d=np.linalg.solve(jac(p,k,o),-F(p,k,o)); p=p+d*min(1,.5/abs(d).max())
        if abs(d).max()<1e-9: return p
    raise RuntimeError
if __name__=='__main__':
    c0,n1,N,st=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    p,k,o,d,r=solve(c0,N,1.05); x,D,I=o; n=2.; X=x[-1]; cc=(2*x/X-1); 
    while True:
        k=np.sqrt(n/(n+2)); g,gt,V,q=metric(p,k,o); xc=np.interp(0,-(gt-2*x),x); w,_=rates(p,k,o)
        W=-V*x*x; y=gt/g
        print('n %.3f k2 %.5f cT %.6f xc/X %.4f y* %.5f w* %.5f'%(n,k*k,(k*k-2*np.exp(2*p[0]/k))/3,xc/x[-1],np.interp(xc,x,y),np.interp(xc,x,W)),'rates',np.round(w[:6],6),flush=True)
        if abs(n-n1)<1e-9: break
        n+=np.sign(n1-n)*min(st,abs(n1-n)); p=newton(p,np.sqrt(n/(n+2)),o)
        # keep the cone inside: rescale u by x->x*s if xc/X leaves [.85,.99]
