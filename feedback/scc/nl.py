"""Interior of the spherical Einstein-Maxwell-real scalar system, characteristic data on H+ (kappa=1, r phi_v=f(v))
and on the ingoing cone v=V (phi constant). Coordinates (sig=-w, v): sig increases to the future.
Unknowns r, vpi, kap, lam=r_v, nu=r_sig, al=r phi_v, be=r phi_sig, x=-r_v/Omega^2, Omega^2=-4 kap nu."""
import numpy as np
from numba import njit
def rn(e,M=1.):
    d=np.sqrt(M*M-e*e); rp,rm=M+d,M-d
    return rp,rm,(rp-rm)/(2*rp**2),(rp-rm)/(2*rm**2)
@njit(cache=True)
def march(f,r,vpi,kap,nu,be,al,lam,x,rH,vpH,h,e2,rsw,iout,out,prof,kprof):
    Nv=f.size; Ns=r.size
    blue=np.zeros(Ns,np.bool_)
    for j in range(1,Nv):
        # old row values kept in scalars while overwriting
        ro=r[0];vo=vpi[0];ko=kap[0];no=nu[0];bo=be[0];ao=al[0];lo=lam[0]
        r[0]=rH[j];vpi[0]=vpH[j];kap[0]=1.;al[0]=f[j];be[0]=0.;nu[0]=0.
        lam[0]=1-2*vpH[j]/rH[j]+e2/rH[j]**2
        for i in range(1,Ns):
            Ro,Vo,Ko,No,Bo,Ao,Lo,Xo=r[i],vpi[i],kap[i],nu[i],be[i],al[i],lam[i],x[i]
            # predictor = old values
            R,Vp,K,N,B,A,L=Ro+h*Lo,Vo,Ko,No,Bo,Ao,Lo
            go=-Ko*(e2/Ro**2-1)/Ro
            for it in range(4):
                g=-K*(e2/R**2-1)/R
                N=Ro*No*np.exp(.5*h*(go+g))/R
                B=Bo-.5*h*(No*Ao/Ro+N*A/R)
                # sigma direction trapezoid from i-1 (new row)
                t0=0. if i==1 else be[i-1]**2/(r[i-1]*nu[i-1])
                t1=B*B/(R*N)
                K=kap[i-1]*np.exp(.5*h*(t0+t1))
                q0=0. if i==1 else .5*lam[i-1]/kap[i-1]*be[i-1]**2/nu[i-1]
                q1=.5*L/K*B*B/N
                Vp=vpi[i-1]+.5*h*(q0+q1)
                A=al[i-1]-.5*h*(lam[i-1]*be[i-1]/r[i-1]+L*B/R)
                if blue[i]:
                    Om2=-4*K*N; Om2o=-4*Ko*No
                    X=Xo+.5*h*(Ao*Ao/(Ro*Om2o)+A*A/(R*Om2)); L=-X*Om2
                    Vp=.5*R*(1+e2/R**2-L/K)
                    R=Ro+.5*h*(Lo+L)
                else:
                    if i==1: R=rH[j]+rfirst(N,rH[j],vpH[j],e2)
                    else: R=r[i-1]+.5*h*(nu[i-1]+N)
                    L=K*(1-2*Vp/R+e2/R**2); X=0.
            r[i],vpi[i],kap[i],nu[i],be[i],al[i],lam[i]=R,Vp,K,N,B,A,L
            if not blue[i] and R<rsw:
                blue[i]=True; X=-L/(-4*K*N)
            x[i]=X
            if not np.isfinite(R) or R<=0: return j
        for m in range(iout.size):
            i=iout[m]; out[m,j]=(r[i],vpi[i],kap[i],lam[i],nu[i],al[i],be[i],x[i])
        if j==kprof:
            prof[0]=r;prof[1]=be;prof[2]=al;prof[3]=x;prof[4]=vpi;prof[5]=nu;prof[6]=kap
    return Nv
@njit
def rfirst(N,rH,vp,e2):   # r-r_H = nu/(2k), first ray exponentially close to the horizon
    return N/(2*(vp-e2/rH)/rH**2)
