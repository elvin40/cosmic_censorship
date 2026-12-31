"""g_eps: balance law gain = 1+loss on slices eta=const (volume and flux computed separately), and shear on N."""
import numpy as np, sympy as sp, sys
from lib import *
from cone_eps import g as gs,n,p,f,z,e,X,ray,setup
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
import itertools
def Q_at(ep,rho):
    gg=gs.subs(e,ep); g0,gi,Rm=riemann_at(gg,X,{n:sp.Integer(1),p:sp.nsimplify(rho,rational=True).limit_denominator(10**6),f:sp.Integer(0),z:sp.Integer(0)})
    G=np.array(g0,float); Gi=np.array(gi if isinstance(gi,list) else gi.tolist(),float); R=np.zeros((4,)*4)
    for i in itertools.product(range(4),repeat=4): R[i]=float(Rm[i])
    # orthonormal frame, T future = -d_eta/sqrt G
    T=np.array([-1/np.sqrt(-G[0,0]),0,0,0]); L=np.linalg.cholesky(G[1:,1:]); F=np.zeros((4,4)); F[0]=T; F[1:,1:]=np.linalg.inv(L)
    W=np.einsum('abcd,ia,jb,kc,ld->ijkl',R,F,F,F,F); E=W[0,1:,0,1:]; eps3=np.zeros((3,3,3)); 
    for a,b,c in itertools.permutations(range(3)): eps3[a,b,c]=np.linalg.det(np.eye(3)[[a,b,c]])
    B=.5*np.einsum('ikl,klj->ij',eps3,W[1:,1:,0,1:]); return G,F,E,B,Gi,eps3
def dens(ep,rho):
    G,F,E,B,Gi,eps3=Q_at(ep,rho); ee=(E**2).sum()+(B**2).sum()
    P=2*np.einsum('ijk,jl,kl->i',eps3,E,B)                    # Q_i000 up to sign
    Qij=-2*(E@E+B@B)+ee*np.eye(3)                             # Q_ij00: trace = ee
    # k_ij=-nabla T (positive for contraction toward eta->0): -(1/2) L_T h ; T=-(1/sqrt G) d_eta => k=+(1/2 sqrtG) d_eta h
    h=1e-4; gm=lambda q:np.array(gs.subs({e:ep,n:q,p:rho}),float)[1:,1:]; dh=(gm(1+h)-gm(1-h))/(2*h); k=.5*dh/np.sqrt(-G[0,0]); Fi=F[1:,1:]; k=Fi@k@Fi.T
    lg=lambda q:.5*np.log(1+float(ep)**2*q**4); a=np.array([(lg(rho+h)-lg(rho-h))/(2*h),0,0]); a=Fi@a
    return ee,P,(k*Qij).sum(),a@P,np.sqrt(np.linalg.det(G[1:,1:])),np.sqrt(-G[0,0]),F,G
def balance(ep,N=40):
    # nodes in x on the ray; at eta=1: rho=r(x)/x, zN=zeta(x)/x^4, kappa=x^-3
    xs,w=np.polynomial.legendre.leggauss(N); a,b=np.log(.05),np.log(40.); lx=(a+b)/2+(b-a)/2*xs; w=w*(b-a)/2; x=np.exp(lx)
    T=np.array([quad(lambda q:1/np.sqrt(1+q**6),0,q,epsabs=1e-13)[0] for q in x]); y=ray(ep,T); r=y[2]/x; zn=y[4]/x**4; k=x**-3.
    dr=(y[3]/y[1]*x/x-y[2]/x) # d rho/d log x
    E=G1=G2=L=0
    for i in range(N):
        ee,P,kq,ap,sh,lap,F,G=dens(ep,float(r[i])); J=-dr[i]*w[i]*2*np.pi*2
        E+=J*zn[i]*ee*sh; G1+=J*zn[i]*3*(kq)*sh*lap/3; G2+=J*zn[i]*3*ap*sh*lap/3
        # flux: J_vec = ee T + s*P_i e_i ; dF=(-sqrt(k^2+1), +sign sqrt(k^2-eps^2 r^6),0,1)
        # upper sheet z=+zN; future: eta decreasing
        out=[]
        for s in (1,-1):
            Jv=ee*F[0]+s*(P@F[1:]); pr=(y[3][i]/x[i]**3)*1.
            dF=np.array([-np.sqrt(k[i]**2+1),pr,0,1.]); out.append((Jv@dF)*sh*lap/3)   # per unit -dlog s (dlog s = 3 dlog eta)
        L+=J*np.array(out)
    return E,G1/E,G2/E,L/E
def shear(ep,nn=4000):
    T=np.linspace(.15,1.36,nn); y=ray(ep,T); et,e1,r,r1,ze=y; G=et**4+ep**2*r**4; H=et**2+ep**2*r**2; A=ep*r**2*et**2*(r**2-et**2)/H
    lam=CubicSpline(T,G).antiderivative()(T)+T[0]**5/5*(1+ep**2)
    V=(et,r,4*ze); VV=G*(-et**2+r**2)+H/G*16*ze**2; VW=H/G*A*4*ze; WW=H/G*A**2+r**2*et**2*G/H; D=.25*np.log(VV*WW-VW**2)
    ll=np.log(lam); m=CubicSpline(ll,D)(ll,1); q=m-m*m-CubicSpline(ll,m)(ll,1); ok=slice(20,-20); return et[ok],m[ok],q[ok]
if __name__=='__main__':
    for ep in (sp.Integer(0),sp.Rational(3,10),sp.Integer(1),sp.Integer(2),sp.Integer(3),sp.Integer(5)):
        E,g1,g2,L=balance(ep if ep==0 else ep) if 0 else balance(ep); et,m,q=shear(float(ep))
        print(f'eps={ep}: gain {g1:.6f}(k) + {g2:+.6f}(lapse, sign P={"+"}) ; loss (two sign conventions of P) {L}; shear q=|sigma_P|^2/2: max {np.nanmax(q):.4f} at x={et[np.nanargmax(q)]:.2f}, x=.3..: {np.interp([.5,1,2,5],et,q).round(4)}, m(x=.5) {np.interp(.5,et,m):.4f}',flush=True)
