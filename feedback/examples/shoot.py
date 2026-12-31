"""Reduced problem: unknown = Fourier coefficients of phi(center,U) and P (and drift). Interior by the march of ../echoing/per.py (numba copy, same scheme).
Residual = rough part at the cone: w=h_xi on the ray label L, minus the leading smooth term, times (1-x)^(-e), e=<a>/(1-<a>), at all times (valid for e<2, <a><2/3), divided by the size of the center function. Zero for an interior that is smooth at C."""
import numpy as np, numba as nb
from scipy.optimize import least_squares
from guess import *
REG=float(os.environ.get('REG','0'))   # weight of the penalty k^2|c_k|/|c| on high harmonics of the center function
@nb.njit(cache=True,fastmath=False)
def mc(hc,P,m,it,mumax,dr):
    """returns ok, h on last two rays, R on last two rays, xi-increment, a(cone), max mu. dl=dU=P/n; needs only the previous ray."""
    n=len(hc); D=P/n; E=np.exp(-D); R=np.zeros(n);H=hc.copy();G=np.ones(n);B=np.ones(n);F=hc.copy();rp=np.zeros(n);rg=np.zeros(n);lg=np.zeros(n);V=np.full(n,.5); mm=0.
    R1=np.zeros(n);H1=np.zeros(n);G1=np.zeros(n);B1=np.zeros(n);F1=np.zeros(n);V1=np.zeros(n); H0=H.copy()
    for d in range(m):
        for i in range(n):
            j=i+1 if i<n-1 else 0; add=0. if i<n-1 else dr; Ru=R[j]; Hu=H[j]+add; gu=E*B[j]
            if Ru>0: su=(G[j]-B[j])*(H[j]-F[j])/(2*Ru); ku=(G[j]-B[j])/(2*Ru)
            else: su=0.;ku=0.
            g=G[i];b=B[i];th0=H[i]-F[i];th=th0;q0=th0*th0/R[i] if R[i]>0 else 0.
            for _ in range(it):
                r1=E*Ru+D/4*(b+gu); h=Hu-D/2*((g-b)*th/(2*r1)+su); dR=r1-R[i]
                if not dR>0: return False,H,H1,V,V1,G,B,F,mm,R
                p1=rp[i]+dR*(h+H[i])/2; ph=p1/r1; th=h-ph; l1=lg[i]+dR*(th*th/r1+q0)/2; g=np.exp(l1); b1=rg[i]+dR*(g+G[i])/2; b=b1/r1
            mu=1-b/g
            if not mu<mumax: return False,H,H1,V,V1,G,B,F,mm,R
            mm=max(mm,mu); R1[i]=r1;H1[i]=h;G1[i]=g;B1[i]=b;F1[i]=ph; V1[i]=E*V[j]*np.exp(D/2*((g-b)/(2*r1)+ku)); rp[i]=p1;rg[i]=b1;lg[i]=l1
        R,R1=R1,R;H,H1=H1,H;G,G1=G1,G;B,B1=B1,B;F,F1=F1,F;V,V1=V1,V
    return True,H,H1,V,V1,G,B,F,mm,R
