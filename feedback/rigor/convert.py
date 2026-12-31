"""Bondi-type grid data (t,x), phi,G,B of an echoing solution -> RT fields (starting values for Newton). args: grid.npz out.npz M N
Null labels: t (outgoing cones) and T (arrival time of an ingoing ray at the center). U(T)=u_- has U(T+H)=exp(-(1-<a>)H)U(T) and is linear in 1-x at C."""
import sys
from rt import *
from scipy.interpolate import CubicSpline, make_interp_spline
def convert(g,M,N,ds=.01,smax=None,nT=192):
    z=np.load(g); x,t,H=z['x'],z['t'],float(z['half_period']); ph,G,B=z['phi'],z['G'],z['B']; nt=len(t); k=np.fft.fftfreq(nt,1/nt)
    a=G[:,-1]-1; am=a.mean(); mu=(1-am)*H/(2*np.pi); print('<a>',am,'mu',mu)
    ev=lambda f,tt,odd=0:np.real(np.exp(1j*np.pi*np.outer(tt/H,2*k+odd))@np.fft.fft(f*np.exp(-1j*np.pi*odd*t/H)[:,None],axis=0)/nt)
    T0=np.arange(nT)*H/nT; smax=smax or 32/(1-am); ns=int(smax/ds); X=np.zeros(nT); D=None; xs=[];ds_=[];S=np.arange(ns+1)*ds
    # integrate backward in s=T-t ; y=1-x in the last part. dx/ds=B-x ; d(x_T)/ds=-(1-B_x)x_T
    nH=int(round(H/ds)); ds=H/nH; S=np.arange(ns+1)*ds; bb=np.c_[(1-B[:,:-1])/(1-x[:-1]),a]; bx=np.c_[0*a,(G[:,1:]-B[:,1:])/x[1:]]; ii=np.arange(nT)
    sp=[make_interp_spline(x,np.r_[ev(bb,T0-j*ds/2),ev(bx,T0-j*ds/2)].T,k=7) for j in range(2*nH)]
    def f(j,l): c=sp[j%(2*nH)](1-np.exp(l)); return -(1-c[ii,ii]),-(1-c[ii,nT+ii])      # l=log(1-x) ; d l/ds, d log(x_T)/ds
    l=np.zeros(nT); D=np.log(ev(B,T0)[:,0]); xs=[l.copy()]; dl=[D.copy()]
    for i in range(ns):
        k1=f(2*i,l);k2=f(2*i+1,l+ds/2*k1[0]);k3=f(2*i+1,l+ds/2*k2[0]);k4=f(2*i+2,l+ds*k3[0]); l=l+ds/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); D=D+ds/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); xs.append(l.copy()); dl.append(D.copy())
    X=-np.expm1(np.array(xs).T); D=np.array(dl).T                       # x and log(x_T), (nT, ns+1)
    # U'(T) from D: on C  y_T' : D = -U'(T)*p(t)exp((1-<a>)t) with (log p)'=<a>-a ; use log D at large s
    ip=np.fft.fft(a-am)/nt; kk=np.where(k==0,1,k); P=lambda tt:np.real(np.exp(2j*np.pi*np.outer(tt/H,k))@np.where(k==0,0,ip/(2j*np.pi*kk/H)))   # integral of a-<a>
    lo=np.array([D[:,j]-(1-am)*(T0-S[j])+P(T0-S[j]) for j in (int(.7*ns),int(.85*ns),ns)]); print('spread of the limit',np.ptp(lo,axis=0).max()); L=lo[2]
    # -U=exp(-lam T)w(T); U'=e^{L}: lam w - w' = e^{L+lam T}
    lam=1-am; q=np.fft.fft(np.exp(L+lam*T0))/nT; kT=np.fft.fftfreq(nT,1/nT); wh=q/(lam-2j*np.pi*kT/H); w=lambda tt:np.real(np.exp(2j*np.pi*np.outer(tt/H,kT))@wh); wp=lambda tt:np.real(np.exp(2j*np.pi*np.outer(tt/H,kT))@(wh*2j*np.pi*kT/H))
    lU=lambda T:-lam*T+np.log(w(T))
    def inv(l):                                                         # T with log(-U)=l
        T=-l/lam
        for _ in range(60): T=T+(lU(T)-l)/lam*.7
        return T
    s=RT(M,N); nx=N; tau=4*np.pi*np.arange(2*M)/(2*M); th=np.pi*(np.arange(2*nx)+.5)/(2*nx); xi=np.cos(th[:nx]); F=np.zeros((3,2*M,2*nx)); SX=CubicSpline(S,X.T); SD=make_interp_spline(S,D.T,k=5); SX=make_interp_spline(S,X.T,k=5)
    fph=make_interp_spline(x,ph.T,k=5); fG=make_interp_spline(x,G.T,k=5); n4=np.arange(nT)
    for j,ta in enumerate(tau):
        tt=inv(np.log1p(xi)-mu*ta); TT=inv(np.log1p(-xi)-mu*ta); sv=np.clip(TT-tt,0,S[-1]); E=lambda tq:np.real(np.exp(2j*np.pi*np.outer(tq/H,kT)))
        Et=np.exp(2j*np.pi*np.outer(TT/H,kT))/nT; it=lambda V:np.real(np.einsum('ij,ij->i',Et,np.fft.fft(V,axis=1)))
        XX=np.clip(it(SX(sv)),0,1); lD=it(SD(sv)); Eo=np.exp(1j*np.pi*np.outer(tt/H,2*k+1))/nt; vp=np.real(np.einsum('ij,ij->i',Eo,np.fft.fft(fph(XX)*np.exp(-1j*np.pi*t/H)[None],axis=1))); Ee=np.exp(2j*np.pi*np.outer(tt/H,k))/nt; vG=np.real(np.einsum('ij,ij->i',Ee,np.fft.fft(fG(XX),axis=1)))
        lUp=lambda T:-lam*T+np.log(lam*w(T)-wp(T)); z2=np.log(vG)-2*tt+lD+2*np.log(mu)+2*(np.log(2)-mu*ta)-lUp(tt)-lUp(TT)
        # rows: phi, zeta-(H/2pi)tau, log(xi/r)  (r=x e^-t)
        F[0,j,:nx]=vp; F[1,j,:nx]=-z2/2-H/(2*np.pi)*ta; F[2,j,:nx]=np.log(xi/XX)+tt-H/(2*np.pi)*ta
    F[...,nx:]=F[...,:nx][...,::-1]; c=sf.rfft(F,axis=1,norm='forward')[:,:M]; c=(sf.dct(c.real,2,axis=-1)+1j*sf.dct(c.imag,2,axis=-1))[...,:N]/(4*nx); print('Chebyshev tail',abs(c[...,-6:]).max(),'tau tail',abs(c[:,-4:]).max(),'size',abs(c).max())
    # D^- f=(-d_tau+mu(1-xi)d_xi)f ; (1-xi)d_xi=-P(1+xi)d_xi P
    dt=.5j*s.m; Dm=lambda f:-dt*f-mu*par(DA(par(f))-par(f)); c0=H/(2*np.pi)
    w4=Dm(c[0]); w3=Dm(c[1]); w3[0,0]+=-c0+mu; w2=Dm(c[2]); w2[0,0]+=-c0+mu
    # Q: mu+Q xi^2 = exp(log(xi/r)-zeta) ; w1=2 xi Q+w2^- + w2^+ , w2^+=-P w2
    gg=lambda f:(lambda A:sf.irfft((sf.dct(np.pad(A.real,((0,0),(0,s.Gx+1-N))),1,axis=-1)+1j*sf.dct(np.pad(A.imag,((0,0),(0,s.Gx+1-N))),1,axis=-1)),s.Gt,axis=0,norm='forward'))(f)
    e=np.exp(gg(c[2]-c[1])); E_=s.coef(e[None])[0]; v0=(E_*np.where(np.arange(N)==0,1,2*np.cos(np.arange(N)*np.pi/2))).sum(1); print('value at xi=0 minus mu (0 expected):',abs(v0-np.where(np.arange(M)==0,mu,0)).max())
    Q2=2*divxi(E_); w1=Q2+w2-par(w2); C=s.proj(np.array([w1,w2,w3,w4]))
    al=-np.angle(C[3,1,0]); C=C*np.exp(1j*s.m*(al+np.pi/2)); return mu,s.proj(C),H     # gauge Re w4_10=0 by a shift of tau
if __name__=='__main__':
    g,out,M,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); mu,C,H=convert(g,M,N,ds=float(sys.argv[5]) if len(sys.argv)>5 else .01,nT=int(sys.argv[6]) if len(sys.argv)>6 else 192); s=RT(M,N); r=s.F(mu,C); print('residual of the start, unweighted l1',norm(r,1,1),'2K',2*s.K(mu,C),'P',2*H); np.savez(out,mu=mu,C=C)
