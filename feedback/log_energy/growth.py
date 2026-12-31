"""Exact frequency shift of the axial null geodesic of g=-dt^2+(delta+h), h axisymmetric polarized
TT free wave on Minkowski: h_zz(t,z)=Re 2pi int a(r,u)(1-u^2)exp(i r(zu-t)) r^2 du dr.
dz/dt=(1+h_zz)^(-1/2), dlog w/dt=-(1/2)h_zz,t/(1+h_zz).
A: h=h_0+h_nu, critical sizes eps, d*eps: shift ~ d eps^2 nu^(1/2).   B: dyadic sum: shift ~ c eps J."""
import numpy as np
gl=np.polynomial.legendre.leggauss
def trap(f,t): return np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(t))])
def wave(a,r,u,wr,wu,t,z):
    A=2*np.pi*a*(1-u**2)[None]*r[:,None]**2*wr[:,None]*wu[None]
    h=np.zeros(len(t));k=np.zeros(len(t))
    for i,ri in enumerate(r):
        for s in range(0,len(t),400):
            e=np.exp(1j*ri*(np.outer(z[s:s+400],u)-t[s:s+400,None]))
            v=e@A[i]; h[s:s+400]+=v.real; k[s:s+400]+=(-1j*ri*v).real
    return h,k
def norm(a,r,u,wr,wu,nu): # nu^{3/2}||h||_{L2}, complex amplitude, Parseval
    return nu**1.5*np.sqrt((2*np.pi)**3*2*np.pi*2*np.einsum('ij,i,j->',abs(a)**2,r**2*wr,wu))
def low(eps):
    x,w=gl(24); r=.75+.65*x; wr=.65*w; u=x*.9; wu=.9*w
    a=-np.exp(-((r-.7)/.3)**2)[:,None]*np.ones_like(u)[None]*np.exp(1j*r*.5)[:,None]*np.exp(-1j*.5*np.outer(r,u))
    s=norm(a,r,u,wr,wu,1.); return a*eps/s,r,u,wr,wu
def partA(eps,nu,d):
    t=np.linspace(0,1,max(1500,int(8*nu*eps)+1)); wt=np.full(len(t),t[1]);wt[0]=wt[-1]=t[1]/2
    L=low(eps); z=t.copy()
    for _ in range(30): h0,k0=wave(*L,t,z); z=trap((1+h0)**-.5,t)
    x,w=gl(12); r=nu*(1.25+.25*x); wr=.25*nu*w
    lo=1-2*max(-h0.min(),1e-3)-20/nu; n=int(6*nu*(1-lo))+200; u=np.linspace(lo,1,n); wu=np.full(n,u[1]-u[0])
    for it in range(6):
        G=np.array([ (np.exp(1j*ri*(np.outer(u,z)-t[None]))*(wt*(-.5)/(1+h0))[None]).sum(1)*(-1j*ri)*(1-u**2) for ri in r])
        a=G.conj(); a*=d*eps/norm(a,r,u,wr,wu,nu)
        h1,k1=wave(a,r,u,wr,wu,t,z); h0,k0=wave(*L,t,z)
        z2=trap((1+h0+h1)**-.5,t); res=abs(z2-z).max()*nu; z=z2
    h1,k1=wave(a,r,u,wr,wu,t,z); h0,k0=wave(*L,t,z)
    g=trap(-.5*(k0+k1)/(1+h0+h1),t)[-1]; g0=trap(-.5*k0/(1+h0),t)[-1]
    return g,g0,h0.min(),h0.max(),res
def partB(eps,J):
    # real amplitude q(u) with int q(1-u^2)=0 (so H_zz(0,0)=0) and int q(1+u) != 0 (boundary term of Lemma 5)
    x,w=gl(48); r=1.5+.5*x; wr=.5*w; u=.6*x; wu=.6*w; b=(1-x**2)**4
    c=(wu*b*(1-u**2)*u).sum()/(wu*b*(1-u**2)).sum()
    a=b[:,None]*(b*(u-c))[None]+0j; a/=norm(a,r,u,wr,wu,1.)
    global PRED; PRED=.5*(2*np.pi*(a.real*r[:,None]**2*wr[:,None]*wu[None]*(1+u)[None])).sum()
    s=np.concatenate([np.geomspace(1,2.**-(J+3),400*(J+3)),[0]]); t=-s; z=t.copy()
    for _ in range(8):
        h=np.zeros(len(s));k=h.copy()
        for j in range(1,J+1):
            hh,kk=wave(-a*eps,r,u,wr,wu,2.**j*t,2.**j*z); far=2.**j*s>50; hh[far]=0;kk[far]=0; h+=hh;k+=2.**j*kk
        v=(1+h)**-.5; I=trap(v,t); z=I-I[-1]
    return trap(-.5*k/(1+h),t)[-1]
if __name__=="__main__":
    print("A: eps nu d  log w(1)/w(0)   without h_nu   shift/(d eps^2 sqrt nu)  h0 range  curve residual*nu",flush=True)
    for eps,nu,d in [(.2,300,1),(.2,1000,1),(.2,3000,1),(.2,10000,1),(.1,3000,1),(.1,10000,1)]:
        g,g0,a,b,res=partA(eps,nu,d); print(eps,nu,d,round(g,4),round(g0,4),round((g-g0)/(d*eps**2*nu**.5),4),round(a,3),round(b,3),"%.1e"%res,flush=True)
    print("B: eps J  log w ratio  /(eps J)   predicted first order")
    for eps in (.05,.5,1.):
        for J in (2,4,8,16): g=partB(eps,J); print(eps,J,round(g,5),round(g/eps/J,4),round(PRED,4),flush=True)
