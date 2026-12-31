"""Theorem A (ORDER2.md Section 5): upper bounds of the constants by upper sums. Every factor is replaced on each cell by its largest value (monotone or convex factors, so the largest value is at a corner).
Double precision; rounding error of these sums is below 1e-9, and a margin 1e-6 is added. usage: cert.py q ny ns"""
import numpy as np,sys
def cert(q,ny,ns,dl=1e-3):
    gh=np.exp(q*q/8);sg=1/6+1/(12*np.sqrt(3));a_=1/q**2-sg*gh;b_=sg*gh;assert a_>b_
    PP=lambda rho:1/(a_+b_*rho**2);Nl=1-q*q/12;cK=gh/12;Ph2=PP(0.)
    F=lambda x:np.log(a_+b_*x*x)/(2*b_)/12/Nl;k0=F(1.)-F(0.);kf=lambda y:F(1.)-F(np.exp(-k0)*(1-y))
    exg=lambda x:np.expm1(x)/x;exq=exg(q*q/8);e0=exq*q*q/24
    Phi=lambda u:(1+e0)*(u-u**3/3)-u*np.log(np.maximum(u,1e-300))+u*u/2
    cb=cK*Ph2**1.5/2/Nl;fb=cK*Ph2*Phi(1.)/(1-cK*Ph2)
    Y=np.linspace(0,1,ny+1);S=np.linspace(0,1,ns+1);y0,y1=Y[:-1,None],Y[1:,None];s0,s1=S[None,:-1],S[None,1:];dy=1/ny;ds=1/ns
    P2=PP(np.exp(-k0)*(1-y1));P=np.sqrt(P2);ek=np.exp(kf(y1));r2=(1-y0)**2;Pr=np.minimum(P2*r2,q*q);pre=ek**2/(1-Pr/12);eps=exq*Pr/24
    wl=y0+(1-y0)*s0;wh=y1+(1-y1)*s1;uh=y1/(y1+(1-y1)*s0);ul=y0/(y0+(1-y0)*s1)
    with np.errstate(divide='ignore'): iw=1/wl
    iw[0,0]=((dy+ds)*np.log(dy+ds)-dy*np.log(dy)-ds*np.log(ds))/dy/ds/(1-dy)      # mean of 1/w over the corner cell
    N0=1-q*q*np.minimum(wh,1)**2/12;be=ek*np.maximum(s0**2+(1-s0)**2,s1**2+(1-s1)**2)/2;cu=np.maximum(uh**2+(1-uh)**2,ul**2+(1-ul)**2)/2
    ce=P**3*y1*uh**2/72/Nl
    # integrands in dy ds, target v=1
    x0=q*cu*iw+ce;x1=P*ek*np.maximum(cu,(1-ul)/2)*iw+ce;g2=P2*(1-ul)*np.minimum(s1*iw,1/(1-np.minimum(y1,1-dy)));dev=(1+e0)*eps*P2/2*iw
    m=pre/N0*dy*ds;D=m*(2*x0*P*be+dev);A0=D+m*g2;K1=m*(2*x1*P*be+dev+g2);B=pre*P*(1+eps)*cb*np.minimum(wh,1)*(Phi(uh)+fb)*dy*ds
    a0=A0.sum(1);b=B.sum(1);n=ny;ix=np.minimum(np.ceil(uh*n-1e-12).astype(int),n)-1;ix=np.maximum(ix,0)   # tau is a step function on (Y[i],Y[i+1]]
    up=lambda t:dl+np.cumsum(a0+b*(1+t[-1])+(K1*t[ix]).sum(1))
    t=np.zeros(n)
    for _ in range(300):
        z=up(t)
        if abs(z-t).max()<1e-9 or z[-1]>50: break
        t=z
    t=t*(1+1e-6)+1e-6;ok=bool((up(t)<=t).all())
    fin=1-D.sum()-b.sum()*(1+t[-1])-(K1*t[ix]).sum()-1e-6
    return dict(q=q,k0=float(k0),Phat2=float(Ph2),D0=float(D.sum()),A0=float(a0.sum()),A1=float(K1.sum()),B=float(b.sum()),T=float(t[-1]),supersolution=ok,lower_bound=float(fin))
if __name__=='__main__': print({k:(round(x,5) if isinstance(x,float) else x) for k,x in cert(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])).items()})
