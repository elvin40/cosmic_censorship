"""Outgoing cone C_p of p=(eta=1,rho=0,z=0) in g_eps (eps=0: Kasner (-1,2,2)/3), and its sections.
p_phi=0 rays: eta'=-pe, rho'=pr, z'=V pz, phi'=eps(eta^2-rho^2)pz, ds=G dl, V=eta^6+eps^2 rho^6.
All fields are smooth on the circle psi in [0,2pi) (rho odd): Fourier derivatives.
Ray parameter l := 1-eta (pe>0 on every ray), so l=const is the slice eta=const.  Memory < 0.2 GB."""
import numpy as np, sympy as sp, sys
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
e,r,z,f=X=sp.symbols('e r z f',real=True); E=sp.Symbol('E')
G=e**4+E**2*r**4; H=e**2+E**2*r**2; A=E*r**2*e**2*(r**2-e**2)/H; W=r*e
g=sp.zeros(4); g[0,0]=-G; g[1,1]=G; g[2,2]=H/G; g[2,3]=g[3,2]=H/G*A; g[3,3]=sp.simplify(H/G*A**2+W**2*G/H)
dg=[g.diff(x) for x in X[:2]]
gf=sp.lambdify((e,r,E),list(g),'numpy',cse=True); dgf=sp.lambdify((e,r,E),[list(d) for d in dg],'numpy',cse=True)
class Cone:
    def __init__(s,eps,n=64,lmax=.99):
        s.eps,s.n=eps,n; s.psi=(np.arange(n)+.5)*2*np.pi/n; s.k=np.fft.fftfreq(n,1/n); s.k[n//2]=0; s.pz=np.cos(s.psi)
        m=n//2; s.fw=(2/m)*(1-2*sum(np.cos(2*k*s.psi)/(4*k*k-1) for k in range(1,m//2+1)))
        y0=np.concatenate([np.ones(n),0*s.psi,0*s.psi,0*s.psi,0*s.psi,np.ones(n),np.sin(s.psi)])
        s.sol=solve_ivp(s.rhs,(0,lmax),y0,rtol=1e-12,atol=1e-14,method='DOP853',dense_output=True)
    def rhs(s,l,y):
        a,b,_,_,_,pe,pr=y.reshape(7,-1); q=s.eps**2
        return 1/np.tile(pe,7)*np.concatenate([-pe,pr,(a**6+q*b**6)*s.pz,s.eps*(a*a-b*b)*s.pz,a**4+q*b**4,-3*a**5*s.pz**2,-3*q*b**5*s.pz**2])
    def d(s,u): return np.fft.ifft(1j*s.k*np.fft.fft(u,axis=-1),axis=-1).real
    def at(s,l):   # state of each ray at its own parameter l
        l=np.broadcast_to(l,(s.n,)); return np.array([s.sol.sol(l[i]).reshape(7,-1)[:,i] for i in range(s.n)])
    def sec(s,l):
        """geometry of the section {l=l(psi)}; L affine, normalised at p; returns dict"""
        Y=s.at(l).T; a,b,_,_,aff,pe,pr=Y; n=s.n
        gg=np.array([np.broadcast_to(c,(n,)) for c in gf(a,b,s.eps)]).reshape(4,4,n)
        D=np.zeros((4,4,4,n)); D[:2]=np.array([[np.broadcast_to(c,(n,)) for c in m] for m in dgf(a,b,s.eps)]).reshape(2,4,4,n)
        Gl=.5*(np.einsum('bacn->abcn',D)+np.einsum('cabn->abcn',D)-D)      # Gamma_{a,bc}
        ip=lambda u,v:np.einsum('abn,an,bn->n',gg,u,v); G=-gg[0,0]
        L=np.array([-pe,pr,(a**6+s.eps**2*b**6)*s.pz,s.eps*(a*a-b*b)*s.pz])/G
        e1=np.array([s.d(a),s.d(b),s.d(Y[2]),s.d(Y[3])]); e2=np.zeros((4,n)); e2[3]=1
        g11,g12,g22=ip(e1,e1),ip(e1,e2),ip(e2,e2); det=g11*g22-g12**2
        inv=np.array([[g22,-g12],[-g12,g11]])/det
        # ingoing null normal: start from T=-d_eta direction, project off the section, then remove L part
        T=np.zeros((4,n)); T[0]=-1/np.sqrt(G); c=np.array([ip(T,e1),ip(T,e2)]); c=np.einsum('abn,bn->an',inv,c)
        U=T-c[0]*e1-c[1]*e2; al=ip(U,L); U=U-ip(U,U)/(2*al)*L; Lb=-2*U/ip(U,L)
        cov=lambda V,ea,dV:np.einsum('dbcn,bn,cn->dn',Gl,ea,V)+np.einsum('dan,an->dn',gg,dV)
        ee=[e1,e2]
        def sff(V):                     # chi_AB=g(D_A V,e_B)
            C=[cov(V,e1,np.array([s.d(v) for v in V])),cov(V,e2,0*V)]
            return np.array([[np.einsum('dn,dn->n',C[i],ee[j]) for j in (0,1)] for i in (0,1)]),C
        chi,C=sff(L); cb,_=sff(Lb); ze=.5*np.array([np.einsum('dn,dn->n',C[i],Lb) for i in (0,1)])
        tr=lambda m:np.einsum('abn,abn->n',inv,m); th,thb=tr(chi),tr(cb)
        up=np.einsum('acn,cbn->abn',inv,chi); s2=np.einsum('abn,ban->n',up,up)-th**2/2
        dA=np.sqrt(det); D=(dA/np.abs(np.sin(s.psi)))**.5
        w=np.pi*s.fw*dA/np.abs(np.sin(s.psi))   # Fejer weights in cos(psi); full circle covers S^2 twice -> half weight
        zt=ze+np.array([s.d(np.log(np.abs(th))),0*th]); z2=np.einsum('abn,an,bn->n',inv,zt,zt)
        area=w.sum(); R=(area/4/np.pi)**.5; mu=1+(w*th*thb).sum()/16/np.pi
        S=(w*np.abs(th*thb)*s2/th**2).sum()/max((w*np.abs(th*thb)).sum(),1e-300); Z=(w*z2).sum()/8/np.pi
        flux=((w*(-thb*th)*s2/th**2).sum()+2*(w*z2).sum())/16/np.pi     # d mu/d tau = -mu/2 + flux   (tau: dA'=dA, theta=1)
        return dict(Y=Y,aff=aff,th=th,thb=thb,s2=s2,D=D,area=area,R=R,mu=mu,flux=flux,S=S,Z=Z,z2=z2,z2aff=np.einsum('abn,an,bn->n',inv,ze,ze),w=w,chi=chi,sym=np.abs(chi[0,1]-chi[1,0]).max())
    def table(s,N=1500):
        """D(l,psi) and D' on a common l grid (sections l=const only used for the pointwise area density)"""
        if hasattr(s,'lg'): return
        s.lg=np.linspace(1e-3,.99,N); Ds=[];ths=[]
        for l in s.lg:
            q=s.sec(l); Ds.append(q['D']); ths.append(q['th'])
        s.Dt=np.array(Ds); s.tht=np.array(ths)
    def imax(s,i):
        s.table(); j=np.where(s.tht[:,i]<=0)[0]; return j[0] if len(j) else len(s.lg)-1
    def SR(s,R,w=1.):
        """section {D=R w(psi)} on the expanding part of each ray"""
        s.table(); w=np.broadcast_to(w,(s.n,)); l=np.empty(s.n)
        for i in range(s.n):
            j=s.imax(i); k=np.searchsorted(s.Dt[:j,i],R*w[i])
            if k>=j-3: return None
            a=max(k-6,0); b=min(a+12,j); l[i]=CubicSpline(s.Dt[a:b,i],s.lg[a:b])(R*w[i])
        return l
def Ncurve(eps):
    """past cone N of O modulo homothety: Z=|z|/eta^4 as function of x=rho/eta (one generator, eta=rho=0 -> infinity)"""
    f=lambda l,y:[y[3],y[4],y[0]**6+eps**2*y[1]**6,3*y[0]**5,-3*eps**2*y[1]**5]
    s=solve_ivp(f,(0,1e3),[1e-9,1e-9,0,1,1],rtol=1e-12,atol=1e-16,method='DOP853',events=[lambda l,y:y[0]-1e4],dense_output=True)
    k=np.searchsorted(s.y[0],1e4); t=np.geomspace(1e-2,s.t[k-1],4000); y=s.sol(t); x=y[1]/y[0]; Z=y[2]/y[0]**4; return x,Z