class Shoot:
    """alt: harmonics 1,3,..,2K-1; else 1..K plus drift. y=[coeffs cos,sin interleaved, log P (, dr)]. The phase is free: Levenberg-Marquardt takes the minimum-norm step."""
    def __init__(s,K,n=120,alt=True,L=12.,it=4,mumax=.97): s.K,s.n,s.alt,s.L,s.it,s.mumax=K,n,alt,L,it,mumax; k=(2*np.arange(K)+1) if alt else 1+np.arange(K); t=2*np.pi*np.arange(n)/n; s.k=k; s.M=np.stack([f(j*t) for j in k for f in (np.cos,np.sin)],1); s.nc=2*K
    def center(s,y,n=None):
        if n is None: return s.M@y[:s.nc]
        t=2*np.pi*np.arange(n)/n; return np.stack([f(j*t) for j in s.k for f in (np.cos,np.sin)],1)@y[:s.nc]
    def res(s,y,full=False,m_=None):
        P=np.exp(y[s.nc]); dr=0. if s.alt else y[s.nc+1]; hc=s.center(y); M_=m_ or int(s.L*s.n/P); ok,H,H1,V,V1,G,B,F,mm,s.Rl=mc(hc,P,M_,s.it,s.mumax,dr)
        m=s.n//2 if s.alt else s.n
        if not ok or not np.isfinite(H).all(): return None if full else np.full(m,1e3)
        n=s.n; D=P/n; a=(G/B-1).mean()                      # V=dR/dl on the last ray; tail int_l^inf V dl ~ geometric: one more period in l multiplies V(U,l) by q
        lr=np.log(V/V1)/D; Z=np.empty(n); q=0.               # d ln V/dl at fixed U (previous ray V1 has label l-D)
        # periodic solution of dZ/dU = Z*(d ln V/dU at fixed label) , label l+U -> dZ/dl=-V. Discrete: Z(U,l)=int V dl, V(U,l+s)=V(U+s,l)*rho(U,s) with rho from d ln V/dU|_ray = d ln V/dU - d ln V/dl
        lv=np.log(V); sl=np.gradient(np.r_[lv[-2:],lv,lv[:2]],D)[2:-2]; k=sl-lr   # d ln V/dU at fixed V-label
        c=np.r_[0,np.cumsum((k+np.roll(k,-1))/2)*D]; q=np.exp(-c[-1]) ; W=np.r_[V,V[0]]*np.exp(-c); I=np.r_[0,np.cumsum((W[1:]+W[:-1])/2)*D]; Z=(I[-1]/(1-q)-I[:-1])*np.exp(c[:-1])
        al=G/B-1; th=H-F; lz=np.log(R0:=np.maximum(s.Rl+Z,1e-300)); dt=D-np.diff(np.r_[lz,lz[0]]); t=np.r_[0,np.cumsum(dt)]   # t=-log r_C = U-log(R+Z)
        a=float((al*(dt+np.roll(dt,1))/2).sum()/P)                 # mean over t, not over U
        thx=np.r_[th[-1]-dr*0,th,th[0]]; tx=np.r_[t[0]-dt[-1],t]; dth=np.gradient(thx,np.r_[tx[0],t])[1:-1]; e=2*al-1; bb=(1+al)*th*(th*th-1)-dth
        ce=np.r_[0,np.cumsum((e+np.roll(e,-1))/2*dt)]; bi=np.r_[bb,bb[0]]*np.exp(-ce); I=np.r_[0,np.cumsum((bi[1:]+bi[:-1])/2*dt)]; q1=(I[-1]/(np.exp(-ce[-1])-1)*1.+I[:-1])*np.exp(ce[:-1])   # bounded solution of q'=(2a-1)q+B0
        x1=Z/R0; w=(H-H1)/D*Z/np.sqrt(V*V1)-x1*(th+q1); R=w*x1**(-a/(1-a)); sz=np.sqrt((y[:s.nc]**2).sum()); R=R/sz
        return (R,a,mm) if full else R[:m]/np.sqrt(m)
    def solve(s,y,**k):                                    # number of rays fixed during one solve: the residual is then smooth in P
        m=int(s.L*s.n/np.exp(y[s.nc])); kk=REG*np.repeat(s.k,2)**2.; return least_squares(lambda z:np.r_[s.res(z,m_=m),kk*z[:s.nc]/np.linalg.norm(z[:s.nc])],y,method='trf',x_scale=1.,diff_step=1e-6,bounds=([-np.inf]*s.nc+[y[s.nc]-.5]+[-np.inf]*(not s.alt),[np.inf]*s.nc+[y[s.nc]+.5]+[np.inf]*(not s.alt)),**k)
if __name__=='__main__':
    import time; hc=np.load('thr_center480.npy'); c=np.fft.fft(hc)/480
    for K in (4,8):
        for n in (120,240):
            for L in (8.,12.,16.): S=Shoot(K,n,L=L); y=np.r_[np.array([[2*c[k].real,-2*c[k].imag] for k in S.k]).ravel(),np.log(P0)]; t=time.time(); R,a,mm=S.res(y,True); print('K',K,n,L,'rough max %.2e a %.5f mu %.4f'%(abs(R).max(),a,mm),'time %.4f'%(time.time()-t))
    y2=y.copy(); y2[0]*=1.2; print('scaled 1.2: ',abs(S.res(y2,True)[0]).max()); e=per.march(S.center(y2),P0,L=40.); s_=per.slice_(e,0,1e-60); w=per.dd(s_['h'],s_['xi']); a=per.cone(e)['a'].mean(); print('per.py rough at xi 12..15',(abs(w)*np.exp(a*s_['xi']))[(s_['xi']>12)&(s_['xi']<12+P0)].max()/np.linalg.norm(y2[:-1]))
