"""March from the center (equations and cone series of third/dn.py) with a method of order 8 (DOP853 coefficients, fixed step), derivatives in time by FFT, a sharp filter, and direct evaluation at the nodes of a mesh.
The RK4 march of cone_long_period/seed.py has an error of 6e-7 at the sharpest time of solution 6 (comparison y6, z6); this march is used for the start fields and for the check from the center.
field(c,H,sig,x): h at the times sig=t/H and radii x.  c: complex Fourier coefficients of the central field in the proper time at the center (centerx.predict, seed.cen)."""
from seed import *; from scipy.integrate._ivp import dop853_coefficients as DC
from scipy import fft as sf
A_,B_=DC.A[:12,:12],DC.B[:12]
class M8(ST.DN):
    def __init__(s,K,nt=1536,ymatch=.05,oC=14,w0=.004,cfl=1.0,p=40):
        super().__init__(K,nt,ymatch=ymatch,oC=oC,w0=w0,cfl=cfl); k=s.k; k2=k.copy(); k2[nt//2]=0; s.e=np.exp(1j*np.pi*s.tau); s.ec=np.conj(s.e); s.m0=2j*np.pi*k2; s.m1=1j*np.pi*(2*k+1); s.f0=np.exp(-36*(np.abs(2*k)/nt)**p); s.f1=np.exp(-36*(np.abs(2*k+1)/(nt+1))**p)
        s.de=lambda f:sf.ifft(s.m0*sf.fft(f)).real; s.do=lambda f:(s.e*sf.ifft(s.m1*sf.fft(s.ec*f))).real; s.fl=lambda Y:np.array([sf.ifft(s.f0*sf.fft(y)).real if i in(0,3,4) else (s.e*sf.ifft(s.f1*sf.fft(s.ec*y))).real for i,y in enumerate(Y)])
    def rh(s,Y,H): X,h,ph,g,b=Y; th=(h-ph)/X; M=(g-b)/X; L=s.de(X)/H-X+b; return np.array([L,s.do(h)/H-(g-b)*th,L*th,L*g*th*th*X,L*M])
    def ctr(s,A,H):
        class O:
            def __matmul__(o,f): return s.do(f)
        old=s.Dd; s.Dd=O(); r=s.center(A,H); s.Dd=old; return r
    def go(s,c,H,ym,thin=0,wmax=400.,yrec=0.):
        """march until max(1-X/X_C)<=ym (X_C from the first-order formula); returns the last fields and, for thin>0, X and h on the center, on 8 lines of the series, and on every thin-th line (until 1-X/X_C<=yrec)"""
        A=s.Od@c; co=s.ctr(A,H); p=lambda c,X:sum(z*X**i for i,z in enumerate(c)); X=0*A; n=16; dw=s.w0/n; f=lambda X:s.de(X)/H-X+p(co[3],X); XS,HS=[X],[A]
        for i in range(n):
            k1=f(X);k2=f(X+dw/2*k1);k3=f(X+dw/2*k2);k4=f(X+dw*k3);X=X+dw/6*(k1+2*k2+2*k3+k4)
            if i%2: XS.append(X); HS.append(p(co[0],X))
        Y=np.array([X]+[p(z,X) for z in co]); w=s.w0; hm=s.cfl*H/(np.pi*s.nt); cnt=0; K=np.zeros((12,)+Y.shape); D=s.DE/H
        while w<wmax:
            d=min(hm,.25*w)
            for i in range(12): K[i]=s.rh(Y+d*np.tensordot(A_[i,:i],K[:i],1) if i else Y,H)
            Y=s.fl(Y+d*np.tensordot(B_,K,1)); w+=d; cnt+=1
            if thin>0 and (cnt%thin==0 or w<20*s.w0): XS.append(Y[0]); HS.append(Y[1])
            if cnt%int(round(.5/hm))==0:
                if not np.isfinite(Y).all() or Y[0].max()>1e8: raise FloatingPointError('no cone')
                X,h_,ph,g,b=Y; L=s.de(X)/H-X+b; e=np.linalg.solve(D-np.diag(1-(g-b)/X),-L)/X
                if abs(e).max()<=yrec: thin=0
                if abs(e).max()<=ym: break
        return Y,w,np.array(XS),np.array(HS)
    def mism(s,c,H,y1=None):
        """rms and max of h minus the analytic series at C on a line with 1-X/X_C<=ymatch; mean of a"""
        Y2,w2,_,_=s.go(c,H,1e-7); q=s.cone(Y2,H); Y1,w1,_,_=s.go(c,H,s.ym); y=1-Y1[0]/q['XC']; S=sum(z*y**k for k,z in enumerate(q['h'])); r=Y1[1]-S; return dict(rms=np.sqrt((r**2).mean()),max=abs(r).max(),am=q['am'],y=(y.min(),y.max()),last=abs(q['h'][-1]*y**s.oC).max(),r=r,yy=y,w=(w1,w2),q=q)
def field(d,c,H,sig,xo,thin=2,xm=(.93,.97)):
    c=np.r_[c.real,-c.imag] if np.iscomplexobj(c) else c; Y,_,XS,HS=d.go(c,H,1e-7,thin,yrec=.02); q=d.cone(Y,H); n=d.nt; nl=len(XS); lx=np.log(q['XC'])/H; Fl=np.fft.fft(lx)/n; E=lambda T:np.exp(2j*np.pi*np.outer(T,d.k)); sig=np.asarray(sig); L2=np.log(2.)/H       # t/H=tau-log(X_C/2)/H (the time of cen())
    fg=np.arange(-2*n,3*n)/n; T=np.interp(sig,fg-np.tile(lx,5)+L2,fg)
    for _ in range(12): M=E(T); T=T-(T-(M@Fl).real+L2-sig)/(1-(M@(2j*np.pi*d.k*Fl)).real)
    r=T-(E(T)@Fl).real+L2-sig
    assert abs(r).max()<1e-12; Me=E(T); Mo=np.exp(1j*np.pi*T)[:,None]*Me; e2=lambda f:(Me@(np.fft.fft(f,axis=0)/n)).real; eo=lambda f:(Mo@(np.fft.fft((f.T*d.ec).T,axis=0)/n)).real
    XC=e2(q['XC']); X=e2(XS.T); del XS; h=eo(HS.T); del HS; hC=np.array([eo(z) for z in q['h']]); o=np.zeros((len(sig),len(xo)))
    for i in range(len(sig)):
        x=X[i]/XC[i]; j=x<xm[1]; f=xo<xm[0]; o[i,f]=mis(x[j],h[i,j],k=7)(xo[f]); yy=1-xo[~f]; o[i,~f]=sum(hC[k_][i]*yy**k_ for k_ in range(len(hC)))
    return o,dict(am=q['am'],lines=nl)
def tail(c,k0,k1,K):
    """replace the coefficients from k1 on by the continuation of c_{k+1}/c_k = q0+q1/k+q2/k^2 fitted on k0<=k<k1 (the spectrum of the central field is geometric; the extrapolated or interpolated one has noise near 1e-8)"""
    k=np.arange(k0,k1-1)+1.; q=c[k0+1:k1]/c[k0:k1-1]; V=np.c_[k**0,1/k,1/k**2]; b=np.linalg.lstsq(V,q,rcond=None)[0]; o=np.zeros(K,complex); o[:k1]=c[:k1]
    for m in range(k1,K): o[m]=o[m-1]*(b[0]+b[1]/m+b[2]/m**2)
    return o
if __name__=='__main__':
    # self-check: central field of s5B marched and compared with s5B, two resolutions
    s,h,H=load(D0+'/st/s5B'); c,H=cen(D0+'/st/s5B',K=160); R=[]
    for nt,cfl in ((1024,1.),(1536,.8)):
        t0=time.time(); d=M8(160,nt,cfl=cfl); o,i=field(d,c,H,s.sig(),s.x); R.append(o); print(nt,cfl,'max |march-s5B| %.2e'%abs(o.reshape(h.shape)-h).max(),i,'%.0fs rss %d'%(time.time()-t0,rss()),flush=True)
    print('two marches differ by %.2e'%abs(R[1]-R[0]).max()); assert abs(R[1]-R[0]).max()<1e-6
