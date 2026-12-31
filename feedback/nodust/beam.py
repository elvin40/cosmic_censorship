# Oscillating data theta = A sin(n r) on 0<r<1 (dust density F=A^2/2 as n->oo).
# Threshold amplitude A*(n) for collapse. Prediction (leading order): 1/A*^2 = log n + const.
import numpy as np, sys
def aux(r,h):
    dr=np.diff(r); hc=h[0]-(h[1]-h[0])*r[0]/(r[1]-r[0])
    I=np.empty_like(r); I[0]=.5*(hc+h[0])*r[0]; I[1:]=I[0]+np.cumsum(.5*(h[1:]+h[:-1])*dr)
    p=I/r; q=(h-p)**2/r
    L=np.empty_like(r); L[0]=.5*q[0]*r[0]; L[1:]=L[0]+np.cumsum(.5*(q[1:]+q[:-1])*dr)
    g=np.exp(L)
    J=np.empty_like(r); J[0]=.5*(1+g[0])*r[0]; J[1:]=J[0]+np.cumsum(.5*(g[1:]+g[:-1])*dr)
    return p,g,J/r
def run(A,n,ppw):
    N=int(ppw*n/(2*np.pi)); r=(np.arange(N)+1.)/N
    x=np.linspace(0,n,40*N//10+1); s=np.sinc(x/np.pi); Si=np.concatenate([[0],np.cumsum(.5*(s[1:]+s[:-1])*np.diff(x))])
    h=A*(np.interp(n*r,x,Si)+np.sin(n*r)); lo=1.; Kmax=0
    while len(r)>12:
        p,g,b=aux(r,h); lo=min(lo,(b/g).min())
        if lo<0.02: return True,lo
        du=2*r[0]/b[0]                       # innermost ray reaches the center
        dr1=-b/2; dh1=(g-b)*(h-p)/(2*r)
        rm=r+.5*du*dr1; hm=h+.5*du*dh1
        p,g,b2=aux(rm,hm)
        r=r-.5*du*b2; h=h+du*(g-b2)*(hm-p)/(2*rm)
        k=r>1e-3*(r[1]-r[0]) if len(r)>1 else r>0
        k[0]=False; r=r[k]; h=h[k]
        if not np.isfinite(h).all() or (np.diff(r)<=0).any(): return True,lo
    return False,lo
def thr(n,ppw):
    a,b=.1,1.5
    while b-a>1e-3:
        c=.5*(a+b)
        if run(c,n,ppw)[0]: b=c
        else: a=c
    return .5*(a+b)
if __name__=="__main__":
    for ppw in (24,48):
        P=None
        for n in (12.5,25,50,100,200,400,800)[:7 if ppw==24 else 6]:
            A=thr(n,ppw); s="" if P is None else "slope d(1/A^2)/d(log n) = %.3f"%((1/A**2-P)/np.log(2)); P=1/A**2
            print(ppw,n,"A*=%.4f 1/A*^2=%.3f F*=%.4f"%(A,P,A*A/2),s,flush=True)
