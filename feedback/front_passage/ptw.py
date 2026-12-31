"""Pointwise comparison on the whole cone 0<x<=1. Variable v=p/mu, p=d_x dh, mu(t,x)=m(t,max(x,x_i(t))), x_i=g rho_c. Deviation dv of a perturbation from a comparison perturbation p* (here: the leading mode), label with k(x_g)=0.
D dv = A(t) dv, D=d_t-(B-x)d_x, A(t)=local+Volterra kernel, computed from the background and the comparison functions at the time t.
Prints the multiplier over one half period of A (control: must be the ratio of the second multiplier or of the shift to the leading one) and of its majorant (|off-diagonal part|)."""
from ratio2 import *
def Vm(l,w):                         # (Vf)(x)=int_0^x w f dl ; below the grid w f ~ x^q with q=2 in the first cell
    n=len(l); h=np.diff(l); M=np.zeros((n,n)); M[0,0]=0
    d=np.zeros((n,n)); i=np.arange(1,n); d[i,i-1]=h/2*w[:-1]; d[i,i]=h/2*w[1:]; return np.cumsum(d,0)
class P(R):
    def __init__(o,nm,g,nx=420,ncore=.03,**k):
        super().__init__(nm,g,nx=60,**k); c,n=o.c,o.n; s=c.s; i=c.ph(.6); U=path(nm)[2]; x=o.y=np.geomspace(ncore*o.xi.min(),1,nx); l=o.ly=np.log(x); ev=o.ev=s.o.ev(x); o.ps=[]; f=lambda j:(c.sg0 if i+j>=n else 1.)
        o.bg=[]; DX=s.o.D
        for j,k_ in enumerate(o.K):
            fl=f(j); h=fl*s.hs[k_]; B=s.B[k_]; a=s.G[k_]/B-1; th=fl*s.th[k_]; hx=DX@h; sg=s.x*hx; ze=-(s.o.I@((B*th)*s.o.xi))/B; Q=(a-1)*(sg+a*th)+s.x*(DX@sg)+a*(sg-th)+(1+a)*(th*th-a)*th; o.bg.append([ev@q for q in (th,-ze,a,B,sg,Q)]); p=DX@(U[j]*np.exp(-o.lam*j*o.dt)*o.s0-o.cc[j]*fl*c.shift(k_)); o.ps.append(ev@p)
        o.dxi=np.gradient(np.r_[o.xi[-4:-1],o.xi,o.xi[1:4]],o.dt)[3:-3]
    def gen(o,j,xg=None):
        """returns local coefficient d(x), kernel matrix K (with quadrature weights), row m_i of the constraint"""
        x,l=o.y,o.ly; n=len(x); th,ka,a,B,sg,Q=o.bg[j]; ps=o.ps[j]; I=np.eye(n); d=lambda f:f[:,None]; J1=(1+a)*th**2-a; J2=2*sg-3*th+th**3; P2=th**2-ka**2; x0=x[0]
        T=Vm(l,x**2); T[:,0]+=x0**2/2; T/=d(x)                                             # tau=(1/x) int_0^x y p dy
        M=Vm(l,2*th*B*x)@T; M+=np.outer(np.ones(n),2*th[0]*B[0]*x0*T[0]/3); M/=d(x*B)          # m
        Kh=Vm(l,B)@(T-d((1+a)*ka)*M)+np.outer(np.ones(n),B[0]*T[0]); Kh/=d(B); Cm=Vm(l,1+a)@M; g_=o.lg[j] if xg is None else np.log(xg); r=np.clip(np.searchsorted(l,g_)-1,0,n-2); f=(g_-l[r])/(l[r+1]-l[r]); f=min(max(f,0),1); k=(1-f)*Cm[r]+f*Cm[r+1]-Cm
        Np=d(B/x**2)*(3*d(J1)*T+d((1+a)*J2)*M-d(Q)*k); lp=2*a*B/x-1; DM=d(B/x)*(d(1+a)*M-2*d(ka)*Kh-d(P2)*k); dMx=(2*d(th)*T-d(1+a)*M)/d(x)
        xi=o.xi[j]; li=np.log(xi); r=np.searchsorted(l,li)-1; f=(li-l[r])/(l[r+1]-l[r]); at=lambda A:(1-f)*A[r]+f*A[r+1]; out=x>=xi; Bi=at(B); mi=at(M); gi=at(DM)+(Bi-xi+o.dxi[j])*at(dMx)
        mu=np.where(out,M@ps,mi@ps); Dmu=np.where(out,DM@ps,gi@ps); vs=ps/mu; Dvs=(Np@ps+lp*ps)/mu-vs*Dmu/mu      # comparison functions
        Mo=np.where(out[:,None],M-0*d(x),0.); DMo=np.where(out[:,None],DM,gi[None]); Y=np.linalg.solve(I-(Mo/d(mu))*ps[None],(Mo/d(mu))*mu[None]); q=np.diag(mu)+d(ps)*Y      # q=q(dv), s=Y dv; s=0 for x<x_i (m_i(q)=0)
        Dq=Np@q+d(lp)*q; Ds=(DMo@q)/d(mu)-Y*d(Dmu/mu); A=Dq/d(mu)-q*d(Dmu/mu**2)-Y*d(Dvs)-d(vs)*Ds; return A,mi@np.diag(mu)
    def loop(o,j0,maj,every=1,xg=None,X=None,it=6,ret=False):
        x,l,dt=o.y,o.ly,o.dt; n=len(x)
        if not hasattr(o,'Ac'): o.Ac=[o.gen(j)[0].astype(np.float32) for j in range(o.n)]
        w=np.ones(n) if X is None else X; mult=[]; hist=[]
        for r in range(it):
            nrm=abs(w).max(); w=w/nrm; 
            for q in range(o.n):
                j=(j0+q)%o.n; A=o.Ac[j]; B=o.bg[j][3]; dg=np.diag(A); u=(abs(A)@w+(dg-abs(dg))*w) if maj else A@w; w=w+dt*u; xb=np.minimum(x+(B-x)*dt,1.); w=np.interp(np.log(xb),l,w)
                if r==it-1: hist.append(abs(w).max())
            mult.append(abs(w).max())
        return (mult,np.array(hist)) if not ret else (mult,np.array(hist),w)
if __name__=='__main__':
    nm=sys.argv[1]
    for g in (float(v) for v in sys.argv[2].split(',')):
        o=P(nm,g); print(nm,'x_i=%.1f rho_c'%g,o.check()); 
        if not o.pos: continue
        c=o.c; mt,_=o.loop(0,False,it=5); mm,h=o.loop(0,True); w=np.log(abs(c.w[:3])); print('   multiplier: exact kernel',' '.join('%.2e'%v for v in mt),'(second/leading %.2e, shift/leading %.2e) | majorant'%(np.exp(w[1]-w[0]),np.exp((1-c.s.kap)*c.H-w[0])),' '.join('%.2e'%v for v in mm),'\n   majorant history',' '.join('%.1f:%.1e'%(o.t[k],h[k]) for k in range(0,o.n,o.n//14)),flush=True)