def run(f_of_v,e=.95,V=0.,v1=30.,w1=0.,h=.02,wextra=None,vout=None,wout=None):
    from scipy.integrate import solve_ivp
    rp,rm,kp,km=rn(e); v=np.arange(V,v1+h/2,h); f=f_of_v(v)
    W=np.ceil(v1+(wextra or 12/kp/2)); w=np.arange(W,w1-h/2,-h)          # decreasing w
    F2=.5*f*f; cum=np.concatenate([[0],np.cumsum(.5*h*(F2[1:]+F2[:-1]))]); vpH=1-(cum[-1]-cum)
    rH=np.empty_like(v); rH[-1]=rp
    F=lambda r,m:1-2*m/r+e*e/r**2
    for j in range(len(v)-1,0,-1):                         # backward, stable
        k1=F(rH[j],vpH[j]); a=rH[j]-h*k1; rH[j-1]=rH[j]-.5*h*(k1+F(a,vpH[j-1]))
    # RN profile rho(s), s=V-w, normalized rho(0)=1
    lam0=lambda s,r:-(rp-r)*(r-rm)/r**2
    s=V-w; sn=s[s<=0]; sp=s[s>0]
    def prof(ss):
        S=solve_ivp(lam0,[0,ss[-1]],[1.],t_eval=ss,rtol=1e-11,atol=1e-14); return S.y[0]
    rho=np.empty_like(s); rho[s<=0]=prof(sn[::-1])[::-1] if sn[0]!=0 else 1.
    if sp.size: rho[s>0]=prof(sp)
    # exact difference r_+-rho for early rays
    nu=lam0(0,rho); r=rho+(rH[0]-rp); vpi=np.full_like(r,vpH[0]); kap=np.ones_like(r)
    # restore precision near horizon: nu from linear regime
    i0=np.argmax(rp-rho>1e-6); nu[:i0]=nu[i0]*np.exp(2*kp*(s[:i0]-s[i0])); r[:i0]=rH[0]+nu[:i0]/(2*kp)
    al=np.zeros_like(r)+f[0]; be=np.zeros_like(r); lam=kap*(1-2*vpi/r+e*e/r**2); x=np.zeros_like(r)
    r[0]=rH[0]; nu[0]=0
    iout=np.array([np.argmin(abs(w-q)) for q in (wout or [w1])]); out=np.full((len(iout),len(v),8),np.nan)
    P=np.zeros((7,len(r))); kprof=len(v)-1
    n=march(f,r,vpi,kap,nu,be,al,lam,x,rH,vpH,h,e*e,1.0,iout,out,P,kprof)
    return dict(v=v,f=f,w=w,out=out,prof=P,n=n,rH=rH,vpH=vpH,rp=rp,rm=rm,kp=kp,km=km)
ramp=lambda v,a=1.,b=4.:np.where(v<=a,0,np.where(v>=b,1,(lambda t:np.exp(-1/t)/(np.exp(-1/t)+np.exp(-1/(1-t))))(np.clip((v-a)/(b-a),1e-9,1-1e-9))))
if __name__=='__main__':
    # check: pure RN, convergence with scalar field, constraint identities
    T=lambda e:np.cosh(np.log(rn(e)[0]/rn(e)[1]))
    a=run(lambda v:0*v,h=.04); print('RN r error',abs(a['out'][0,-1,0]-a['rm']),'n',a['n'],len(a['v']))
    f=lambda v:.1*ramp(v)*(1+v)**-2.
    prev=None
    for h in (.08,.04,.02,.01):
        a=run(f,h=h); o=a['out'][0]; j=int(round(20/h))
        cur=np.array([o[j,0],np.log(o[j,7]),o[j,1],o[j,5],o[j,6]]); print(h,cur,None if prev is None else cur-prev); prev=cur
    v=a['v']; s=lambda t0,t1,q:(np.log(q[int(t1/h)])-np.log(q[int(t0/h)]))/(t1-t0)
    print('slope log x',s(20,28,o[:,7]),'2km',2*a['km'],'expected 2km-2p/v',2*a['km']-4/25)
    print('slope log(vpi)',s(20,28,o[:,1])); print('alpha/f at v=28',o[int(28/h),5]/f(28.),'T0',T(.95))
