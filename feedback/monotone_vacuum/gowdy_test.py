"""Tests on Gowdy T^3 (area time t, singularity t->0). Functionals (increasing t is away from the singularity):
E=int e dtheta, e=t^2(P_t^2+P_x^2+e^2P(..)); M=int H^3 sqrt h=int (e+3)^3/(1728 t^2 A^2), A^2=t^-1/2 e^{l/2};
g=(1/2t) int_{|x|<t} e  (rescaled cone average).   K=int_{|x|<a+t} e.  dE/dt>=0, dK/dt>=0 are theorems; M,g,e are tested."""
import numpy as np
from scipy.special import j0,j1,y0,y1
from scipy.integrate import cumulative_trapezoid as ct, trapezoid as tz
rng=np.random.default_rng(1); T=np.geomspace(1e-3,8,3000); nx=512; X=np.arange(nx)*2*np.pi/nx
def pol(v0,a,b,T=T,X=X):
    n=np.arange(1,len(a)+1); s=np.outer(T,n); C=np.cos(np.outer(n,X)); Sn=np.sin(np.outer(n,X))
    f=a*j0(s)+b*y0(s); fd=-(a*j1(s)+b*y1(s))*n
    Pt=-v0/T[:,None]+fd@C; Px=-(f*n)@Sn; return Pt,Px
def quant(Pt,Px,T=T,X=X):
    tt=T[:,None]; e=tt**2*(Pt**2+Px**2); lx=2*tt*Pt*Px
    l0=np.concatenate([[0],np.cumsum((lx[-1][1:]+lx[-1][:-1])/2)*(X[1]-X[0])]); L=ct(e,np.log(T),axis=0,initial=0); l=l0+L-L[-1]
    G=3*np.log(e+3)-1.5*np.log(tt)-l/2; m=G.max(1); LM=m+np.log(np.exp(G-m[:,None]).mean(1)); return e,e.mean(1)*2*np.pi,LM,l   # LM=log M+const
def wrong(F,sign=1): d=sign*np.diff(F); return float(-d[d<0].sum()/np.abs(d).sum())
def rand():
    m=rng.integers(1,9); am=10**rng.uniform(-1.5,1); n=np.arange(1,m+1); return rng.uniform(-2,2),am*rng.normal(size=m)/n**rng.choice([0,.5,1]),am*rng.normal(size=m)/n**rng.choice([0,.5,1])*rng.choice([0,1])
if __name__=="__main__":
    w=[]; 
    for i in range(300):
        d=rand(); e,E,M,l=quant(*pol(*d)); w.append((wrong(E),wrong(M,-1),max(wrong(e[:,k]) for k in range(0,nx,16)),np.max(np.gradient(M,np.log(T)))))
    w=np.array(w); print("300 random polarized data; share of variation in the wrong direction: median, max")
    for k,nm in enumerate(("E (integrated)","log M (area foliation)","e at fixed theta")): print("  %-24s %.4f %.4f"%(nm,np.median(w[:,k]),w[:,k].max()))
    print("  max of dlogM/dlog t over data (theorem in CMC slices: <=0): %.4f; data with a violation: %d"%(w[:,3].max(),(w[:,3]>1e-3).sum()))
    for nt in(3000,12000):   # one explicit violation, two resolutions
        TT=np.geomspace(1e-3,8,nt); LM=quant(*pol(0.,np.array([0,0,0,3.]),np.zeros(4),T=TT),T=TT)[2]; g=np.gradient(LM,np.log(TT)); k=g.argmax(); print("  P=3 J0(4t)cos(4 theta), %d time points: max dlogM/dlog t = %.4f at t=%.3f"%(nt,g[k],TT[k]))
    # rescaled cone average around theta0, exact profiles
    bad=0; mx=0
    for i in range(200):
        d=rand(); th0=rng.uniform(0,2*np.pi); TT=np.geomspace(1e-3,1,400); u=np.linspace(-1,1,401); g=np.empty(400); K=np.empty(400); a=.3
        n=np.arange(1,len(d[1])+1)
        for q,t in enumerate(TT):
            for nm,xs in(("g",th0+t*u),("K",th0+(a+t)*u)):
                Pt,Px=pol(*d,T=np.array([t]),X=xs); val=t*t*(Pt**2+Px**2)[0]
                if nm=="g": g[q]=tz(val,u)/2
                else: K[q]=tz(val,u)*(a+t)
        bad+=wrong(K)>1e-6; mx=max(mx,min(wrong(g),wrong(g,-1)))
    print("200 data: violations of K monotone: %d;  rescaled cone average g: largest min(up,down) share %.3f (0=monotone, .5=no direction)"%(bad,mx))
    # unpolarized, spikes: P=v0-type data, tau=-log t, 4th order in space (FFT), RK4
    n=2048; x=np.arange(n)*2*np.pi/n; kk=np.fft.rfftfreq(n,1/n); dl=np.exp(-36*(kk/kk.max())**24)
    dx=lambda f:np.fft.irfft(1j*kk*dl*np.fft.rfft(f)); dxx=lambda f:np.fft.irfft(-kk**2*dl*np.fft.rfft(f))
    for v0 in(2.,5.):
        Y=np.array([0*x,v0*np.cos(x),np.cos(x),0*x]); tau=0; h=6e-4
        def F(tau,Y):
            P,p,Q,r=Y; s=np.exp(-2*tau); return np.array([p,np.exp(2*P)*(r*r-s*dx(Q)**2)+s*dxx(P),r,-2*p*r+s*(dxx(Q)+2*dx(P)*dx(Q))])
        rows=[]; l=None
        for i in range(int(7/h)+1):
            if i%50==0:
                P,p,Q,r=Y; s=np.exp(-2*tau); e=p*p+s*dx(P)**2+np.exp(2*P)*(r*r+s*dx(Q)**2)
                lxx=-2*(p*dx(P)+np.exp(2*P)*r*dx(Q))   # l_x = 2t(PtPx+..), t P_t=-P_tau
                if l is None: lh=np.fft.rfft(lxx); lh[1:]/=1j*kk[1:]; lh[0]=0; l=np.fft.irfft(lh)
                else: l=l-(e+eo)/2*50*h
                eo=e; rows.append((tau,e.mean()*2*np.pi,((e+3)**3/1728*np.exp(1.5*tau-l/2)).mean()*2*np.pi,e.max(),np.abs(dx(P)).max(),wrong(np.array([0,1.]))))
            a=F(tau,Y);b=F(tau+h/2,Y+h/2*a);c=F(tau+h/2,Y+h/2*b);d=F(tau+h,Y+h*c);Y=Y+h/6*(a+2*b+2*c+d); tau+=h
        R=np.array(rows); print("unpolarized v0=%g: E from %.3f to %.3f, wrong share %.2e; max dlogM/dlog t %.4f; max|P_x| at end %.0f; max e at end %.3f"%(v0,R[0,1],R[-1,1],wrong(R[:,1],-1),np.max(-np.gradient(np.log(R[:,2]),R[:,0])),R[-1,4],R[-1,3]),flush=True)
